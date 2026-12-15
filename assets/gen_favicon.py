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


def shield_points(size, top, bottom_rect, point_y, inset=0):
    half_w = size * 0.40 - inset
    cx = size / 2
    return half_w, cx


def draw_shield(draw, size, border, fill_color, border_color=None):
    """Rounded-top shield with a point at the bottom, built from a rounded
    rect (top) fused with a triangle (bottom point)."""
    cx = size / 2
    half_w = size * 0.40 - border
    top_y = size * 0.06 + border
    rect_bottom_y = size * 0.50
    point_y = size * 0.94 - border * 0.6

    radius = size * 0.08
    # Rounded rect for the shield's top half.
    draw.rounded_rectangle(
        [cx - half_w, top_y, cx + half_w, rect_bottom_y + radius],
        radius=radius,
        fill=fill_color,
    )
    # Triangle point for the bottom half, slightly overlapping the rect.
    draw.polygon(
        [(cx - half_w, rect_bottom_y - 2), (cx, point_y), (cx + half_w, rect_bottom_y - 2)],
        fill=fill_color,
    )


def make(size, path, with_border=True):
    img = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    border = max(1, round(size * 0.035))
    if with_border:
        draw_shield(draw, size, 0, GOLD)
    draw_shield(draw, size, border, NAVY)

    ts_font = font(["C:/Windows/Fonts/georgiab.ttf", "C:/Windows/Fonts/timesbd.ttf"], int(size * 0.34))
    bbox = draw.textbbox((0, 0), "TS", font=ts_font)
    tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
    text_y = size * 0.36
    draw.text((size / 2 - tw / 2 - bbox[0], text_y - th / 2 - bbox[1]), "TS", font=ts_font, fill=CREAM)

    # Decorative rule + diamond beneath the monogram.
    rule_y = size * 0.58
    draw.line([(size * 0.32, rule_y), (size * 0.68, rule_y)], fill=GOLD, width=max(1, round(size * 0.012)))
    d = size * 0.035
    cx = size / 2
    draw.polygon(
        [(cx, rule_y - d), (cx + d, rule_y), (cx, rule_y + d), (cx - d, rule_y)],
        fill=GOLD,
    )

    img.save(path, "PNG")
    print("Saved", path)


out_dir = os.path.dirname(__file__)
make(512, os.path.join(out_dir, "favicon-512.png"))
make(192, os.path.join(out_dir, "favicon-192.png"))
make(32, os.path.join(out_dir, "favicon-32.png"), with_border=False)
make(180, os.path.join(out_dir, "apple-touch-icon.png"))
make(512, os.path.join(out_dir, "logo-mark.png"))
