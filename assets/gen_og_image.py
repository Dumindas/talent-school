from PIL import Image, ImageDraw, ImageFont
import os

W, H = 1200, 630
NAVY = (27, 42, 47)
NAVY2 = (36, 56, 63)
GOLD = (184, 134, 58)
GOLD_LIGHT = (233, 212, 173)
CREAM = (250, 247, 242)

img = Image.new("RGB", (W, H), NAVY)
draw = ImageDraw.Draw(img)

# Vertical gradient navy -> navy2
for y in range(H):
    t = y / H
    r = int(NAVY[0] + (NAVY2[0] - NAVY[0]) * t)
    g = int(NAVY[1] + (NAVY2[1] - NAVY[1]) * t)
    b = int(NAVY[2] + (NAVY2[2] - NAVY[2]) * t)
    draw.line([(0, y), (W, y)], fill=(r, g, b))

def font(path_candidates, size):
    for p in path_candidates:
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()

serif_bold = font([
    "C:/Windows/Fonts/georgiab.ttf",
    "C:/Windows/Fonts/timesbd.ttf",
], 90)
sans_bold = font([
    "C:/Windows/Fonts/segoeuib.ttf",
    "C:/Windows/Fonts/arialbd.ttf",
], 34)
sans = font([
    "C:/Windows/Fonts/segoeui.ttf",
    "C:/Windows/Fonts/arial.ttf",
], 40)

# Crest mark (matches the site logo), pasted in from the generated PNG.
from PIL import Image as _Image
mark_path = os.path.join(os.path.dirname(__file__), "logo-mark.png")
if os.path.exists(mark_path):
    mark = _Image.open(mark_path).convert("RGBA").resize((130, 130))
    img.paste(mark, (90, 80), mark)
else:
    draw.rounded_rectangle([90, 90, 200, 200], radius=24, fill=GOLD)

# Eyebrow
draw.text((90, 230), "HOSPITALITY TRAINING & CONSULTING", font=sans_bold, fill=GOLD_LIGHT)

# Title
draw.text((88, 275), "The Talent School", font=serif_bold, fill=CREAM)

# Subtitle
draw.text((90, 400), "Corporate training & consulting", font=sans, fill=(217, 212, 200))
draw.text((90, 450), "across every department of the hotel.", font=sans, fill=(217, 212, 200))

out = os.path.join(os.path.dirname(__file__), "og-image.png")
img.save(out, "PNG")
print("Saved", out)
