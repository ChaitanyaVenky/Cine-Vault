"""Generate CineVault icon assets for Windows, Web, and Android/PWA.

Outputs:
  - packaging/cinevault.ico      (16..256 multi-size Windows icon)
  - packaging/icon-preview.png   (512x512 preview)
  - web/favicon.ico              (16..256 browser/window icon)
  - web/icon.svg                 (crisp scalable vector icon)
  - web/icon-192.png             (Android/PWA icon)
  - web/icon-512.png             (Android/PWA splash icon)
  - web/apple-touch-icon.png     (iOS/mobile home-screen icon)

Design: Vibrant coral-to-ember squircle with a dark obsidian cinema vault dial
(4 chunky locking notches) and a luminous cream rounded play triangle.
Legible from 16x16 taskbar/favicon up to 1024x1024 store artwork.
"""
import math
from pathlib import Path
from PIL import Image, ImageDraw

HERE = Path(__file__).parent
WEB_DIR = HERE.parent / "web"

CORAL_TOP = (255, 114, 76, 255)   # #FF724C
CORAL_BOT = (232, 62, 32, 255)    # #E83E20
INK = (16, 17, 24, 255)           # #101118
RING = (28, 29, 40, 255)          # #1C1D28
CREAM = (247, 245, 240, 255)      # #F7F5F0

S = 1024
RADIUS = 224  # smooth iOS/Windows 11 squircle ratio


def _vertical_gradient(w: int, top: tuple, bot: tuple) -> Image.Image:
    grad = Image.new("RGBA", (w, w))
    px = grad.load()
    for y in range(w):
        t = y / max(w - 1, 1)
        r = int(top[0] + (bot[0] - top[0]) * t)
        g = int(top[1] + (bot[1] - top[1]) * t)
        b = int(top[2] + (bot[2] - top[2]) * t)
        for x in range(w):
            px[x, y] = (r, g, b, 255)
    return grad


def _draw_rounded_triangle(draw: ImageDraw.ImageDraw, pts: list[tuple[float, float]], radius: float, fill: tuple) -> None:
    """Draw a triangle with softly rounded corners using polygon + corner circles + edge quads."""
    draw.polygon(pts, fill=fill)
    # Inset vertices along angle bisectors and stamp circles for smooth corners
    cx = sum(p[0] for p in pts) / 3.0
    cy = sum(p[1] for p in pts) / 3.0
    inner = []
    for i in range(3):
        x0, y0 = pts[i]
        dx, dy = cx - x0, cy - y0
        d = math.hypot(dx, dy)
        inner.append((x0 + dx / d * radius * 1.15, y0 + dy / d * radius * 1.15))
    # Clear sharp tips with a clean redraw using inner polygon + wide strokes
    return inner


def render(size: int = S) -> Image.Image:
    ss = 2
    W = size * ss
    c = W / 2.0

    # 1. Rounded squircle mask + coral gradient background
    mask = Image.new("L", (W, W), 0)
    md = ImageDraw.Draw(mask)
    r_bg = int(RADIUS * (W / S))
    md.rounded_rectangle((0, 0, W - 1, W - 1), radius=r_bg, fill=255)

    bg = _vertical_gradient(W, CORAL_TOP, CORAL_BOT)
    img = Image.new("RGBA", (W, W), (0, 0, 0, 0))
    img.paste(bg, (0, 0), mask)

    d = ImageDraw.Draw(img)

    # 2. Subtle top-edge sheen inside squircle for depth
    sheen = Image.new("RGBA", (W, W), (0, 0, 0, 0))
    sd = ImageDraw.Draw(sheen)
    sd.ellipse((W * -0.1, W * -0.45, W * 1.1, W * 0.42), fill=(255, 255, 255, 36))
    img = Image.alpha_composite(img, Image.composite(sheen, Image.new("RGBA", (W, W), (0, 0, 0, 0)), mask))
    d = ImageDraw.Draw(img)

    # 3. Outer dark vault dial body with seamless cut-out locking notches
    dial_layer = Image.new("RGBA", (W, W), (0, 0, 0, 0))
    dd = ImageDraw.Draw(dial_layer)
    dial_r = W * 0.355
    dd.ellipse((c - dial_r, c - dial_r, c + dial_r, c + dial_r), fill=INK)

    # Punch 4 chunky vault locking notches out of the dial so the coral gradient flows seamlessly through
    notch_w = W * 0.068
    notch_len = W * 0.115
    for angle_deg in (0, 90, 180, 270):
        rad = math.radians(angle_deg)
        nx = c + math.cos(rad) * (dial_r - notch_len * 0.08)
        ny = c + math.sin(rad) * (dial_r - notch_len * 0.08)
        if angle_deg in (0, 180):
            x0, x1 = nx - notch_len / 2, nx + notch_len / 2
            y0, y1 = ny - notch_w / 2, ny + notch_w / 2
        else:
            x0, x1 = nx - notch_w / 2, nx + notch_w / 2
            y0, y1 = ny - notch_len / 2, ny + notch_len / 2
        dd.rounded_rectangle((x0, y0, x1, y1), radius=notch_w * 0.45, fill=(0, 0, 0, 0))

    # 4. Subtle translucent inner aperture ring (properly alpha-composited)
    ring_layer = Image.new("RGBA", (W, W), (0, 0, 0, 0))
    rd = ImageDraw.Draw(ring_layer)
    ring_r = W * 0.270
    ring_w = max(2, int(W * 0.016))
    rd.ellipse((c - ring_r, c - ring_r, c + ring_r, c + ring_r), outline=(255, 255, 255, 42), width=ring_w)

    img = Image.alpha_composite(img, dial_layer)
    img = Image.alpha_composite(img, ring_layer)
    d = ImageDraw.Draw(img)

    # 5. Bold warm-cream play triangle (optically shifted right)
    tri_h = W * 0.272
    tri_w = tri_h * 0.88
    ox = c + W * 0.028  # optical centering
    p1 = (ox - tri_w * 0.50, c - tri_h * 0.52)
    p2 = (ox - tri_w * 0.50, c + tri_h * 0.52)
    p3 = (ox + tri_w * 0.58, c)
    # Soft rounded play triangle using polygon + rounded edge stroke
    d.polygon([p1, p2, p3], fill=CREAM)
    corner_r = W * 0.026
    d.line([p1, p2, p3, p1], fill=CREAM, width=int(corner_r * 1.9), joint="curve")
    for px, py in (p1, p2, p3):
        d.ellipse((px - corner_r, py - corner_r, px + corner_r, py + corner_r), fill=CREAM)

    return img.resize((size, size), Image.LANCZOS)


