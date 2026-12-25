"""Make one cover (1280x720, YouTube thumbnail size) per lesson, plus the playlist cover.

Run from the repo root:  python tools/make_covers.py        (all)
                         python tools/make_covers.py 1      (only lesson 1)
Needs: pip install pillow   (Hindi text also needs Pillow built with raqm, as in the standard wheels)
"""
import math
import random
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
FONTS = ROOT / "tools" / "fonts"
OUT = ROOT / "covers"
W, H = 1280, 720
CHANNEL = "Akhilesh Kumar"

# part label, background top, background bottom, accent
PARTS = {
    "basics": ("ML BASICS", (16, 42, 67), (8, 20, 36), (255, 196, 61)),
    "ml": ("MACHINE LEARNING", (14, 58, 52), (6, 26, 26), (72, 219, 166)),
    "dl": ("DEEP LEARNING", (52, 22, 74), (20, 8, 34), (255, 107, 157)),
}

# number, part, cover title (English, short), Hindi line (same as the README playlist)
LESSONS = [
    (1, "basics", "Intro to ML", "Machine Learning क्या है?"),
    (2, "basics", "Python, NumPy & Pandas", "ज़रूरी बातें"),
    (3, "basics", "Understanding Data", "mean, median, graphs"),
    (4, "ml", "Linear Regression", "सीधी रेखा से अंदाज़ा"),
    (5, "ml", "Train vs Test Data", "model की परीक्षा"),
    (6, "ml", "Logistic Regression", "हाँ या ना वाले सवाल"),
    (7, "ml", "Decision Tree", "सवाल पूछकर फ़ैसला"),
    (8, "ml", "Random Forest", "कई पेड़ों की राय"),
    (9, "ml", "KNN", "पड़ोसी जैसा होगा"),
    (10, "ml", "K-Means", "अपने आप groups बनाना"),
    (11, "ml", "Overfitting", "रट्टा मारने वाला model"),
    (12, "ml", "Accuracy, Precision, Recall", "model को नंबर देना"),
    (13, "dl", "Neural Networks", "Neural Network क्या है?"),
    (14, "dl", "Gradient Descent", "पहाड़ से नीचे उतरना"),
    (15, "dl", "First Neural Net in PyTorch", "पहला neural network"),
    (16, "dl", "CNN", "तस्वीरें पहचानना"),
    (17, "dl", "RNN & LSTM", "क्रम वाला data"),
    (18, "dl", "Transformers & Attention", "आज के AI chatbots की नींव"),
    (19, "dl", "How LLMs Work", "chatbots कैसे काम करते हैं"),
]


def font(name, size):
    return ImageFont.truetype(str(FONTS / name), size)


def bold(size):
    return font("Poppins-Bold.ttf", size)


def hindi(size):
    return ImageFont.truetype(str(FONTS / "NotoSansDevanagari.ttf"), size, layout_engine=ImageFont.Layout.RAQM)


def background(top, bottom):
    img = Image.new("RGB", (W, H))
    d = ImageDraw.Draw(img)
    for y in range(H):
        t = y / (H - 1)
        d.line([(0, y), (W, y)], fill=tuple(int(a + (b - a) * t) for a, b in zip(top, bottom)))
    return img


def network(d, accent, seed):
    """A small neural-network drawing on the right side."""
    rnd = random.Random(seed)
    layers = [3, 5, 5, 2]
    x0, x1, yc = 860, 1200, 330
    pts = []
    for i, n in enumerate(layers):
        x = x0 + (x1 - x0) * i / (len(layers) - 1)
        pts.append([(x, yc + (j - (n - 1) / 2) * 62) for j in range(n)])
    soft = tuple(int(c * 0.45) for c in accent)
    for a, b in zip(pts, pts[1:]):
        for p in a:
            for q in b:
                if rnd.random() < 0.8:
                    d.line([p, q], fill=soft, width=2)
    for layer in pts:
        for x, y in layer:
            d.ellipse([x - 15, y - 15, x + 15, y + 15], fill=accent)
            d.ellipse([x - 7, y - 7, x + 7, y + 7], fill=(255, 255, 255))


