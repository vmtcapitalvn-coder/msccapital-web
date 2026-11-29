"""Ve anh nen bieu do (SVG) kieu: duong gia co cham tron, cot volume mo, cot so nho mo.
Ba ban: sang (chart-bg.svg, nen trang), toi (chart-bg-dark.svg, nen #0a0e17) va TRONG SUOT
(chart-lines.svg: khong co mau nen, mo dan ben trai/duoi bang mask -> dat len nen gradient cua ca trang
ma khong tao duong cat). Them cac DAI chart-band-*.svg (trong suot, mo 2 dau tren/duoi, mo 1 ben trai/phai
hoac ca 2 ben) de rai doc ca trang lam nen phia duoi. Chay: python scripts/make_bg.py
Chi la trang tri, khong the hien so lieu that."""
import random, os

W, H = 1600, 640
THEMES = {
    "chart-bg.svg":      dict(bg="#ffffff", fg="#0b1f3f", grid=.045, num=.07, bar=.10, l0=.06, l1=.30, l2=.18),
    "chart-bg-dark.svg": dict(bg="#0a0e17", fg="#c9d3e6", grid=.05,  num=.09, bar=.10, l0=.08, l1=.34, l2=.20),
    "chart-lines.svg":   dict(bg="#0c1324", fg="#c9d3e6", grid=.05,  num=.09, bar=.10, l0=.08, l1=.34, l2=.20, clear=True),
    # dai nen phia duoi: mo hon, moi dai mot kieu duong, khong cham vang
    "chart-band-1.svg":  dict(bg="#0b1328", fg="#c9d3e6", grid=.04, num=.10, bar=.11, l0=.08, l1=.28, l2=.18, clear=True, seed=41, side="R", gold=False, lines=1),
    "chart-band-2.svg":  dict(bg="#0b1328", fg="#c9d3e6", grid=.04, num=.10, bar=.11, l0=.08, l1=.28, l2=.18, clear=True, seed=57, side="L", gold=False, lines=1),
    "chart-band-3.svg":  dict(bg="#0b1328", fg="#c9d3e6", grid=.04, num=.10, bar=.11, l0=.08, l1=.28, l2=.18, clear=True, seed=73, side="N", gold=True, lines=1),
}
SIDES = {  # do dam theo chieu ngang cua mask
    "L": [(.1, 0), (.64, 1)],
    "R": [(.36, 1), (.9, 0)],
    "N": [(0, 0), (.22, 1), (.78, 1), (1, 0)],
}


