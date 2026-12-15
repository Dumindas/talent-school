from PIL import Image, ImageDraw, ImageFont
import os

NAVY = (27, 42, 47)
GOLD = (184, 134, 58)
CREAM = (246, 239, 226)


def font(path_candidates, size):
    for p in path_candidates:
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


def make(size, path):
    img = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    border = max(1, round(size * 0.035))
    pad = size * 0.04
    draw.ellipse([pad, pad, size - pad, size - pad], fill=GOLD)
    draw.ellipse([pad + border, pad + border, size - pad - border, size - pad - border], fill=NAVY)

    ts_font = font(["C:/Windows/Fonts/segoeuib.ttf", "C:/Windows/Fonts/arialbd.ttf"], int(size * 0.42))
    bbox = draw.textbbox((0, 0), "TS", font=ts_font)
    tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
    draw.text((size / 2 - tw / 2 - bbox[0], size / 2 - th / 2 - bbox[1]), "TS", font=ts_font, fill=CREAM)

    # Accent bead on the ring, upper right.
    import math
    angle = math.radians(-45)
    r = size / 2 - pad
    cx, cy = size / 2, size / 2
    bx, by = cx + r * math.cos(angle), cy + r * math.sin(angle)
    bead_r = size * 0.055
    draw.ellipse([bx - bead_r, by - bead_r, bx + bead_r, by + bead_r], fill=GOLD)

    img.save(path, "PNG")
    print("Saved", path)


out_dir = os.path.dirname(__file__)
make(512, os.path.join(out_dir, "logo-mark-v2.png"))
make(192, os.path.join(out_dir, "favicon-v2-192.png"))
make(32, os.path.join(out_dir, "favicon-v2-32.png"))
make(800, os.path.join(out_dir, "social-avatar-800.png"))  # YouTube/Facebook profile photo
