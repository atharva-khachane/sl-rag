import fitz  # PyMuPDF


def checkTextLayer(pdfPath):
    doc = fitz.open(pdfPath)

    pages_with_text = []
    pages_without_text = []

    for i, page in enumerate(doc):
        text = page.get_text("text")
        if text and text.strip():
            pages_with_text.append(i + 1)
        else:
            pages_without_text.append(i + 1)

    doc.close()

    total_pages = len(pages_with_text) + len(pages_without_text)

    result = {
        "rule": "TEXT_LAYER_PRESENCE",
        "totalPages": total_pages,
        "pagesWithText": len(pages_with_text),
        "pagesWithoutText": len(pages_without_text),
        "verdict": "PASS"
    }

    if len(pages_with_text) == 0:
        result["verdict"] = "REVIEW"
        result["reason"] = "No extractable text found in any page"

    return result