def fit(d, text, maker, start, max_w):
    size = start
    while size > 30:
        f = maker(size)
        if d.textlength(text, font=f) <= max_w:
            return f
        size -= 4
    return maker(size)


def wrap_title(d, text, start, max_w):
    """One line if it fits at a big size, else two lines."""
    f = bold(start)
    if d.textlength(text, font=f) <= max_w:
        return [text], f
    words = text.split()
    best = None
    for i in range(1, len(words)):
        a, b = " ".join(words[:i]), " ".join(words[i:])
        w = max(d.textlength(a, font=f), d.textlength(b, font=f))
        if best is None or w < best[0]:
            best = (w, [a, b])
    lines = best[1]
    size = min(start, 84)
    while size > 40 and max(d.textlength(x, font=bold(size)) for x in lines) > max_w:
        size -= 4
    return lines, bold(size)


def pill(d, x, y, text, f, fg, bg, pad=(22, 10)):
    w = d.textlength(text, font=f)
    box = d.textbbox((0, 0), text, font=f)
    h = box[3] - box[1]
    d.rounded_rectangle([x, y, x + w + 2 * pad[0], y + h + 2 * pad[1] + 6], radius=(h + 2 * pad[1]) // 2, fill=bg)
    d.text((x + pad[0], y + pad[1] - box[1] + 3), text, font=f, fill=fg)
    return x + w + 2 * pad[0]


def cover(num, part, title, line, path):
    label, top, bottom, accent = PARTS[part]
    img = background(top, bottom)
    d = ImageDraw.Draw(img)
    network(d, accent, num)
    d.rectangle([0, 0, 18, H], fill=accent)

    pill(d, 70, 60, label, bold(30), bottom, accent)
    d.text((70, 130), f"{num:02d}", font=bold(150), fill=accent)

    lines, f = wrap_title(d, title, 104, 760)
    y = 330 if len(lines) == 1 else 300
    for ln in lines:
        d.text((70, y), ln, font=f, fill=(255, 255, 255))
        y += int(f.size * 1.15)
    d.text((72, y + (10 if len(lines) == 1 else 24)), line, font=fit(d, line, hindi, 46, 760), fill=(225, 232, 240))

    x = pill(d, 70, 610, "हिंदी में", hindi(34), (255, 255, 255), (220, 38, 38), pad=(24, 6))
    d.text((x + 24, 622), CHANNEL, font=font("Poppins-SemiBold.ttf", 32), fill=(200, 210, 222))
    img.save(path, optimize=True)


def playlist_cover(path):
    img = background((24, 30, 60), (8, 10, 24))
    d = ImageDraw.Draw(img)
    network(d, (255, 196, 61), 0)
    d.rectangle([0, 0, 18, H], fill=(255, 196, 61))
    pill(d, 70, 70, "FREE COURSE  •  19 LESSONS", bold(30), (8, 10, 24), (255, 196, 61))
    f = fit(d, "Machine Learning", bold, 96, 760)
    d.text((70, 170), "Machine Learning", font=f, fill=(255, 255, 255))
    d.text((70, 170 + int(f.size * 1.2)), "& Deep Learning", font=f, fill=(255, 255, 255))
    d.text((74, 430), "Zero से LLM तक, आसान हिंदी में", font=hindi(52), fill=(225, 232, 240))
    x = pill(d, 70, 610, "हिंदी में", hindi(34), (255, 255, 255), (220, 38, 38), pad=(24, 6))
    d.text((x + 24, 622), CHANNEL, font=font("Poppins-SemiBold.ttf", 32), fill=(200, 210, 222))
    img.save(path, optimize=True)


def main():
    OUT.mkdir(exist_ok=True)
    only = {int(a) for a in sys.argv[1:]}
    if not only:
        playlist_cover(OUT / "00_playlist.png")
    for num, part, title, line in LESSONS:
        if only and num not in only:
            continue
        slug = title.lower().replace("&", "and").replace(",", "")
        slug = "-".join(slug.split())
        cover(num, part, title, line, OUT / f"{num:02d}_{slug}.png")
    print("covers in", OUT)


if __name__ == "__main__":
    main()
