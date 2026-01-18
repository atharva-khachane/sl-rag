# Structural Validation Mutation Tests

This directory contains mutation generators and tests for the structural validation layer.

## Overview

The structural validation layer has 6 rules that check PDF integrity:

1. **Font Sanity** - Detects invisible text, excessive fonts, abusive font switching
2. **Page Count** - Validates page count (1-1000 pages)
3. **Page Rotation** - Ensures orthogonal rotations only (0°, 90°, 180°, 270°)
4. **Page Size** - Detects excessive variance in page dimensions  
5. **Text Layer** - Identifies image-only documents
6. **Object Graph** - Detects JavaScript and malicious objects

## Mutation Types

### Font Sanity (3 mutations)

| Mutation | File | Expected Verdict | Detection Reason |
|----------|------|------------------|------------------|
| Zero-size text | `font_zero_size.pdf` | FAIL | Invisible text detected |
| Excessive fonts | `font_excessive_unique.pdf` | REVIEW | >50 unique fonts |
| Abusive switching | `font_abusive_switching.pdf` | REVIEW | >15 font changes per line |

### Page Count (2 mutations)

| Mutation | File | Expected Verdict | Detection Reason |
|----------|------|------------------|------------------|
| Excessive pages | `page_count_excessive.pdf` | FAIL | >1000 pages |
| Zero pages | `page_count_zero.pdf` | FAIL | 0 pages |

### Page Rotation (1 mutation)

| Mutation | File | Expected Verdict | Detection Reason |
|----------|------|------------------|------------------|
| Non-standard | `rotation_nonstandard.pdf` | REVIEW | Rotation not 0/90/180/270 |

### Page Size (1 mutation)

| Mutation | File | Expected Verdict | Detection Reason |
|----------|------|------------------|------------------|
| Excessive variance | `pagesize_excessive_variance.pdf` | REVIEW | Dominant cluster ratio <0.6 |

### Text Layer (1 mutation)

| Mutation | File | Expected Verdict | Detection Reason |
|----------|------|------------------|------------------|
| Image only | `textlayer_image_only.pdf` | REVIEW | No extractable text |

### Object Graph (1 mutation)

| Mutation | File | Expected Verdict | Detection Reason |
|----------|------|------------------|------------------|
| JavaScript | `objectgraph_javascript.pdf` | FAIL | JavaScript in xref |

## Usage

### Generate All Mutations

```powershell
cd c:\Users\khach\Downloads\Capstone\Code
python -m layer_1.tests.structural_mutations.generate_all
```

This creates 9 contaminated PDFs in `layer_1/tests/test_docs/structural_tests/`.

### Generate Individual Mutations

```powershell
python -m layer_1.tests.structural_mutations.mutate_font_sanity
python -m layer_1.tests.structural_mutations.mutate_page_count
python -m layer_1.tests.structural_mutations.mutate_page_rotation
python -m layer_1.tests.structural_mutations.mutate_page_size
python -m layer_1.tests.structural_mutations.mutate_text_layer
python -m layer_1.tests.structural_mutations.mutate_object_graph
```

### Run Unit Tests

```powershell
cd c:\Users\khach\Downloads\Capstone\Code
pytest layer_1/tests/test_structural_validators.py -v
```

Expected: All tests should PASS (meaning each mutation is correctly detected).

### Run Full Validation Pipeline

1. **Generate STEP-0 reports** (file integrity prerequisite):
   ```powershell
   python -m layer_1.tests.testFileIntegrity
   ```

2. **Run structural validation**:
   ```powershell
   python -m layer_1.tests.testStructuralIntegrity
   ```

## File Structure

```
structural_mutations/
├── __init__.py
├── generate_all.py              # Master generator
├── mutate_font_sanity.py        # Font sanity mutations
├── mutate_page_count.py         # Page count mutations  
├── mutate_page_rotation.py      # Page rotation mutations
├── mutate_page_size.py          # Page size mutations
├── mutate_text_layer.py         # Text layer mutations
├── mutate_object_graph.py       # Object graph mutations
└── README.md                    # This file

test_docs/structural_tests/      # Generated mutation PDFs
```

## Dependencies

- **PyMuPDF (fitz)** - PDF manipulation
- **Pillow (PIL)** - Image generation
- **pytest** - Test framework

## Notes

- Some mutations (like excessive fonts) may be challenging due to PyMuPDF limitations
- The zero-page PDF uses raw PDF structure manipulation
- JavaScript injection reuses patterns from existing file integrity tests
- All mutations are designed to trigger specific validation rules
