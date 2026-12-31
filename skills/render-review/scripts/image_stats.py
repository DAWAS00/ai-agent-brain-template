"""Exposure and colour numbers for a render, or a base colour texture checked against PBR bounds.

    python -I image_stats.py RENDER.png [--json]
    python -I image_stats.py --albedo BASECOLOR.png [--json]

Reads the image only. Needs numpy and Pillow. Prints one number per line, or JSON.
"""
import json, sys
import numpy as np
from PIL import Image


def linear(s):
    return np.where(s <= 0.04045, s / 12.92, ((s + 0.055) / 1.055) ** 2.4)


def load(path):
    img = Image.open(path)
    if img.mode not in ("RGB", "RGBA"):
        img = img.convert("RGBA" if "A" in img.getbands() else "RGB")
    a = np.asarray(img).astype(np.float64) / 255.0
    if a.shape[2] == 4:
        keep = a[..., 3] > 0.5
        return a[..., :3][keep]
    return a[..., :3].reshape(-1, 3)


def stats(rgb):
    lin = linear(rgb)
    y = lin @ [0.2126, 0.7152, 0.0722]                      # linear luminance
    v = rgb @ [0.2126, 0.7152, 0.0722]                      # display value, 0-1
    mx, mn = rgb.max(1), rgb.min(1)
    sat = np.where(mx > 0, (mx - mn) / np.maximum(mx, 1e-6), 0)
    lo, hi = np.maximum(np.percentile(y, [10, 90]), linear(np.array(0.5 / 255)))   # floor: half a step of 8-bit
    return {
        "pixels": int(len(rgb)),
        "mean_display_value": round(float(v.mean()), 3),
        "stops_from_mid_grey": round(float(np.log2(max(y.mean(), 1e-6) / 0.18)), 2),
        "clipped_white_pct": round(100 * float((mn >= 250 / 255).mean()), 2),
        "crushed_black_pct": round(100 * float((mx <= 5 / 255).mean()), 2),
        "midtone_share_pct": round(100 * float(((v > 0.25) & (v < 0.75)).mean()), 1),
        "contrast_p90_p10_stops": round(float(np.log2(max(hi, 1e-6) / max(lo, 1e-6))), 2),
        "saturation_mean": round(float(sat.mean()), 3),
    }


def albedo(rgb):
    v = (rgb @ [0.2126, 0.7152, 0.0722]) * 255
    return {
        "pixels": int(len(rgb)),
        "below_30_srgb_pct": round(100 * float((v < 30).mean()), 2),
        "below_50_srgb_pct": round(100 * float((v < 50).mean()), 2),
        "above_240_srgb_pct": round(100 * float((v > 240).mean()), 2),
        "mean_srgb": round(float(v.mean()), 1),
        "note": "dielectric base colour should sit between 30-50 and about 240 sRGB; metals 180-255",
    }


def main(argv):
    as_json = "--json" in argv
    args = [a for a in argv if not a.startswith("--")]
    if len(args) != 1:
        sys.exit(__doc__)
    rgb = load(args[0])
    out = albedo(rgb) if "--albedo" in argv else stats(rgb)
    if as_json:
        print(json.dumps(out, indent=1))
    else:
        for k, val in out.items():
            print(f"{k}: {val}")


if __name__ == "__main__":
    main(sys.argv[1:])
