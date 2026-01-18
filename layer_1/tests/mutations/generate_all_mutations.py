"""
Master Script: Generate All Mutation PDFs
Runs all mutation scripts to create adversarial test PDFs.
"""
import sys
from pathlib import Path

# Add parent directory to path for imports
sys.path.insert(0, str(Path(__file__).parent))

from create_uri_test import inject_uri
from create_submitform_test import inject_submitform
from create_importdata_test import inject_importdata
from create_launch_test import inject_launch
from create_javascript_test import inject_javascript

def main():
    print("=" * 60)
    print("  Generating Adversarial PDF Test Cases")
    print("=" * 60)
    print()
    
    mutations = [
        ("URI (Safe Link)", inject_uri),
        ("SubmitForm (Data Exfiltration)", inject_submitform),
        ("ImportData (External Data)", inject_importdata),
        ("Launch (File Execution)", inject_launch),
        ("JavaScript (Script Execution)", inject_javascript),
    ]
    
    for name, func in mutations:
        print(f"\n[{name}]")
        try:
            func()
        except Exception as e:
            print(f"   ❌ Error: {e}")
    
    print()
    print("=" * 60)
    print("  All mutation PDFs generated!")
    print("=" * 60)
    print()
    print("Next step: Run tests with:")
    print("  python -m layer_1.tests.testMutations")

if __name__ == "__main__":
    main()
