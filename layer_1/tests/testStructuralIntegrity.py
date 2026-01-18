# layer_1/tests/testStructuralIntegrity.py

from pathlib import Path
import json
import hashlib

from layer_1.structural_validation.analyze import analyze, save_report


# ==================================================
# PATH CONFIGURATION
# ==================================================

BASE_DIR = Path(__file__).resolve().parent          # layer_1/tests
PDF_DIR = BASE_DIR / "test_docs"                    # PDFs to test

STEP0_REPORT_DIR = (
    BASE_DIR.parent / "integrity_validation" / "output"
)                                                   # STEP-0 outputs

STEP1_REPORT_DIR = (
    BASE_DIR.parent / "structural_validation" / "output"
)                                                   # STEP-1 outputs (CORRECT)


# ==================================================
# UTILITIES
# ==================================================

def compute_sha256(path: Path) -> str:
    sha256 = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(8192), b""):
            sha256.update(chunk)
    return sha256.hexdigest()


# ==================================================
# TEST RUNNER
# ==================================================

def runStructuralTest(pdf_path: Path):
    print(f"\n[STEP-1] Testing: {pdf_path.name}")

    # --------------------------------------------------
    # Locate STEP-0 report (hash-based)
    # --------------------------------------------------
    pdf_hash = compute_sha256(pdf_path)
    step0_report_path = STEP0_REPORT_DIR / f"{pdf_hash}.json"

    if not step0_report_path.exists():
        print("STEP-0 report missing for this PDF")
        print(f"   Expected: {step0_report_path}")
        return

    # --------------------------------------------------
    # Load STEP-0 report
    # --------------------------------------------------
    with open(step0_report_path, "r", encoding="utf-8") as f:
        step0_report = json.load(f)

    if step0_report.get("status") != "PASS":
        print("STEP-0 FAILED — skipping STEP-1")
        print(f"   Reason: {step0_report.get('failureReason')}")
        return

    # --------------------------------------------------
    # Run STEP-1
    # --------------------------------------------------
    step1_report = analyze(
        pdf_path=str(pdf_path),
        step0_report_path=str(step0_report_path)
    )

    step1_out = save_report(step1_report, STEP1_REPORT_DIR)

    # --------------------------------------------------
    # Result Summary
    # --------------------------------------------------
    print(f"➡ STEP-1 Verdict: {step1_report['verdict']}")
    print(f"📄 STEP-1 report written to: {step1_out}")


def run():
    pdfs = sorted(PDF_DIR.rglob("*.pdf"))

    if not pdfs:
        print("No PDFs found in test_docs/")
        return

    for pdf in pdfs:
        runStructuralTest(pdf)


if __name__ == "__main__":
    run()

