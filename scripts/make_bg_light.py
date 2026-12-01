"""Ve 3 nen SANG (xam trang) cho trang link bio, theo phong cach anh tham khao nguoi dung gui 01/12/2026.
Tu ve bang SVG (khong dung anh co ban quyen). Chi la trang tri, khong the hien so lieu that.
  light-lines.svg   : duong gia co cham tron + cot mo phia duoi, mo dan xuong duoi (dat o dau trang)
  light-candles.svg : 2 dai nen + duong cham o tren va duoi, giua de trong cho noi dung (phu ca trang)
  light-towers.svg  : cac cot 3D xam bac nhu thanh pho du lieu, mo dan (dat o dau trang)
Chay: python scripts/make_bg_light.py"""
import random, os

OUT = os.path.join(os.path.dirname(__file__), "..", "assets", "bg")


def walk(n, y0, lo, hi, step, rnd):
    ys, y = [], y0
    for _ in range(n):
        y = max(lo, min(hi, y + rnd.uniform(-step, step)))
        ys.append(y)
    return ys


LIGHT = dict(bar="#7d8594", barop=.22, faint="#a7adb8", fop=.35, l1="#8c939f", l1op=.75, l2="#a4aab4", l2op=.6, dot="#f6f7f9")
# ban net sang cho nen toi gradient (khong co mau nen, trong suot)
DARK = dict(bar="#c9d3e6", barop=.10, faint="#c9d3e6", fop=.14, l1="#d6deee", l1op=.42, l2="#f7b500", l2op=.45, dot="#0d1730")


def lines(c=LIGHT):
    W, H = 1200, 520
    r = random.Random(11)
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" preserveAspectRatio="xMidYMin slice">',
         f'<defs><linearGradient id="b" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c["bar"]}" stop-opacity="{c["barop"]}"/>'
         f'<stop offset="1" stop-color="{c["bar"]}" stop-opacity="0"/></linearGradient>'
         '<linearGradient id="f" x1="0" y1="0" x2="0" y2="1"><stop offset=".55" stop-color="#fff"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>'
         '<mask id="m"><rect width="100%" height="100%" fill="url(#f)"/></mask></defs><g mask="url(#m)">']
    # cot mo
    for i in range(0, W, 22):
        h = r.uniform(40, 200) if r.random() > .25 else r.uniform(10, 60)
        o.append(f'<rect x="{i}" y="{H-60-h:.0f}" width="12" height="{h+60:.0f}" fill="url(#b)"/>')
    # duong nen mo (khong cham)
    ys = walk(40, 220, 80, 330, 60, r)
    o.append(f'<polyline fill="none" stroke="{c["faint"]}" stroke-opacity="{c["fop"]}" stroke-width="1.2" points="' +
             " ".join(f"{i*W/39:.0f},{y:.0f}" for i, y in enumerate(ys)) + '"/>')
    # 2 duong chinh co cham tron
    for seed, col, op in ((3, c["l1"], c["l1op"]), (9, c["l2"], c["l2op"])):
        rr = random.Random(seed)
        ys = walk(19, 260, 120, 360, 70, rr)
        pts = [(i * W / 18, y) for i, y in enumerate(ys)]
        o.append(f'<polyline fill="none" stroke="{col}" stroke-opacity="{op}" stroke-width="1.6" points="' +
                 " ".join(f"{x:.0f},{y:.0f}" for x, y in pts) + '"/>')
        for x, y in pts:
            o.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="5" fill="{c["dot"]}" stroke="{col}" stroke-opacity="{op}" stroke-width="1.4"/>')
    o.append("</g></svg>")
    return "\n".join(o)


def candles_band(o, r, y0, y1, W):
    x, p = 6, (y0 + y1) / 2
    while x < W:
        op = p
        p = max(y0 + 30, min(y1 - 30, p + r.uniform(-26, 26)))
        top, bh = min(op, p), max(4, abs(p - op))
        hi, lo = top - r.uniform(6, 30), top + bh + r.uniform(6, 30)
        filled = p < op
        o.append(f'<line x1="{x+6}" x2="{x+6}" y1="{hi:.0f}" y2="{lo:.0f}" stroke="#b9bec7" stroke-width="1.2"/>')
        o.append(f'<rect x="{x}" y="{top:.0f}" width="12" height="{bh:.0f}" '
                 + ('fill="#c9cdd4"' if filled else 'fill="#f3f4f6" stroke="#c3c8cf" stroke-width="1.2"') + '/>')
        x += r.choice((22, 26, 30))


