from pathlib import Path
import json
from layer_1.integrity_validation.fileIntegrity import runStep0

TEST_DIR = Path('layer_1/tests/test_docs')
OUTPUT_DIR = Path('layer_1/integrity_validation/output')

def runTests():
    pass_count = 0
    fail_count = 0
    
    for category in TEST_DIR.iterdir():
        if not category.is_dir():
            continue

        print(f"\n=== Testing category: {category.name.upper()} ===")

        # Process all files recursively within this category
        for file in category.rglob('*'):
            if not file.is_file():
                continue

            print(f"\nFile: {file.relative_to(category)}")
            
            # runStep0 always succeeds and writes a report
            report_path = runStep0(str(file), str(OUTPUT_DIR))
            
            # Read the report to check actual status
            with open(report_path, 'r') as f:
                report = json.load(f)
            
            status = report.get('status', 'UNKNOWN')
            
            if status == 'PASS':
                print(f"PASS - Report: {report_path.name}")
                pass_count += 1
            elif status == 'FAIL':
                print(f"FAIL - Reason: {report.get('failureReason', 'Unknown')}")
                print(f"   Report: {report_path.name}")
                fail_count += 1
            else:
                print(f"UNKNOWN STATUS - Report: {report_path.name}")
    
    print(f"\n{'='*60}")
    print(f"SUMMARY: {pass_count} passed, {fail_count} failed")
    print(f"{'='*60}")


if __name__ == "__main__":
    runTests()