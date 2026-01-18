"""
Master Mutation Generator: Structural Validation Tests
Generates all contaminated PDFs for testing structural validation rules.
"""
import sys
from pathlib import Path

# Add parent directory to path for imports
sys.path.insert(0, str(Path(__file__).parent))

from mutate_font_sanity import create_zero_size_text, create_excessive_fonts, create_abusive_font_switching
from mutate_page_count import create_excessive_pages, create_zero_pages
from mutate_page_rotation import create_nonstandard_rotation
from mutate_page_size import create_excessive_size_variance
from mutate_text_layer import create_image_only_pdf
from mutate_object_graph import create_javascript_injection


def main():
    print("=" * 70)
    print("  Generating All Structural Validation Mutation PDFs")
    print("=" * 70)
    print()
    
    mutations = [
        # Font Sanity (3 mutations)
        ("Font Sanity - Zero Size Text", create_zero_size_text),
        ("Font Sanity - Excessive Fonts", create_excessive_fonts),
        ("Font Sanity - Abusive Switching", create_abusive_font_switching),
        
        # Page Count (2 mutations)
        ("Page Count - Excessive Pages", create_excessive_pages),
        ("Page Count - Zero Pages", create_zero_pages),
        
        # Page Rotation (1 mutation)
        ("Page Rotation - Non-standard", create_nonstandard_rotation),
        
        # Page Size (1 mutation)
        ("Page Size - Excessive Variance", create_excessive_size_variance),
        
        # Text Layer (1 mutation)
        ("Text Layer - Image Only", create_image_only_pdf),
        
        # Object Graph (1 mutation)
        ("Object Graph - JavaScript", create_javascript_injection),
    ]
    
    generated = []
    failed = []
    
    for i, (name, func) in enumerate(mutations, 1):
        print(f"\n[{i}/{len(mutations)}] {name}")
        print("-" * 70)
        try:
            result = func()
            generated.append((name, result))
        except Exception as e:
            print(f"   ❌ Error: {e}")
            failed.append((name, str(e)))
    
    # Summary
    print()
    print("=" * 70)
    print("  Generation Summary")
    print("=" * 70)
    print(f"✅ Successfully generated: {len(generated)}/{len(mutations)}")
    
    if generated:
        print("\nGenerated PDFs:")
        for name, path in generated:
            print(f"  • {path.name}")
    
    if failed:
        print(f"\n❌ Failed: {len(failed)}")
        for name, error in failed:
            print(f"  • {name}: {error}")
    
    print()
    print("=" * 70)
    print("  Next Steps")
    print("=" * 70)
    print("1. Generate STEP-0 reports for mutation PDFs:")
    print("   python -m layer_1.tests.testFileIntegrity")
    print()
    print("2. Run structural validation tests:")
    print("   pytest layer_1/tests/test_structural_validators.py -v")
    print()
    print("=" * 70)


if __name__ == "__main__":
    main()
