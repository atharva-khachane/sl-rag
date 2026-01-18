"""
Mutation Generator: Page Count Violations
Creates PDFs that violate page count rules for testing.
"""
import fitz
from pathlib import Path

BASE_PDF = Path("layer_1/tests/test_mutations/original/Procurement_Goods.pdf")
OUTPUT_DIR = Path("layer_1/tests/test_docs/structural_tests")


def create_excessive_pages():
    """
    Creates PDF with >1000 pages.
    Expected: FAIL - "PDF exceeds maximum allowed page count"
    """
    # Create a new document
    doc = fitz.open()
    
    # Add 1001 pages with minimal content to keep file size manageable
    for i in range(1001):
        page = doc.new_page(width=595, height=842)  # A4 size
        
        # Add minimal text to avoid being completely empty
        if i % 100 == 0:  # Only add text every 100 pages to save space
            page.insert_text(
                (50, 50),
                f"Page {i+1} of 1001",
                fontsize=10
            )
    
    output_path = OUTPUT_DIR / "page_count_excessive.pdf"
    doc.save(output_path, garbage=4, deflate=True)  # Compress to reduce size
    doc.close()
    
    print(f"✅ Created {output_path}")
    print(f"   Size: {output_path.stat().st_size / 1024:.1f} KB")
    print("   Expected: FAIL - PDF exceeds maximum allowed page count")
    return output_path


def create_zero_pages():
    """
    Creates malformed PDF with zero pages.
    Expected: FAIL - "PDF has zero pages"
    
    Note: This is tricky as PyMuPDF may not allow truly empty PDFs.
    We'll create a minimal PDF and manipulate the page tree.
    """
    # Create a minimal PDF structure with no pages
    # This requires direct PDF manipulation
    
    output_path = OUTPUT_DIR / "page_count_zero.pdf"
    
    # Create minimal PDF with corrupted page tree
    pdf_content = b"""%PDF-1.4
1 0 obj
<<
/Type /Catalog
/Pages 2 0 R
>>
endobj
2 0 obj
<<
/Type /Pages
/Count 0
/Kids []
>>
endobj
xref
0 3
0000000000 65535 f 
0000000009 00000 n 
0000000058 00000 n 
trailer
<<
/Size 3
/Root 1 0 R
>>
startxref
108
%%EOF
"""
    
    with open(output_path, "wb") as f:
        f.write(pdf_content)
    
    print(f"✅ Created {output_path}")
    print("   Expected: FAIL - PDF has zero pages")
    return output_path


if __name__ == "__main__":
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    
    print("\n" + "="*60)
    print("  Generating Page Count Mutation PDFs")
    print("="*60 + "\n")
    
    create_excessive_pages()
    create_zero_pages()
    
    print("\n" + "="*60)
    print("  Page count mutations complete!")
    print("="*60)
