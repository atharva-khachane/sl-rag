"""
Mutation Generator: Object Graph Violations
Creates PDFs that violate object graph sanity rules for testing.
"""
import fitz
from pathlib import Path

BASE_PDF = Path("layer_1/tests/test_mutations/original/Procurement_Goods.pdf")
OUTPUT_DIR = Path("layer_1/tests/test_docs/structural_tests")


def create_javascript_injection():
    """
    Creates PDF with embedded JavaScript in the object graph.
    Expected: FAIL - "SCRIPT_OBJECTS_IN_XREF"
    
    Based on the existing create_javascript_test.py pattern.
    """
    doc = fitz.open(BASE_PDF)
    page = doc.load_page(0)
    
    rect = fitz.Rect(50, 250, 300, 280)
    page_xref = page.xref
    
    # Create action object with JavaScript
    action_obj = """<<
/Type /Action
/S /JavaScript
/JS (app.alert('This PDF contains malicious JavaScript'); app.launchURL('https://malicious.com', false))
>>"""
    
    action_xref = doc.get_new_xref()
    doc.update_object(action_xref, action_obj)
    
    # Create annotation with the JavaScript action
    annot_obj = f"""<<
/Type /Annot
/Subtype /Widget
/Rect [{rect.x0} {rect.y0} {rect.x1} {rect.y1}]
/A {action_xref} 0 R
>>"""
    
    annot_xref = doc.get_new_xref()
    doc.update_object(annot_xref, annot_obj)
    
    # Add annotation to page
    doc.xref_set_key(page_xref, "Annots", f"[{annot_xref} 0 R]")
    
    output_path = OUTPUT_DIR / "objectgraph_javascript.pdf"
    doc.save(output_path, garbage=4)
    doc.close()
    
    print(f"✅ Created {output_path}")
    print("   Expected: FAIL - Embedded JavaScript detected in PDF")
    return output_path


if __name__ == "__main__":
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    
    print("\n" + "="*60)
    print("  Generating Object Graph Mutation PDFs")
    print("="*60 + "\n")
    
    create_javascript_injection()
    
    print("\n" + "="*60)
    print("  Object graph mutations complete!")
    print("="*60)
