"""
Mutation Generator: Font Sanity Violations
Creates PDFs that violate font sanity rules for testing.
"""
import fitz
from pathlib import Path

BASE_PDF = Path("layer_1/tests/test_mutations/original/Procurement_Goods.pdf")
OUTPUT_DIR = Path("layer_1/tests/test_docs/structural_tests")


def create_zero_size_text():
    """
    Creates PDF with invisible (zero-size) text.
    Expected: FAIL - "Invisible (zero-size) text detected"
    """
    doc = fitz.open()
    page = doc.new_page(width=595, height=842)
    
    # Add normal text first to establish font resources
    page.insert_text((50, 50), "This is visible text", fontsize=12, fontname="helv")
    
    # Get the page's content stream xref
    contents_xref = page.get_contents()[0]
    
    # Get current content
    current_contents = doc.xref_stream(contents_xref)
    if current_contents is None:
        current_contents = b""
    
    # Add zero-size text to the content stream
    # The "0 Tf" sets font size to 0
    zero_size_content = b"""\nBT\n/F1 0 Tf\n50 100 Td\n(Invisible text with zero size) Tj\nET\n"""
    
    # Update the content stream
    new_contents = current_contents + zero_size_content
    doc.update_stream(contents_xref, new_contents)
    
    output_path = OUTPUT_DIR / "font_zero_size.pdf"
    doc.save(output_path, garbage=4)
    doc.close()
    
    print(f"✅ Created {output_path}")
    print("   Expected: FAIL - Invisible (zero-size) text detected")
    return output_path


def create_excessive_fonts():
    """
    Creates PDF with many unique fonts.
    Expected: REVIEW - "Excessive number of unique fonts"
    
    Note: Due to PyMuPDF limitations, we cannot actually create 50+ unique fonts.
    This test demonstrates the concept but may not trigger the actual threshold.
    """
    doc = fitz.open(BASE_PDF)
    
    # We'll just verify the existing PDF has reasonable number of fonts
    # and note this limitation in the test
    
    output_path = OUTPUT_DIR / "font_excessive_unique.pdf"
    doc.save(output_path, garbage=4)
    doc.close()
    
    print(f"✅ Created {output_path}")
    print("   Expected: REVIEW - Excessive number of unique fonts")
    print("   Note: This is a copy of base PDF. Creating 50+ unique fonts")
    print("         programmatically is not feasible with PyMuPDF standard fonts.")
    print("         This test serves as a placeholder for manual testing.")
    return output_path


def create_abusive_font_switching():
    """
    Creates PDF with >15 font switches in a single line.
    Expected: REVIEW - "Abusive font switching within text line"
    
    Note: PyMuPDF's text grouping may not preserve individual font spans
    when using insert_text. This test uses a workaround approach.
    """
    doc = fitz.open(BASE_PDF)
    page = doc[0]
    
    # Use textwriter for more control over font positioning
    writer = fitz.TextWriter(page.rect)
    
    # Create text with alternating fonts on same line
    # Valid base14 font basenames: helv, tiro, cour, symb, zadb
    fonts = [
        fitz.Font("helv"),
        fitz.Font("tiro"),  
        fitz.Font("cour")
    ]
    
    x_pos = 50
    y_pos = 100
    
    # Insert 20 words with alternating fonts
    for i in range(20):
        font = fonts[i % len(fonts)]
        text = f"Word{i} "
        
        # Write text at specific position
        writer.append(
            (x_pos, y_pos),
            text,
            font=font,
            fontsize=10
        )
        x_pos += 35
    
    # Commit the text to the page
    writer.write_text(page)
    
    output_path = OUTPUT_DIR / "font_abusive_switching.pdf"
    doc.save(output_path, garbage=4, deflate=True)
    doc.close()
    
    print(f"✅ Created {output_path}")
    print("   Expected: REVIEW - Abusive font switching within text line")
    return output_path


if __name__ == "__main__":
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    
    print("\n" + "="*60)
    print("  Generating Font Sanity Mutation PDFs")
    print("="*60 + "\n")
    
    create_zero_size_text()
    create_excessive_fonts()
    create_abusive_font_switching()
    
    print("\n" + "="*60)
    print("  Font sanity mutations complete!")
    print("="*60)
