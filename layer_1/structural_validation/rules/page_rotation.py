import fitz  # PyMuPDF

ALLOWED_ROTATIONS = {0, 90, 180, 270}


def checkPageRotation(pdfPath):
    doc = fitz.open(pdfPath)

    rotations = []
    nonStandardPages = []

    for i, page in enumerate(doc):
        rotation = page.rotation
        rotations.append(rotation)

        if rotation not in ALLOWED_ROTATIONS:
            nonStandardPages.append({
                "page": i + 1,
                "rotation": rotation
            })

    doc.close()

    result = {
        "rule": "PAGE_ROTATION_VALIDATION",
        "totalPages": len(rotations),
        "rotationsObserved": sorted(set(rotations)),
        "nonStandardPages": nonStandardPages,
        "verdict": "PASS"
    }

    if nonStandardPages:
        result["verdict"] = "REVIEW"
        result["reason"] = "Non-orthogonal page rotation detected"

    return result
