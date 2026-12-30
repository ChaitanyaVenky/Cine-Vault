"""Generate all CineVault icon assets from packaging/icon-source.png.

Outputs:
  - packaging/cinevault.ico      (16..256 multi-size Windows icon)
  - packaging/icon-preview.png   (512x512 preview)
  - web/favicon.ico              (16..256 browser/window icon)
  - web/icon.svg                 (crisp rounded-squircle icon for web header & tabs)
  - web/icon-192.png             (Android/PWA icon)
  - web/icon-512.png             (Android/PWA splash icon)
  - web/apple-touch-icon.png     (iOS/mobile home-screen icon)
"""
import base64
import io
from pathlib import Path
from PIL import Image, ImageDraw

HERE = Path(__file__).parent
WEB_DIR = HERE.parent / "web"
SOURCE = HERE / "icon-source.png"

S = 1024
RADIUS = 220  # smooth Windows 11 / iOS squircle radius at 1024px
CROP_RATIO = 0.085  # trim outer empty obsidian margin so clapperboard stays bold at 16px


def build_rounded_icon(source_path: Path, size: int = S) -> Image.Image:
    src = Image.open(source_path).convert("RGBA")
    w, h = src.size
    pad_x = int(w * CROP_RATIO)
    pad_y = int(h * CROP_RATIO)
    cropped = src.crop((pad_x, pad_y, w - pad_x, h - pad_y)).resize((size, size), Image.LANCZOS)

    # Anti-aliased rounded-squircle mask (2x supersampled)
    ss = 2
    mw = size * ss
    r = int(RADIUS * (mw / S))
    mask_hi = Image.new("L", (mw, mw), 0)
    md = ImageDraw.Draw(mask_hi)
    md.rounded_rectangle((0, 0, mw - 1, mw - 1), radius=r, fill=255)
    mask = mask_hi.resize((size, size), Image.LANCZOS)

    out = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    out.paste(cropped, (0, 0), mask)

    # Subtle inner rim highlight so dark obsidian edge pops cleanly on dark Windows taskbars
    rim_hi = Image.new("RGBA", (mw, mw), (0, 0, 0, 0))
    rd = ImageDraw.Draw(rim_hi)
    rd.rounded_rectangle(
        (ss * 2, ss * 2, mw - 1 - ss * 2, mw - 1 - ss * 2),
        radius=max(0, r - ss * 2),
        outline=(255, 255, 255, 34),
        width=ss * 2,
    )
    rim = rim_hi.resize((size, size), Image.LANCZOS)
    return Image.alpha_composite(out, rim)


def write_svg(icon: Image.Image) -> None:
    small = icon.resize((256, 256), Image.LANCZOS)
    buf = io.BytesIO()
    small.save(buf, format="PNG", optimize=True)
    b64 = base64.b64encode(buf.getvalue()).decode("ascii")
    svg = (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 256 256" role="img" aria-label="CineVault">\n'
        f'  <image href="data:image/png;base64,{b64}" width="256" height="256"/>\n'
        '</svg>\n'
    )
    (WEB_DIR / "icon.svg").write_text(svg, encoding="utf-8")


def main() -> None:
    WEB_DIR.mkdir(parents=True, exist_ok=True)
    icon = build_rounded_icon(SOURCE, S)
    ico_sizes = [(16, 16), (24, 24), (32, 32), (48, 48), (64, 64), (128, 128), (256, 256)]
    icon.save(HERE / "cinevault.ico", format="ICO", sizes=ico_sizes)
    icon.save(WEB_DIR / "favicon.ico", format="ICO", sizes=ico_sizes)
    icon.resize((512, 512), Image.LANCZOS).save(HERE / "icon-preview.png", optimize=True)
    icon.resize((512, 512), Image.LANCZOS).save(WEB_DIR / "icon-512.png", optimize=True)
    icon.resize((192, 192), Image.LANCZOS).save(WEB_DIR / "icon-192.png", optimize=True)
    icon.resize((180, 180), Image.LANCZOS).save(WEB_DIR / "apple-touch-icon.png", optimize=True)
    write_svg(icon)
    print("Generated CineVault 3D clapperboard icon assets (ICO, SVG, PNG 180/192/512)")


if __name__ == "__main__":
    main()
