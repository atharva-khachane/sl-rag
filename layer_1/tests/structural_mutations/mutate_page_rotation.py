"""
Mutation Generator: Page Rotation Violations
Creates PDFs that violate page rotation rules for testing.
"""
import fitz
from pathlib import Path

BASE_PDF = Path("layer_1/tests/test_mutations/original/Procurement_Goods.pdf")
OUTPUT_DIR = Path("layer_1/tests/test_docs/structural_tests")


def create_nonstandard_rotation():
    """
    Creates PDF with non-orthogonal page rotation (e.g., 45 degrees).
    Expected: REVIEW - "Non-orthogonal page rotation detected"
    """
    doc = fitz.open(BASE_PDF)
    
    # Set non-standard rotation for multiple pages
    for page_num in range(min(3, len(doc))):  # First 3 pages
        page = doc[page_num]
        page_xref = page.xref
        
        # Set rotation to 45 degrees (non-standard)
        # Must use xref_set_key to set arbitrary values
        doc.xref_set_key(page_xref, "Rotate", "45")
    
    output_path = OUTPUT_DIR / "rotation_nonstandard.pdf"
    # Important: Use clean save to preserve xref changes
    doc.save(output_path, garbage=0, clean=False, deflate=False)
    doc.close()
    
    print(f"✅ Created {output_path}")
    print("   Expected: REVIEW - Non-orthogonal page rotation detected")
    return output_path


if __name__ == "__main__":
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    
    print("\n" + "="*60)
    print("  Generating Page Rotation Mutation PDFs")
    print("="*60 + "\n")
    
    create_nonstandard_rotation()
    
    print("\n" + "="*60)
    print("  Page rotation mutations complete!")
    print("="*60)
