"""Render the placeholder images shown while the camera is off or starting.

    python3 tools/render_placeholders.py   (needs Pillow; macOS fonts)
"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

OUT = Path(__file__).resolve().parent.parent / "custom_components" / "dreame_live_camera"
W, H, S = 640, 360, 3          # final size, supersampling factor
BG = (28, 28, 30)
FONT = "/System/Library/Fonts/HelveticaNeue.ttc"


def vacuum(d, cx, cy, r, color, width):
    """Robot vacuum from above: body, bumper and lidar turret."""
    d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=color, width=width)
    d.arc((cx - r * 0.78, cy - r * 0.78, cx + r * 0.78, cy + r * 0.78), 200, 340, fill=color, width=width)
    t = r * 0.22
    d.ellipse((cx - t, cy - r * 0.28 - t, cx + t, cy - r * 0.28 + t), fill=color)
    d.ellipse((cx - t * 0.45, cy + r * 0.38 - t * 0.45, cx + t * 0.45, cy + r * 0.38 + t * 0.45), fill=color)


def render(name, title, subtitle, icon_color, ring):
    img = Image.new("RGB", (W * S, H * S), BG)
    d = ImageDraw.Draw(img)
    cx, cy, r = W * S // 2, int(H * S * 0.38), 46 * S
    vacuum(d, cx, cy, r, icon_color, 5 * S)
    if ring == "wait":    # open ring = in progress
        R = r + 16 * S
        d.arc((cx - R, cy - R, cx + R, cy + R), -90, 200, fill=(10, 132, 255), width=6 * S)
    elif ring == "off":   # slash = camera off
        o = int(r * 0.95)
        d.line((cx - o, cy - o, cx + o, cy + o), fill=BG, width=14 * S)
        d.line((cx - o, cy - o, cx + o, cy + o), fill=icon_color, width=5 * S)
    big = ImageFont.truetype(FONT, 30 * S, index=1)
    small = ImageFont.truetype(FONT, 18 * S)
    d.text((cx, int(H * S * 0.72)), title, font=big, fill=(242, 242, 247), anchor="mm")
    d.text((cx, int(H * S * 0.84)), subtitle, font=small, fill=(142, 142, 147), anchor="mm")
    img.resize((W, H), Image.LANCZOS).save(OUT / name, "JPEG", quality=85, optimize=True)


render("placeholder_off.jpg", "Kamera aus", "Live-Bild öffnen startet die Kamera", (142, 142, 147), "off")
render("placeholder_starting.jpg", "Kamera startet …", "Das Bild kommt in bis zu 20 Sekunden", (242, 242, 247), "wait")
