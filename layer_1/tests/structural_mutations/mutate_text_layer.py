"""
Mutation Generator: Text Layer Violations
Creates PDFs that violate text layer presence rules for testing.
"""
import fitz
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import io

OUTPUT_DIR = Path("layer_1/tests/test_docs/structural_tests")


def create_image_only_pdf():
    """
    Creates PDF with only images, no extractable text layer.
    Expected: REVIEW - "No extractable text found in any page"
    """
    doc = fitz.open()
    
    # Create 2 pages with only images (no text layer)
    for page_num in range(2):
        page = doc.new_page(width=595, height=842)  # A4 size
        
        # Create a simple image using PIL
        img = Image.new('RGB', (400, 200), color=(255, 255, 255))
        draw = ImageDraw.Draw(img)
        
        # Draw some shapes and "text as image" (not extractable text)
        draw.rectangle([10, 10, 390, 190], outline=(0, 0, 0), width=2)
        draw.text(
            (50, 50),
            f"This is page {page_num + 1}\\n(Text rendered as image)",
            fill=(0, 0, 0)
        )
        draw.ellipse([150, 100, 250, 150], fill=(200, 200, 255), outline=(0, 0, 255))
        
        # Convert PIL image to bytes
        img_bytes = io.BytesIO()
        img.save(img_bytes, format='PNG')
        img_bytes.seek(0)
        
        # Insert image into PDF (no text layer)
        img_rect = fitz.Rect(100, 100, 500, 300)
        page.insert_image(img_rect, stream=img_bytes.read())
    
    output_path = OUTPUT_DIR / "textlayer_image_only.pdf"
    doc.save(output_path, garbage=4)
    doc.close()
    
    print(f"✅ Created {output_path}")
    print("   Expected: REVIEW - No extractable text found in any page")
    return output_path


if __name__ == "__main__":
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    
    print("\n" + "="*60)
    print("  Generating Text Layer Mutation PDFs")
    print("="*60 + "\n")
    
    create_image_only_pdf()
    
    print("\n" + "="*60)
    print("  Text layer mutations complete!")
    print("="*60)
