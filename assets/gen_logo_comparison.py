from PIL import Image, ImageDraw, ImageFont
import os

BG = (250, 247, 242)
NAVY = (27, 42, 47)
INK2 = (90, 86, 80)

out_dir = os.path.dirname(__file__)
mark1 = Image.open(os.path.join(out_dir, "logo-mark.png")).convert("RGBA")
mark2 = Image.open(os.path.join(out_dir, "logo-mark-v2.png")).convert("RGBA")

W, H = 900, 420
img = Image.new("RGB", (W, H), BG)
draw = ImageDraw.Draw(img)


def font(path_candidates, size):
    for p in path_candidates:
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


label_font = font(["C:/Windows/Fonts/segoeuib.ttf", "C:/Windows/Fonts/arialbd.ttf"], 24)
sub_font = font(["C:/Windows/Fonts/segoeui.ttf", "C:/Windows/Fonts/arial.ttf"], 17)

mark_size = 170
m1 = mark1.resize((mark_size, mark_size))
m2 = mark2.resize((mark_size, mark_size))

img.paste(m1, (160, 70), m1)
img.paste(m2, (570, 70), m2)

draw.text((245, 270), "Option A — Crest", font=label_font, fill=NAVY, anchor="mm")
draw.text((245, 300), "Academic, heritage feel", font=sub_font, fill=INK2, anchor="mm")

draw.text((655, 270), "Option B — Monogram", font=label_font, fill=NAVY, anchor="mm")
draw.text((655, 300), "Modern, geometric feel", font=sub_font, fill=INK2, anchor="mm")

draw.line([(450, 60), (450, 340)], fill=(225, 218, 206), width=2)

out = os.path.join(out_dir, "logo-comparison.png")
img.save(out, "PNG")
print("Saved", out)
