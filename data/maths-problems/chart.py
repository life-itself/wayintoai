"""Draw assets/maths-problems-solved-2000-2026-millennium.svg from problems.csv. One square is one problem; a thick ring marks a Millennium Prize problem. Run: python3 chart.py"""
import csv, re, pathlib
from html import escape
HERE = pathlib.Path(__file__).parent; ROOT = HERE.parent.parent
rows = list(csv.DictReader(open(HERE / 'problems.csv')))
logo = re.search(r'(<g id="wayintoai".*?</g>)', open(ROOT / 'docs/numbers-and-charts.md').read(), re.S).group(1)
W, H, L, B, STEP, S, G = 720, 560, 20, 462, 25.2, 14, 2.4
by = {y: sorted([r for r in rows if int(r['year']) == y], key=lambda r: (r['with_ai'] == 'yes', r['date'])) for y in range(2000, 2027)}
ppl = [len(by[y]) for y in range(2000, 2026)]; ai = sum(r['with_ai'] == 'yes' for r in by[2026]); n26 = len(by[2026])
mill = lambda r: '(Millennium problem)' in r['problem'] or r['problem'] == 'Poincaré conjecture'
m25 = sum(mill(r) for y in range(2000, 2026) for r in by[y]); m26 = sum(mill(r) for r in by[2026])
X = lambda y: L + (y - 2000) * STEP; Y = lambda i: B - (i + 1) * (S + G)
T = lambda x, y, s, c='ink', z=14, a='start': f'<text class="{c}" x="{x:.1f}" y="{y:.1f}" font-size="{z}" text-anchor="{a}">{escape(s)}</text>'
desc = f'One square per problem. From 2000 to 2025 people solved {sum(ppl)}, between {min(ppl)} and {max(ppl)} a year. In 2026 {n26} were solved, {ai} of them with AI, including Navier-Stokes, the Riemann hypothesis, the 4D Poincaré conjecture, abc and Birch and Swinnerton-Dyer. A thick ring marks the Millennium Prize problems: {m25} in 2000 to 2025, {m26} in 2026.'
o = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="'IBM Plex Mono', ui-monospace, SFMono-Regular, Menlo, monospace" role="img" aria-labelledby="t d">
<title id="t">Famous maths problems solved each year, 2000 to 2026: by people, and with AI</title>
<desc id="d">{escape(desc)}</desc>
<style>
.bg{{fill:#fbfbf9}}.ink{{fill:#1b1b1d}}.tm{{fill:#5f5f66}}.b{{font-weight:600}}.p{{fill:#8b8b86}}.o{{fill:#d9541e}}.r{{stroke:#c9c9c4;fill:none}}.k{{stroke:#1b1b1d;stroke-width:2.6}}
@media (prefers-color-scheme:dark){{.bg{{fill:#0e0e10}}.ink{{fill:#e9e9e6}}.tm{{fill:#a5a5ad}}.p{{fill:#85858d}}.o{{fill:#e8703a}}.r{{stroke:#4a4a50}}.k{{stroke:#e9e9e6}}}}
</style>
<rect class="bg" width="{W}" height="{H}"/>
'''
o += T(L, 34, 'Famous maths problems solved each year', 'ink b', 20)
o += f'<rect class="p" x="{L}" y="52" width="{S}" height="{S}" rx="2"/>' + T(L + 21, 64, 'By people') + f'<rect class="o" x="{L+128}" y="52" width="{S}" height="{S}" rx="2"/>' + T(L + 149, 64, 'With AI') + f'<rect class="o k" x="{L+248}" y="51.4" width="{S+1.2}" height="{S+1.2}" rx="2"/>' + T(L + 272, 64, 'Millennium Prize problem')
for y in by:
    for i, r in enumerate(by[y]):
        k, d = (' k', .6) if mill(r) else ('', 0)  # d keeps the ring's inside edge clear of the fill
        o += f'<rect class="{"o" if r["with_ai"] == "yes" else "p"}{k}" x="{X(y)-d:.1f}" y="{Y(i)-d:.1f}" width="{S+2*d}" height="{S+2*d}" rx="2"><title>{escape(r["problem"])} ({r["date"] or y})</title></rect>'
    if y % 5 == 0 or y == 2026: o += T(X(y) + S / 2, B + 20, str(y) if y != 2025 else '', 'ink b' if y == 2026 else 'tm', 14, 'middle')
o += f'<line class="r" x1="{L}" x2="{X(2026)+S:.1f}" y1="{B+1.5}" y2="{B+1.5}"/>'
o += T(X(2026) + S / 2, Y(n26 - 1) - 8, str(n26), 'ink b', 16, 'middle')
names = {'Erdős unit': 'Erdős unit distance (May)', 'Jacobian': 'Jacobian conjecture (Jul)', 'Navier': 'Navier–Stokes (Sep)', 'Riemann': 'Riemann hypothesis (Nov)', 'Smooth Poincaré': 'Poincaré in 4D (Dec)', 'Vojta': 'abc conjecture (Dec)', 'Birch': 'Birch–Swinnerton-Dyer (Dec)'}
pts = [(Y(i) + S / 2, v) for i, r in enumerate(by[2026]) for k, v in names.items() if r['problem'].startswith(k)]
ly, last = [], Y(5) - 2  # keep clear of the grey squares to the left
for y, _ in pts: last = min(y, last - 22); ly.append(last)
for (y, v), l in zip(pts, ly):
    x = X(2026) - 5; o += f'<path class="r" d="M{x:.1f},{y:.1f} L{x-14:.1f},{l:.1f} L{x-22:.1f},{l:.1f}"/>' + T(x - 27, l + 5, v, 'ink b', 14, 'end')
for y, k, v, up in ((2002, 'Poincaré', 'Poincaré (3D)', 24), (2013, 'primes', 'Prime gaps', 34)):
    top = Y(len(by[y]) - 1) - 4; o += f'<line class="r" x1="{X(y)+S/2:.1f}" x2="{X(y)+S/2:.1f}" y1="{top:.1f}" y2="{top-up:.1f}"/>' + T(X(y) + S / 2 - 4, top - up - 6, v, 'tm', 14)
o += T(L, 128, f'2000–2025: about {sum(ppl)/26:.0f} a year', 'ink') + T(L, 149, f'2026: {n26}, all but {n26-ai} with AI', 'ink') + T(L, 170, f'Millennium problems: {m25} in 2000–2025, {m26} in 2026', 'ink b')
o += T(L, 510, 'Source: Wikipedia, list of unsolved problems, plus three', 'tm', 12.5) + T(L, 527, 'we added. Not all have been checked by outsiders.', 'tm', 12.5)
o += logo.replace('translate(X Y)', 'translate(585 516)')
open(ROOT / 'assets/maths-problems-solved-2000-2026-millennium.svg', 'w').write(o + '</svg>\n'); print(sum(ppl), sum(ppl) / 26, min(ppl), max(ppl), n26, ai)
