"""
Script 4: Inject Launch Action (Working Version - Fixed)
Expected: FAIL - "Active external action detected in PDF"

This simulates file execution vulnerability (using safe dummy path).
"""
import fitz
from pathlib import Path

# Paths
SRC = Path("layer_1/tests/test_mutations/original/Procurement_Goods.pdf")
DST = Path("layer_1/tests/test_mutations/mutated/launch.pdf")

def inject_launch():
    doc = fitz.open(SRC)
    page = doc.load_page(0)
    
    rect = fitz.Rect(50, 200, 300, 230)
    page_xref = page.xref
    
    # Create action object with Launch
    action_obj = """<<
/Type /Action
/S /Launch
/F (file:///C:/DO_NOT_OPEN.txt)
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
    print("   Expected: FAIL - Active external action detected in PDF")

if __name__ == "__main__":
    inject_launch()
