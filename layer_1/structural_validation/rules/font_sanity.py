import fitz  # PyMuPDF

MAX_UNIQUE_FONTS = 50
MAX_FONT_SWITCHES_PER_LINE = 15   # security-meaningful


def checkFontSanity(pdfPath):
    doc = fitz.open(pdfPath)

    unique_fonts = set()
    zero_size_text = []
    abusive_lines = []

    for page_index, page in enumerate(doc):
        blocks = page.get_text("dict")["blocks"]

        for block in blocks:
            if block["type"] != 0:
                continue

            for line in block.get("lines", []):
                last_font = None
                switches = 0

                for span in line.get("spans", []):
                    font = span.get("font")
                    size = span.get("size", 0)

                    if font:
                        unique_fonts.add(font)

                    if size <= 0:
                        zero_size_text.append({
                            "page": page_index + 1,
                            "font": font,
                            "size": size
                        })

                    if last_font and font and font != last_font:
                        switches += 1

                    last_font = font

                # ⚠️ Detect abuse only within a single line
                if switches > MAX_FONT_SWITCHES_PER_LINE:
                    abusive_lines.append({
                        "page": page_index + 1,
                        "fontSwitches": switches
                    })

    doc.close()

    result = {
        "rule": "FONT_SANITY",
        "uniqueFontCount": len(unique_fonts),
        "uniqueFonts": sorted(unique_fonts),
        "zeroSizeTextSpans": zero_size_text,
        "abusiveLines": abusive_lines,
        "verdict": "PASS"
    }

    # ---------- Verdict logic (FINAL) ----------

    # Hard fail: invisible text
    if zero_size_text:
        result["verdict"] = "FAIL"
        result["reason"] = "Invisible (zero-size) text detected"
        return result

    # Image-only documents are valid
    if len(unique_fonts) == 0:
        result["verdict"] = "PASS"
        result["reason"] = "IMAGE_ONLY_DOCUMENT"
        return result

    # Too many fonts (rare but valid REVIEW)
    if len(unique_fonts) > MAX_UNIQUE_FONTS:
        result["verdict"] = "REVIEW"
        result["reason"] = "Excessive number of unique fonts"
        return result

    # Font abuse inside a single line
    if abusive_lines:
        result["verdict"] = "REVIEW"
        result["reason"] = "Abusive font switching within text line"

    return result
