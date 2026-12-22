#!/usr/bin/env python3
"""Tweet-style quote cards for LinkedIn (raster PNG, 1080x1350 = 4:5 portrait).

Examples
  python3 tools/tweet_card.py "Most cavities don't hurt until they're deep." -o out/card.png
  python3 tools/tweet_card.py --file cards.txt --outdir out/          # one card per block, blank-line-separated blocks split by '---'
  python3 tools/tweet_card.py "..." --dark --square                   # dark theme, 1080x1080
  python3 tools/tweet_card.py "..." --black                          # true black theme, 1080x1350

Text tips: a short punchy first line, a blank line, then 1-3 short sentences.
Use "\\n" inside a quoted argument for line breaks.
"""
import argparse, os, sys, urllib.request, zipfile, io
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONT_DIR = os.path.join(ROOT, ".fonts")
INTER_URL = "https://github.com/rsms/inter/releases/download/v4.0/Inter-4.0.zip"

DEFAULTS = dict(
    name="Dr. Swapnil Agrawal",
    subtitle="Dentist (BDS) \u00b7 AI builder",
    avatar=os.path.join(ROOT, "assets", "avatar.jpg"),
)

THEMES = {
    "light": dict(bg=(255, 255, 255), fg=(15, 20, 25), sub=(83, 100, 113)),
    "dark": dict(bg=(21, 32, 43), fg=(231, 233, 234), sub=(139, 152, 165)),
    # True black: when she says "dark mode", she means pure black #000000,
    # not the dark-navy above. Use --black for that.
    "black": dict(bg=(0, 0, 0), fg=(231, 233, 234), sub=(139, 152, 165)),
}


def font_path(weight):
    """Inter (OFL) if available, downloaded once into .fonts/; DejaVu as fallback."""
    p = os.path.join(FONT_DIR, f"Inter-{weight}.otf")
    if not os.path.exists(p):
        try:
            os.makedirs(FONT_DIR, exist_ok=True)
            data = urllib.request.urlopen(INTER_URL, timeout=60).read()
            with zipfile.ZipFile(io.BytesIO(data)) as z:
                for w in ("Regular", "SemiBold", "Bold"):
                    src = f"extras/otf/Inter-{w}.otf"
                    with open(os.path.join(FONT_DIR, f"Inter-{w}.otf"), "wb") as f:
                        f.write(z.read(src))
        except Exception:
            fb = "DejaVuSans-Bold.ttf" if weight == "Bold" else "DejaVuSans.ttf"
            return os.path.join("/usr/share/fonts/truetype/dejavu", fb)
    return p


def round_avatar(path, size):
    im = Image.open(path).convert("RGB")
    s = min(im.size)
    im = im.crop(((im.width - s) // 2, (im.height - s) // 2, (im.width + s) // 2, (im.height + s) // 2))
    im = im.resize((size, size), Image.LANCZOS)
    mask = Image.new("L", (size * 4, size * 4), 0)
    ImageDraw.Draw(mask).ellipse((0, 0, size * 4, size * 4), fill=255)
    im.putalpha(mask.resize((size, size), Image.LANCZOS))
    return im


def wrap(draw, text, font, maxw):
    lines = []
    for para in text.split("\n"):
        cur = ""
        for w in para.split():
            t = (cur + " " + w).strip()
            if draw.textlength(t, font=font) <= maxw:
                cur = t
            else:
                lines.append(cur)
                cur = w
        lines.append(cur)
    return lines


def make_card(text, out, name, subtitle, avatar, theme="light", square=False):
    W, H = (1080, 1080) if square else (1080, 1350)
    M = 90
    c = THEMES[theme]
    img = Image.new("RGB", (W, H), c["bg"])
    d = ImageDraw.Draw(img)
    bold = ImageFont.truetype(font_path("Bold"), 40)
    small = ImageFont.truetype(font_path("Regular"), 32)
    for size in range(56, 28, -2):
        body = ImageFont.truetype(font_path("Regular"), size)
        lines = wrap(d, text, body, W - 2 * M)
        lh = int(size * 1.38)
        if len(lines) * lh <= H - 480:
            break
    else:
        print(f"warning: text is long for one card: {text[:40]}...", file=sys.stderr)
    y = (H - (170 + len(lines) * lh)) // 2
    if avatar and os.path.exists(avatar):
        av = round_avatar(avatar, 120)
        img.paste(av, (M, y), av)
        tx = M + 145
    else:
        tx = M
    d.text((tx, y + 18), name, font=bold, fill=c["fg"])
    d.text((tx, y + 70), subtitle, font=small, fill=c["sub"])
    y += 170
    for ln in lines:
        d.text((M, y), ln, font=body, fill=c["fg"])
        y += lh
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    img.save(out)
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("text", nargs="?", help="card text (use \\n for line breaks)")
    ap.add_argument("--file", help="text file; cards separated by a line containing only ---")
    ap.add_argument("-o", "--out", default="out/tweet_card.png")
    ap.add_argument("--outdir", default="out")
    ap.add_argument("--name", default=DEFAULTS["name"])
    ap.add_argument("--subtitle", default=DEFAULTS["subtitle"])
    ap.add_argument("--avatar", default=DEFAULTS["avatar"])
    ap.add_argument("--dark", action="store_true")
    ap.add_argument("--black", action="store_true", help="true black theme (#000000), not dark navy")
    ap.add_argument("--square", action="store_true", help="1080x1080 instead of 1080x1350")
    a = ap.parse_args()
    theme = "black" if a.black else ("dark" if a.dark else "light")
    kw = dict(name=a.name, subtitle=a.subtitle, avatar=a.avatar, theme=theme, square=a.square)
    if a.file:
        blocks = [b.strip() for b in open(a.file, encoding="utf-8").read().split("\n---\n") if b.strip()]
        for i, b in enumerate(blocks, 1):
            print(make_card(b, os.path.join(a.outdir, f"tweet_card_{i:02d}.png"), **kw))
    elif a.text:
        print(make_card(a.text.replace("\\n", "\n"), a.out, **kw))
    else:
        ap.error("give text or --file")


if __name__ == "__main__":
    main()
