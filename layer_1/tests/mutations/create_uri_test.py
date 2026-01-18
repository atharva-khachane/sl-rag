"""
Script 1: Inject Safe URI Action
Expected: PASS + externalReferencesDetected=True

This adds a real PDF link annotation (passive external reference).
"""
import fitz
from pathlib import Path

# Paths
SRC = Path("layer_1/tests/test_mutations/original/Procurement_Goods.pdf")
DST = Path("layer_1/tests/test_mutations/mutated/uri.pdf")

def inject_uri():
    doc = fitz.open(SRC)
    page = doc.load_page(0)

    # Create a visible link rectangle
    rect = fitz.Rect(50, 50, 300, 80)

    # Insert URI link annotation
    page.insert_link({
        "kind": fitz.LINK_URI,
        "from": rect,
        "uri": "https://example.com/test"
    })

    doc.save(DST)
    doc.close()

    print(f"✅ Created {DST}")
    print("   Expected: PASS + externalReferencesDetected=True")

if __name__ == "__main__":
    inject_uri()
