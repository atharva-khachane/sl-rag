import fitz  # PyMuPDF

MIN_PAGES = 1
MAX_PAGES = 1000


def checkPageCount(pdfPath):
    doc = fitz.open(pdfPath)
    page_count = doc.page_count
    doc.close()

    result = {
        "rule": "PAGE_COUNT_SANITY",
        "pageCount": page_count,
        "minAllowed": MIN_PAGES,
        "maxAllowed": MAX_PAGES,
        "verdict": "PASS"
    }

    if page_count < MIN_PAGES:
        result["verdict"] = "FAIL"
        result["reason"] = "PDF has zero pages"

    elif page_count > MAX_PAGES:
        result["verdict"] = "FAIL"
        result["reason"] = "PDF exceeds maximum allowed page count"

    return result