def write_svg() -> None:
    svg = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" role="img" aria-label="CineVault">
  <defs>
    <linearGradient id="cv-bg" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#FF724C"/>
      <stop offset="100%" stop-color="#E83E20"/>
    </linearGradient>
    <clipPath id="cv-clip">
      <rect width="100" height="100" rx="22"/>
    </clipPath>
    <mask id="cv-dial">
      <rect width="100" height="100" fill="#fff"/>
      <rect x="46.6" y="10" width="6.8" height="11.5" rx="3" fill="#000"/>
      <rect x="46.6" y="78.5" width="6.8" height="11.5" rx="3" fill="#000"/>
      <rect x="10" y="46.6" width="11.5" height="6.8" rx="3" fill="#000"/>
      <rect x="78.5" y="46.6" width="11.5" height="6.8" rx="3" fill="#000"/>
    </mask>
  </defs>
  <g clip-path="url(#cv-clip)">
    <rect width="100" height="100" fill="url(#cv-bg)"/>
    <ellipse cx="50" cy="-2" rx="60" ry="44" fill="#ffffff" opacity="0.14"/>
    <circle cx="50" cy="50" r="35.5" fill="#101118" mask="url(#cv-dial)"/>
    <circle cx="50" cy="50" r="27" fill="none" stroke="#ffffff" stroke-opacity="0.16" stroke-width="1.6"/>
    <path d="M41.5 36.4 L65.2 50 L41.5 63.6 Z" fill="#F7F5F0" stroke="#F7F5F0" stroke-width="4.6" stroke-linejoin="round"/>
  </g>
</svg>
"""
    (WEB_DIR / "icon.svg").write_text(svg, encoding="utf-8")


def main() -> None:
    WEB_DIR.mkdir(parents=True, exist_ok=True)
    icon = render(S)
    ico_sizes = [(16, 16), (24, 24), (32, 32), (48, 48), (64, 64), (128, 128), (256, 256)]
    icon.save(HERE / "cinevault.ico", format="ICO", sizes=ico_sizes)
    icon.save(WEB_DIR / "favicon.ico", format="ICO", sizes=ico_sizes)
    icon.resize((512, 512), Image.LANCZOS).save(HERE / "icon-preview.png", optimize=True)
    icon.resize((512, 512), Image.LANCZOS).save(WEB_DIR / "icon-512.png", optimize=True)
    icon.resize((192, 192), Image.LANCZOS).save(WEB_DIR / "icon-192.png", optimize=True)
    icon.resize((180, 180), Image.LANCZOS).save(WEB_DIR / "apple-touch-icon.png", optimize=True)
    write_svg()
    print("Generated CineVault vault-play icon assets (ICO, SVG, PNG 180/192/512)")


if __name__ == "__main__":
    main()
