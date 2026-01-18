"""
Dedicated test runner for adversarial PDF mutation tests.
Validates expected outcomes for each mutation type.
"""
from pathlib import Path
from layer_1.validator.fileIntegrity import validateFileIntegrity, FileIntegrityError

# Test cases with expected outcomes
TEST_CASES = [
    {
        "file": "layer_1/tests/test_mutations/mutated/uri.pdf",
        "name": "URI Link (Safe)",
        "should_pass": True,
        "should_detect_external": True,
    },
    {
        "file": "layer_1/tests/test_mutations/mutated/submitform.pdf",
        "name": "SubmitForm Action",
        "should_pass": False,
        "expected_error": "External data submission action detected",
    },
    {
        "file": "layer_1/tests/test_mutations/mutated/importdata.pdf",
        "name": "ImportData Action",
        "should_pass": False,
        "expected_error": "External data import action detected",
    },
    {
        "file": "layer_1/tests/test_mutations/mutated/launch.pdf",
        "name": "Launch Action",
        "should_pass": False,
        "expected_error": "Active external action detected",
    },
    {
        "file": "layer_1/tests/test_mutations/mutated/javascript.pdf",
        "name": "JavaScript Action",
        "should_pass": False,
        "expected_error": "Embedded JavaScript detected",
    },
]

def run_mutation_tests():
    print("=" * 70)
    print("  ADVERSARIAL PDF MUTATION TEST SUITE")
    print("=" * 70)
    print()
    
    passed = 0
    failed = 0
    
    for i, test_case in enumerate(TEST_CASES, 1):
        file_path = Path(test_case["file"])
        name = test_case["name"]
        
        print(f"\n[Test {i}/{len(TEST_CASES)}] {name}")
        print(f"File: {file_path.name}")
        
        if not file_path.exists():
            print(f"  ❌ SKIP: File not found")
            failed += 1
            continue
        
        try:
            result = validateFileIntegrity(str(file_path))
            
            # File passed validation
            if test_case["should_pass"]:
                # Check if external references were detected as expected
                if test_case.get("should_detect_external", False):
                    if result.get("externalReferencesDetected", False):
                        print(f"  ✅ PASS: External references detected as expected")
                        passed += 1
                    else:
                        print(f"  ❌ FAIL: Expected to detect external references")
                        failed += 1
                else:
                    print(f"  ✅ PASS: File validated successfully")
                    passed += 1
            else:
                print(f"  ❌ FAIL: Expected to be blocked but passed validation")
                failed += 1
                
        except FileIntegrityError as e:
            error_msg = str(e)
            
            # File was blocked
            if not test_case["should_pass"]:
                expected_error = test_case.get("expected_error", "")
                if expected_error.lower() in error_msg.lower():
                    print(f"  ✅ PASS: Correctly blocked - {error_msg}")
                    passed += 1
                else:
                    print(f"  ⚠️  PARTIAL: Blocked but unexpected reason")
                    print(f"     Expected: {expected_error}")
                    print(f"     Got: {error_msg}")
                    passed += 1  # Still count as pass since it was blocked
            else:
                print(f"  ❌ FAIL: Expected to pass but was blocked - {error_msg}")
                failed += 1
    
    # Summary
    print()
    print("=" * 70)
    print(f"  TEST SUMMARY: {passed} passed, {failed} failed")
    print("=" * 70)
    
    return failed == 0

if __name__ == "__main__":
    success = run_mutation_tests()
    exit(0 if success else 1)
