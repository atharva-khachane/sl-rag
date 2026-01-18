import fitz

def checkObjectGraph(pdf_path):
    doc = fitz.open(pdf_path)

    xref_len = doc.xref_length()
    obj_streams = 0
    suspicious_objects = []

    for i in range(1, xref_len):
        try:
            obj = doc.xref_object(i, compressed=True)
            if not obj:
                continue

            obj_l = obj.lower()

            if "/objstm" in obj_l:
                obj_streams += 1

            if "/js" in obj_l or "/javascript" in obj_l:
                suspicious_objects.append(i)

        except Exception:
            continue

    doc.close()

    verdict = "PASS"
    reasons = []

    if suspicious_objects:
        verdict = "FAIL"
        reasons.append("SCRIPT_OBJECTS_IN_XREF")

    if obj_streams > 0:
        reasons.append("OBJECT_STREAMS_PRESENT")

    return {
        "rule": "OBJECT_GRAPH_SANITY",
        "verdict": verdict,
        "xrefCount": xref_len,
        "objectStreams": obj_streams,
        "suspiciousObjects": suspicious_objects,
        "reasons": reasons
    }
