"""Ve icon MSC Capital dang SVG (chep lai bieu tuong mat troi trong logo):
vanh tam giac vang/cam xen ke, dia cam o giua, vong vang mảnh, 3 ngoi sao, 4 cot.
Xuat:
  assets/msc-icon.svg   bieu tuong nen trong suot (dung moi noi)
  assets/favicon.svg    favicon (cung hinh, net day hon de ro o 16-32px)
  assets/msc-icon-app.svg  ban o vuong bo goc nen toi (icon app / anh dai dien)
Chay: python scripts/make_icon.py"""
import math, os

Y, O, O2 = "#ffd21f", "#f39220", "#f7a21b"   # vang, cam, cam dia
C = 128


def pt(r, a):
    return (C + r * math.cos(a), C + r * math.sin(a))


def shrink(tri, k):
    cx = sum(p[0] for p in tri) / 3
    cy = sum(p[1] for p in tri) / 3
    return [(cx + (x - cx) * k, cy + (y - cy) * k) for x, y in tri]


def poly(ps, fill):
    d = " ".join(f"{x:.1f},{y:.1f}" for x, y in ps)
    return f'<polygon points="{d}" fill="{fill}"/>'


def star(cx, cy, r, fill):
    ps = []
    for i in range(10):
        a = -math.pi / 2 + i * math.pi / 5
        rr = r if i % 2 == 0 else r * 0.42
        ps.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    return poly(ps, fill)


def emblem(gap=0.8, ring_w=3.5):
    out = []
    n = 12
    R1, R2 = 126, 80            # vanh ngoai / trong cua vong tam giac
    tw = math.pi / n             # lech pha tao hinh chong chong
    for i in range(n):
        a0 = 2 * math.pi * i / n - math.pi / 2
        a1 = a0 + 2 * math.pi / n
        o0, o1 = pt(R1, a0), pt(R1, a1)
        i0, i1 = pt(R2, a0 + tw), pt(R2, a1 + tw)
        out.append(poly(shrink([o0, o1, i0], gap), Y if i % 2 == 0 else O))
        out.append(poly(shrink([i0, o1, i1], gap), O if i % 2 == 0 else Y))
    # dia giua + vong vang manh
    out.append(f'<circle cx="{C}" cy="{C}" r="72" fill="url(#disk)"/>')
    out.append(f'<circle cx="{C}" cy="{C}" r="63" fill="none" stroke="{Y}" stroke-width="{ring_w}"/>')
    # 4 cot, dinh vat cheo (cao ben trai, thap dan ben phai nhu logo goc)
    base = 200
    xs = [80, 102, 124, 146]
    tops = [(102, 116), (110, 124), (118, 132), (126, 140)]  # (dinh trai, dinh phai)
    out.append('<g clip-path="url(#inner)">')
    for x, (tl, tr) in zip(xs, tops):
        w = 17
        out.append(poly([(x, tl), (x + w, tr), (x + w, base - 4), (x, base - 4)], Y))
    out.append('</g>')
    # 3 sao, sao giua cao hon
    out.append(star(106, 92, 10, Y))
    out.append(star(128, 80, 11, Y))
    out.append(star(150, 92, 10, Y))
    return "\n".join(out)


DEFS = f'''<defs>
  <radialGradient id="disk" cx=".4" cy=".35" r=".75">
    <stop offset="0" stop-color="#f7961f"/><stop offset="1" stop-color="#ea7a12"/>
  </radialGradient>
  <clipPath id="inner"><circle cx="128" cy="128" r="58"/></clipPath>
  <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="#16203a"/><stop offset="1" stop-color="#0a0e17"/>
  </linearGradient>
</defs>'''


def svg(body, vb="0 0 256 256"):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}">\n{DEFS}\n{body}\n</svg>\n'


root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
files = {
    "msc-icon.svg": svg(emblem()),
    "favicon.svg": svg(emblem(gap=0.84, ring_w=6)),
    "msc-icon-app.svg": svg(
        '<rect width="256" height="256" rx="56" fill="url(#bg)"/>\n'
        '<g transform="translate(128 128) scale(.8) translate(-128 -128)">' + emblem() + '</g>'),
}
for name, s in files.items():
    p = os.path.join(root, "assets", name)
    open(p, "w", encoding="utf-8").write(s)
    print(p, len(s), "bytes")
