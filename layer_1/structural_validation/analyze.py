# layer_1/structural_validation/analyze.py

import json
import datetime
import sys
from pathlib import Path

from .rules.page_rotation import checkPageRotation
from .rules.page_size import checkPageSize
from .rules.page_count import checkPageCount
from .rules.text_layer import checkTextLayer
from .rules.font_sanity import checkFontSanity
from .rules.object_graph import checkObjectGraph



# --------------------------------------------------
# STEP-1 ENTRY POINT
# --------------------------------------------------

STEP_NAME = "STEP-1-STRUCTURAL"


def load_step0_report(step0_report_path):
    with open(step0_report_path, "r", encoding="utf-8") as f:
        return json.load(f)


def initialize_report(step0_report):
    return {
        "step": STEP_NAME,
        "docHash": step0_report.get("sha256"),
        "upstream": {
            "step0Status": step0_report.get("status"),
            "step0Report": None
        },
        "verdict": "PASS",
        "riskScore": 0,
        "violations": [],
        "ruleResults": {},
        "timestamp": datetime.datetime.utcnow().isoformat()
    }


def enforce_step0_gate(step0_report):
    if step0_report.get("status") != "PASS":
        raise RuntimeError(
            "STEP-1 cannot proceed because STEP-0 did not PASS"
        )



def analyze(pdf_path, step0_report_path):
    pdf_path = Path(pdf_path)
    step0_report_path = Path(step0_report_path)

    if not pdf_path.exists():
        raise FileNotFoundError(f"PDF not found: {pdf_path}")

    if not step0_report_path.exists():
        raise FileNotFoundError(f"STEP-0 report not found: {step0_report_path}")

    step0_report = load_step0_report(step0_report_path)
    enforce_step0_gate(step0_report)

    report = initialize_report(step0_report)
    report["upstream"]["step0Report"] = str(step0_report_path)

    # --------------------------------------------------
    # RULE EXECUTION WILL BE PLUGGED HERE
    # --------------------------------------------------

    # Rule 1: Page Rotation
    rotation_result = checkPageRotation(pdf_path)
    report["ruleResults"]["PAGE_ROTATION_VALIDATION"] = rotation_result
    if rotation_result["verdict"] == "REVIEW":
        report["verdict"] = "REVIEW"
        report["violations"].append("NON_STANDARD_PAGE_ROTATION")
    
    # Rule 2: Page Size
    size_result = checkPageSize(pdf_path)
    report["ruleResults"]["PAGE_SIZE_CLUSTERING"] = size_result
    if size_result["verdict"] == "REVIEW" and report["verdict"] != "FAIL":
        report["verdict"] = "REVIEW"
        report["violations"].append("PAGE_SIZE_VARIANCE")

    # Rule 3: Page Count
    page_count_result = checkPageCount(pdf_path)
    report["ruleResults"]["PAGE_COUNT_SANITY"] = page_count_result
    if page_count_result["verdict"] == "FAIL":
        report["verdict"] = "FAIL"
        report["violations"].append("INVALID_PAGE_COUNT")

    # Rule 4: Text Layer
    text_layer_result = checkTextLayer(pdf_path)
    report["ruleResults"]["TEXT_LAYER_PRESENCE"] = text_layer_result
    if text_layer_result["verdict"] == "REVIEW" and report["verdict"] != "FAIL":
        report["verdict"] = "REVIEW"
        report["violations"].append("NO_EXTRACTABLE_TEXT")

    # Rule 5: Font Sanity
    font_sanity_result = checkFontSanity(pdf_path)
    report["ruleResults"]["FONT_SANITY"] = font_sanity_result
    if font_sanity_result["verdict"] == "FAIL":
        report["verdict"] = "FAIL"
        report["violations"].append("INVISIBLE_OR_ABUSIVE_FONT_USAGE")

    elif font_sanity_result["verdict"] == "REVIEW" and report["verdict"] != "FAIL":
        report["verdict"] = "REVIEW"
        report["violations"].append("SUSPICIOUS_FONT_USAGE")

    # Rule 6: Object Graph
    object_graph_result = checkObjectGraph(pdf_path)
    report["ruleResults"]["OBJECT_GRAPH_SANITY"] = object_graph_result
    if object_graph_result["verdict"] == "FAIL":
        report["verdict"] = "FAIL"
        report["violations"].append("FORBIDDEN_OBJECT_GRAPH_STRUCTURE")
    elif object_graph_result["verdict"] == "REVIEW" and report["verdict"] != "FAIL":
        report["verdict"] = "REVIEW"
        report["violations"].append("SUSPICIOUS_OBJECT_GRAPH")


    return report


def save_report(report, output_dir):
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    out_path = output_dir / f"{report['docHash']}_step1.json"
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(report, f, indent=2)

    return out_path


if __name__ == "__main__":
    if len(sys.argv) != 4:
        print(
            "Usage: python analyze.py <pdf_path> <step0_report_path> <output_dir>"
        )
        sys.exit(1)

    pdf_path = sys.argv[1]
    step0_report_path = sys.argv[2]
    output_dir = sys.argv[3]

    report = analyze(pdf_path, step0_report_path)
    out = save_report(report, output_dir)

    print(f"STEP-1 report written to: {out}")
