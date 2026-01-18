import hashlib
from pathlib import Path

import magic
import fitz  # PyMuPDF

import json
from datetime import datetime

# =========================
# POLICY CONSTANTS
# =========================

ALLOWED_MIME_TYPES = {
    "application/pdf",
    "text/plain",
    "application/vnd.openxmlformats-officedocument.wordprocessingml.document"
}

SIZE_TIERS_BYTES = {
    "NORMAL": 25 * 1024 * 1024,    # ≤ 25 MB
    "LARGE": 150 * 1024 * 1024     # informational only
}


# =========================
# EXCEPTIONS
# =========================

class FileIntegrityError(Exception):
    pass


# =========================
# CORE UTILITIES
# =========================

def computeSha256(filePath: Path) -> str:
    sha256 = hashlib.sha256()
    with open(filePath, "rb") as f:
        for chunk in iter(lambda: f.read(8192), b""):
            sha256.update(chunk)
    return sha256.hexdigest()


def classifyFileSize(filePath: Path) -> str:
    size = filePath.stat().st_size
    return "NORMAL" if size <= SIZE_TIERS_BYTES["NORMAL"] else "LARGE"


def validateMimeType(filePath: Path) -> str:
    mimeType = magic.from_file(str(filePath), mime=True)
    if mimeType not in ALLOWED_MIME_TYPES:
        raise FileIntegrityError(f"Disallowed MIME type: {mimeType}")
    return mimeType


# =========================
# PDF SECURITY INSPECTION
# =========================

def inspectPdfSecurity(filePath: Path) -> tuple[bool, list]:
    """
    Returns:
        (externalReferencesDetected, externalReferenceDetails)
    """
    try:
        doc = fitz.open(filePath)
    except Exception as e:
        raise FileIntegrityError(f"Failed to open PDF: {str(e)}")

    externalReferencesDetected = False
    externalReferenceDetails = []

    if doc.is_encrypted:
        doc.close()
        raise FileIntegrityError("Encrypted PDF is not allowed")

    try:
        for i in range(doc.xref_length()):
            try:
                obj = doc.xref_object(i, compressed=False)
                if not obj:
                    continue

                obj_lower = obj.lower()

                # ❌ Active / executable actions (always block)
                if "/javascript" in obj_lower or "/js" in obj_lower:
                    raise FileIntegrityError("Embedded JavaScript detected in PDF")

                if "/launch" in obj_lower or "/gotor" in obj_lower:
                    raise FileIntegrityError("Active external action detected in PDF")

                # ❌ Data exfiltration/import actions (always block)
                if "/submitform" in obj_lower:
                    raise FileIntegrityError("External data submission action detected in PDF")
                
                if "/importdata" in obj_lower:
                    raise FileIntegrityError("External data import action detected in PDF")

                # ✅ Passive external references (record only)
                if "/uri" in obj_lower:
                    externalReferencesDetected = True
                    externalReferenceDetails.append({
                        "xrefIndex": i,
                        "type": "URI",
                        "snippet": obj.strip()[:200]
                    })

            except RuntimeError:
                continue
    finally:
        doc.close()

    return externalReferencesDetected, externalReferenceDetails



def validateFileIntegrity(filePath: str) -> dict:
    filePath = Path(filePath)

    if not filePath.exists():
        raise FileIntegrityError("File does not exist")

    sizeClass = classifyFileSize(filePath)
    mimeType = validateMimeType(filePath)

    externalReferencesDetected = False
    externalReferenceDetails = []

    if mimeType == "application/pdf":
        externalReferencesDetected, externalReferenceDetails = inspectPdfSecurity(filePath)

    fileHash = computeSha256(filePath)

    return {
        "status": "PASS",
        "sha256": fileHash,
        "mimeType": mimeType,
        "fileSizeBytes": filePath.stat().st_size,
        "sizeClass": sizeClass,
        "requiresStreaming": sizeClass == "LARGE",
        "externalReferencesDetected": externalReferencesDetected,
        "externalReferenceDetails": externalReferenceDetails
    }


# =========================
# Final Report Generation
# =========================
def writeStep0Report(report: dict, outputDir: Path) -> Path:
    outputDir.mkdir(parents=True, exist_ok=True)

    report["timestamp"] = datetime.utcnow().isoformat()
    report["step"] = "STEP-0-INTEGRITY"

    outPath = outputDir / f"{report['sha256']}.json"

    with open(outPath, "w", encoding="utf-8") as f:
        json.dump(report, f, indent=2)

    return outPath


# =========================
# PUBLIC ENTRY POINT
# =========================

def runStep0(filePath: str, outputDir: str) -> Path:
    try:
        report = validateFileIntegrity(filePath)
        report["status"] = "PASS"

    except FileIntegrityError as e:
        filePathObj = Path(filePath)

        report = {
            "status": "FAIL",
            "step": "STEP-0-INTEGRITY",
            "sha256": computeSha256(filePathObj),
            "failureReason": str(e),
            "timestamp": datetime.utcnow().isoformat()
        }

    return writeStep0Report(report, Path(outputDir))