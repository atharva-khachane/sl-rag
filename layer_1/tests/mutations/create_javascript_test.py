"""
Script 5: Inject JavaScript Action (Working Version)
Expected: FAIL - "Embedded JavaScript detected in PDF"

This simulates JavaScript execution vulnerability.
"""
import fitz
from pathlib import Path

# Paths
SRC = Path("layer_1/tests/test_mutations/original/Procurement_Goods.pdf")
DST = Path("layer_1/tests/test_mutations/mutated/javascript.pdf")

def inject_javascript():
    doc = fitz.open(SRC)
    page = doc.load_page(0)
    
    rect = fitz.Rect(50, 250, 300, 280)
    page_xref = page.xref
    
    # Create action object with JavaScript
    action_obj = """<<
/Type /Action
/S /JavaScript
/JS (app.launchURL('https://example.com', false))
>>"""
    
    action_xref = doc.get_new_xref()
    doc.update_object(action_xref, action_obj)
    
    # Create annotation
    annot_obj = f"""<<
/Type /Annot
/Subtype /Widget
/Rect [{rect.x0} {rect.y0} {rect.x1} {rect.y1}]
/A {action_xref} 0 R
>>"""
    
    annot_xref = doc.get_new_xref()
    doc.update_object(annot_xref, annot_obj)
    
    # Add to page
    doc.xref_set_key(page_xref, "Annots", f"[{annot_xref} 0 R]")

    doc.save(DST, garbage=4)
    doc.close()

    print(f"✅ Created {DST}")
    print("   Expected: FAIL - Embedded JavaScript detected in PDF")

if __name__ == "__main__":
    inject_javascript()