def build(t):
    sd = t.get("seed", 26)
    random.seed(sd)
    off = sd - 26
    bg, fg = t["bg"], t["fg"]
    out = []
    add = out.append
    add(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" preserveAspectRatio="xMidYMid slice">')
    add(f'''<defs>
  <linearGradient id="bar" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="{fg}" stop-opacity="{t['bar']}"/>
    <stop offset="1" stop-color="{fg}" stop-opacity="0"/>
  </linearGradient>
  <linearGradient id="fadeL" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="{bg}" stop-opacity="1"/>
    <stop offset=".42" stop-color="{bg}" stop-opacity=".8"/>
    <stop offset=".64" stop-color="{bg}" stop-opacity="0"/>
  </linearGradient>
  <linearGradient id="fadeB" x1="0" y1="0" x2="0" y2="1">
    <stop offset=".7" stop-color="{bg}" stop-opacity="0"/>
    <stop offset="1" stop-color="{bg}" stop-opacity="1"/>
  </linearGradient>
  <linearGradient id="aL" x1="0" y1="0" x2="1" y2="0">
    {"".join(f'<stop offset="{o}" stop-color="#fff" stop-opacity="{a}"/>' for o, a in SIDES[t.get("side", "L")])}
  </linearGradient>
  <linearGradient id="aB" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#fff" stop-opacity="0"/>
    <stop offset=".12" stop-color="#fff" stop-opacity="1"/>
    <stop offset=".62" stop-color="#fff" stop-opacity="1"/>
    <stop offset="1" stop-color="#fff" stop-opacity="0"/>
  </linearGradient>
  <mask id="mL"><rect width="{W}" height="{H}" fill="url(#aL)"/></mask>
  <mask id="mB"><rect width="{W}" height="{H}" fill="url(#aB)"/></mask>
</defs>''')
    clear = t.get("clear")
    if clear:
        add('<g mask="url(#mL)"><g mask="url(#mB)">')
    else:
        add(f'<rect width="{W}" height="{H}" fill="{bg}"/>')

    # 1. luoi ngang rat mo
    for y in range(80, H, 80):
        add(f'<line x1="0" y1="{y}" x2="{W}" y2="{y}" stroke="{fg}" stroke-opacity="{t["grid"]}" stroke-width="1"/>')

    # 2. cot so nho mo (trang tri) — tat tu 29/11 (nguoi dung: "bo cac con so %")
    if t.get("nums", False):
      add(f'<g font-family="Be Vietnam Pro, Arial, sans-serif" font-size="11" fill="{fg}" fill-opacity="{t["num"]}">')
      for cx in [210, 330, 720, 760, 1120, 1170, 1480]:
        for i in range(random.randint(10, 16)):
            add(f'<text x="{cx}" y="{30 + i * 16}">{random.uniform(0.5, 9.9):.2f}%</text>')
      add('</g>')

    # 3. cot volume mo, cao dan sang phai
    x = 0
    while x < W:
        h = random.uniform(40, 220) * (0.35 + 0.65 * x / W)
        add(f'<rect x="{x}" y="{H - h:.0f}" width="16" height="{h:.0f}" fill="url(#bar)"/>')
        x += 16 + random.choice([14, 20, 28, 36])

    # 4. duong gia
    def path(n, y0, amp, drift, seed):
        r = random.Random(seed)
        pts, y = [], y0
        for i in range(n):
            y += r.uniform(-amp, amp) - drift
            y = max(90, min(H - 150, y))
            pts.append((i * W / (n - 1), y))
        return pts

    def line(pts, op, sw, dots):
        d = " ".join(f"{x:.0f},{y:.0f}" for x, y in pts)
        add(f'<polyline points="{d}" fill="none" stroke="{fg}" stroke-opacity="{op}" stroke-width="{sw}" stroke-linejoin="round"/>')
        if dots:
            for x, y in pts[1:-1]:
                add(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="7" fill="{bg}" stroke="{fg}" stroke-opacity="{op}" stroke-width="{sw}"/>')

    n = t.get("lines", 2)
    if n >= 3:
        line(path(60, 330, 34, 1.6, 7 + off), t["l0"], 1.2, False)
    main = path(14 if off else 18, 360, 70, 4.5 if not off else 0.5, 3 + off)
    line(main, t["l1"], 2, True)
    if n >= 2:
        line(path(12, 420, 55, 3.2 if not off else 0.2, 11 + off), t["l2"], 2, True)
    # cham vang mau logo o dinh cao nhat gan cuoi duong chinh
    if t.get("gold", True):
        x, y = min(main[-6:-1], key=lambda p: p[1])
        add(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="7" fill="#f7b500" fill-opacity=".85"/>')

    # 5. lam mo ben trai (cho chu) va day
    if clear:
        add('</g></g>')
    else:
        add(f'<rect width="{W}" height="{H}" fill="url(#fadeL)"/>')
        add(f'<rect width="{W}" height="{H}" fill="url(#fadeB)"/>')
    add('</svg>')
    return "\n".join(out)


root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.makedirs(os.path.join(root, "assets", "bg"), exist_ok=True)
for name, t in THEMES.items():
    dst = os.path.join(root, "assets", "bg", name)
    open(dst, "w", encoding="utf-8").write(build(t))
    print(dst, os.path.getsize(dst), "bytes")
