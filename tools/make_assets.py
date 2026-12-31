"""Erzeugt Hintergrundbild und Farbschema neu: python3 tools/make_assets.py (braucht numpy, pillow)"""
from pathlib import Path
import numpy as np
from PIL import Image

SHARE = Path(__file__).resolve().parent.parent / "system_files/usr/share"
W, H = 3840, 2160
rng = np.random.default_rng(7)

def noise(octaves, start):
    out, amp, total = np.zeros((H, W), np.float32), 1.0, 0.0
    for o in range(octaves):
        n = start * 2**o
        grid = rng.random((n * 9 // 16 + 2, n + 2)).astype(np.float32)
        out += amp * np.asarray(Image.fromarray(grid).resize((W, H), Image.BICUBIC))
        total += amp
        amp *= 0.55
    return out / total

y, x = np.mgrid[0:H, 0:W].astype(np.float32)
u, v = (x - W * 0.52) / W, (y - H * 0.47) / W
a = np.deg2rad(-28)
along, across = u * np.cos(a) + v * np.sin(a), -u * np.sin(a) + v * np.cos(a)
n1, n2, n3 = noise(7, 5), noise(7, 7), noise(6, 4)
across = across + (n1 - 0.5) * 0.10
core = np.exp(-(along / 0.34) ** 2)
band = np.exp(-(across / (0.055 + 0.045 * core)) ** 2)
glow = np.exp(-(across / 0.20) ** 2)
dust = np.clip((n2 - 0.47) * 6, 0, 1) * np.exp(-((across - 0.006) / 0.045) ** 2)
light = band * (0.30 + 0.85 * core) * (0.45 + 1.1 * n1) * (1 - 0.80 * dust)

rgb = np.zeros((H, W, 3), np.float32) + np.array([7, 7, 20], np.float32)
rgb += glow[..., None] * np.array([26, 18, 62], np.float32) * (0.5 + n3[..., None])
mix = np.clip((n3 - 0.36) * 3.6, 0, 1)[..., None]
rgb += light[..., None] * (np.array([70, 120, 225]) * (1 - mix) + np.array([165, 80, 215]) * mix)
rgb += (light * core * band)[..., None] * np.array([110, 85, 60], np.float32)

stars = np.zeros((H, W), np.float32)
def sprinkle(count, lo, hi, weight=None):
    sx, sy = rng.integers(0, W, count), rng.integers(0, H, count)
    b = lo + (hi - lo) * rng.random(count) ** 5
    if weight is not None:
        b = b * (rng.random(count) < weight[sy, sx])
    stars[sy, sx] = np.maximum(stars[sy, sx], b)
sprinkle(14000, 25, 200)
sprinkle(120000, 20, 170, np.clip(light, 0, 1))
# Helle Mitte dämpfen, dunkle Bereiche und Farbton behalten
peak = rgb.max(axis=2, keepdims=True)
rgb *= 215 * (1 - np.exp(-peak / 215)) / np.maximum(peak, 1)
rgb += stars[..., None] * np.array([0.92, 0.95, 1.0])
big = np.zeros((H, W), np.float32)
for _ in range(110):
    big[rng.integers(2, H - 2), rng.integers(2, W - 2)] = 255
k = np.exp(-(np.arange(-8, 9) / 2.2) ** 2 / 2)
k = (k / k.sum()).astype(np.float32)
soft = sum(np.roll(big, i - 8, 0) * k[i] for i in range(17))
soft = sum(np.roll(soft, i - 8, 1) * k[i] for i in range(17))
rgb += (soft * 26)[..., None] * np.array([0.85, 0.92, 1.0])
rgb += rng.normal(0, 1.1, (H, W, 1))

out = SHARE / "wallpapers/Milkyway/contents/images/3840x2160.jpg"
Image.fromarray(np.clip(rgb, 0, 255).astype(np.uint8)).save(out, quality=91, subsampling=0)

common = {
    "DecorationFocus": "139,108,255", "DecorationHover": "92,200,255",
    "ForegroundActive": "92,200,255", "ForegroundInactive": "160,162,190",
    "ForegroundLink": "110,185,255", "ForegroundNegative": "255,107,129",
    "ForegroundNeutral": "255,190,92", "ForegroundNormal": "236,237,250",
    "ForegroundPositive": "92,220,160", "ForegroundVisited": "190,140,255",
}
bg = {"Button": ("38,37,66", "46,44,80"), "Complementary": ("16,16,34", "24,23,46"),
      "Header": ("22,21,43", "28,27,53"), "Selection": ("98,70,214", "82,58,186"),
      "Tooltip": ("28,27,53", "36,35,64"), "View": ("18,18,36", "24,23,46"),
      "Window": ("26,25,49", "32,31,58")}
s = ["[General]", "ColorScheme=Milkyway", "Name=Milkyway", "", "[KDE]", "contrast=4", ""]
for name, (normal, alt) in bg.items():
    s += [f"[Colors:{name}]", f"BackgroundAlternate={alt}", f"BackgroundNormal={normal}"]
    fg = dict(common, ForegroundInactive="215,208,250", ForegroundActive="255,255,255",
              ForegroundLink="190,225,255") if name == "Selection" else common
    s += [f"{k}={v}" for k, v in fg.items()] + [""]
s += ["[WM]", "activeBackground=22,21,43", "activeBlend=236,237,250", "activeForeground=236,237,250",
      "inactiveBackground=26,25,49", "inactiveBlend=160,162,190", "inactiveForeground=160,162,190", ""]
(SHARE / "color-schemes/Milkyway.colors").write_text("\n".join(s))
