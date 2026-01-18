"""
Mutation Generator: Page Size Violations
Creates PDFs that violate page size clustering rules for testing.
"""
import fitz
from pathlib import Path

OUTPUT_DIR = Path("layer_1/tests/test_docs/structural_tests")


def create_excessive_size_variance():
    """
    Creates PDF with excessive page size variance.
    Expected: REVIEW - "Excessive page size variance"
    
    Creates a 10-page PDF where sizes vary wildly so that
    the dominant cluster ratio is < 0.6
    """
    doc = fitz.open()
    
    # Define various page sizes (width, height in points)
    # We want no dominant size, so each appears roughly equally
    page_sizes = [
        (595, 842),   # A4 portrait
        (612, 792),   # US Letter portrait
        (842, 595),   # A4 landscape
        (792, 612),   # US Letter landscape
        (498, 709),   # B5
        (709, 498),   # B5 landscape
        (612, 1008),  # US Legal
        (420, 595),   # A5
        (297, 420),   # A6
        (515, 728),   # B5+ custom
    ]
    
    # Create 10 pages, each with different size
    for i, (width, height) in enumerate(page_sizes):
        page = doc.new_page(width=width, height=height)
        
        # Add some text to each page
        page.insert_text(
            (50, 50),
            f"Page {i+1} - Size: {width}x{height}",
            fontsize=12
        )
    
    output_path = OUTPUT_DIR / "pagesize_excessive_variance.pdf"
    doc.save(output_path, garbage=4)
    doc.close()
    
    print(f"✅ Created {output_path}")
    print("   Expected: REVIEW - Excessive page size variance")
    return output_path


if __name__ == "__main__":
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    
    print("\n" + "="*60)
    print("  Generating Page Size Mutation PDFs")
    print("="*60 + "\n")
    
    create_excessive_size_variance()
    
    print("\n" + "="*60)
    print("  Page size mutations complete!")
    print("="*60)
