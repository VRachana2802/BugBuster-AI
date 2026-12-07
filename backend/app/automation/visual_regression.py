from io import BytesIO

from PIL import Image, ImageChops


def compare_images(baseline: bytes, current: bytes, threshold: float = 0.01) -> dict:
    """Pixel-diff two screenshots. Returns diff ratio and pass/fail vs threshold."""
    a = Image.open(BytesIO(baseline)).convert("RGB")
    b = Image.open(BytesIO(current)).convert("RGB")
    if a.size != b.size:
        return {"match": False, "diff_ratio": 1.0, "reason": f"size mismatch {a.size} vs {b.size}"}
    diff = ImageChops.difference(a, b).convert("L")
    changed = sum(1 for px in diff.getdata() if px > 0)
    ratio = changed / (a.size[0] * a.size[1])
    return {"match": ratio <= threshold, "diff_ratio": round(ratio, 6)}