def dots_line(o, r, y0, y1, W, col, filled):
    n = 14
    ys = walk(n, (y0 + y1) / 2, y0, y1, 90, r)
    pts = [(i * W / (n - 1) + r.uniform(-20, 20), y) for i, y in enumerate(ys)]
    o.append(f'<polyline fill="none" stroke="{col}" stroke-width="1.5" points="' +
             " ".join(f"{x:.0f},{y:.0f}" for x, y in pts) + '"/>')
    for x, y in pts:
        rad = r.choice((5, 6, 8))
        o.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{rad}" ' +
                 (f'fill="{col}"' if filled else f'fill="#f3f4f6" stroke="{col}" stroke-width="1.4"') + '/>')


def candles():
    W, H = 1050, 1400
    r = random.Random(21)
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" preserveAspectRatio="xMidYMid slice">',
         f'<rect width="{W}" height="{H}" fill="#f3f4f6"/>']
    # nui mo
    for pts in ("0,420 70,40 260,330 420,120 600,380 0,420", "560,1400 650,980 800,1010 940,760 1050,960 1050,1400",
                "0,1400 120,1080 300,1250 0,1400"):
        o.append(f'<polygon points="{pts}" fill="#e9ebee"/>')
    candles_band(o, r, 0, 380, W)
    candles_band(o, r, 1000, 1400, W)
    dots_line(o, random.Random(5), 30, 300, W, "#b4b9c2", True)
    dots_line(o, random.Random(8), 40, 280, W, "#c2c6cd", False)
    dots_line(o, random.Random(13), 1080, 1380, W, "#b4b9c2", True)
    dots_line(o, random.Random(17), 1060, 1360, W, "#c2c6cd", False)
    o.append("</svg>")
    return "\n".join(o)


def towers():
    W, H = 1200, 560
    r = random.Random(4)
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" preserveAspectRatio="xMidYMin slice">',
         '<defs>'
         '<linearGradient id="t" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#bfc4cc"/><stop offset=".35" stop-color="#fbfcfd"/>'
         '<stop offset=".62" stop-color="#a9afb9"/><stop offset="1" stop-color="#d2d6dc"/></linearGradient>'
         '<linearGradient id="f" x1="0" y1="0" x2="0" y2="1"><stop offset=".5" stop-color="#fff"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>'
         '<mask id="m"><rect width="100%" height="100%" fill="url(#f)"/></mask>'
         '<filter id="b1"><feGaussianBlur stdDeviation="5"/></filter><filter id="b2"><feGaussianBlur stdDeviation="1.4"/></filter>'
         '</defs><g mask="url(#m)">']
    base = 470
    # lop xa (mo, nho) -> lop gan (ro, to)
    for layer, (n, wmin, wmax, hmax, blur, op) in enumerate(((60, 10, 22, 260, "b1", .55), (34, 18, 40, 400, "b2", .9))):
        o.append(f'<g filter="url(#{blur})" opacity="{op}">')
        for _ in range(n):
            w = r.uniform(wmin, wmax)
            x = r.uniform(-20, W)
            # cao hon o hai ben, thap o giua (de trong cho chu)
            edge = abs(x - W / 2) / (W / 2)
            h = r.uniform(.3, 1) * hmax * (.75 + .25 * edge)
            y = base - h + layer * 30
            o.append(f'<rect x="{x:.0f}" y="{y:.0f}" width="{w:.0f}" height="{h:.0f}" fill="url(#t)"/>')
            o.append(f'<ellipse cx="{x+w/2:.0f}" cy="{y:.0f}" rx="{w/2:.0f}" ry="{w/7:.1f}" fill="#f4f5f7"/>')
        o.append("</g>")
    # cac duong luoi chay xa
    for i in range(14):
        y = base + 20 + i * 6
        o.append(f'<line x1="0" x2="{W}" y1="{y}" y2="{y + 4}" stroke="#c9ccd2" stroke-opacity="{.5 - i*.03:.2f}"/>')
    o.append("</g></svg>")
    return "\n".join(o)


# Dang dung: light-lines (giao dien sang) + dark-lines (giao dien toi). candles()/towers() la mau thu, chua dung.
for name, fn in (("light-lines.svg", lines), ("dark-lines.svg", lambda: lines(DARK))):
    with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
        f.write(fn())
    print("da ve", name)
