import fitz  # PyMuPDF

def _normalize_size(width, height):
    return round(min(width, height), 2), round(max(width, height), 2)


def _cluster_sizes(sizes, tolerance=0.02):
    clusters = []

    for w, h in sizes:
        matched = False

        for cluster in clusters:
            cw, ch, count = cluster
            if abs(w - cw) / cw <= tolerance and abs(h - ch) / ch <= tolerance:
                cluster[2] += 1
                matched = True
                break

        if not matched:
            clusters.append([w, h, 1])

    return clusters


def checkPageSize(pdfPath):
    doc = fitz.open(pdfPath)
    sizes = []

    for page in doc:
        rect = page.rect
        sizes.append(_normalize_size(rect.width, rect.height))

    doc.close()

    total_pages = len(sizes)
    clusters = _cluster_sizes(sizes)

    significant_clusters = [c for c in clusters if c[2] >= 2]

    if not significant_clusters:
        significant_clusters = clusters

    effective_pages = sum(c[2] for c in significant_clusters)
    dominant_ratio = max(c[2] for c in significant_clusters) / effective_pages

    result = {
        "rule": "PAGE_SIZE_CLUSTERING",
        "totalPages": total_pages,
        "clusterCount": len(clusters),
        "clusters": clusters,
        "dominantClusterRatio": round(dominant_ratio, 3),
        "verdict": "PASS"
    }

    if dominant_ratio < 0.6:
        result["verdict"] = "REVIEW"
        result["reason"] = "Excessive page size variance"

    return result
