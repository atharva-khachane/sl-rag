from pathlib import Path
from layer_1.validator.fileIntegrity import validateFileIntegrity, FileIntegrityError

TEST_DIR = Path('layer_1/tests/test_docs')

def runTests():
    for category in TEST_DIR.iterdir():
        if not category.is_dir():
            continue

        print(f"\n=== Testing category: {category.name.upper()} ===")

        # Process all files recursively within this category
        for file in category.rglob('*'):
            if not file.is_file():
                continue

            print(f"\nFile: {file.relative_to(category)}")
            try:
                result = validateFileIntegrity(str(file))
                print("PASS")
                for k, v in result.items():
                    print(f"  {k}: {v}")
            except FileIntegrityError as e:
                print("FAIL")
                print(f"  Reason: {str(e)}")


if __name__ == "__main__":
    runTests()
