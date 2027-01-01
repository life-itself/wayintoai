"""Draw the two top-100 graphics and the full list page from top-100.csv and solved-by-year.csv. Run after top100.py."""
import csv, pathlib, re
from html import escape
HERE = pathlib.Path(__file__).parent; ROOT = HERE.parent.parent; STAMP = '2026-12-31'
rows = list(csv.DictReader(open(HERE / 'top-100.csv'))); hist = list(csv.DictReader(open(HERE / 'solved-by-year.csv')))
logo = re.search(r'(<g id="wayintoai".*?</g>)', open(ROOT / 'docs/numbers-and-charts.md').read(), re.S).group(1)
solved = [r for r in rows if r['solved']]; n = len(solved); ai = sum(r['with_ai'] == 'yes' for r in solved)
MILL = {'Riemann hypothesis', 'P versus NP', 'Birch and Swinnerton-Dyer conjecture', 'Hodge conjecture', 'Navier-Stokes regularity'}
assert MILL <= {r['problem'] for r in rows}
T = lambda x, y, s, c='ink', z=14, a='start': f'<text class="{c}" x="{x:.1f}" y="{y:.1f}" font-size="{z}" text-anchor="{a}">{escape(s)}</text>'
def svg(w, h, title, desc, body):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" font-family="'IBM Plex Mono', ui-monospace, SFMono-Regular, Menlo, monospace" role="img" aria-labelledby="t d">
<title id="t">{escape(title)}</title>
<desc id="d">{escape(desc)}</desc>
<style>
.bg{{fill:#fbfbf9}}.ink{{fill:#1b1b1d}}.tm{{fill:#5f5f66}}.b{{font-weight:600}}.o{{fill:#d9541e}}.p{{fill:#1b1b1d}}.g{{fill:#e6e6e1}}.h{{fill:#8b8b86}}.on{{fill:#fff;font-weight:600}}.off{{fill:#77777c}}.k{{fill:none;stroke:#1b1b1d;stroke-width:3.5}}.r{{stroke:#c9c9c4;fill:none}}
@media (prefers-color-scheme:dark){{.bg{{fill:#0e0e10}}.ink{{fill:#e9e9e6}}.tm{{fill:#a5a5ad}}.o{{fill:#d9541e}}.p{{fill:#e9e9e6}}.g{{fill:#26262a}}.h{{fill:#85858d}}.pn{{fill:#0e0e10}}.off{{fill:#94949c}}.k{{stroke:#e9e9e6}}.r{{stroke:#4a4a50}}}}
</style>
<rect class="bg" width="{w}" height="{h}"/>
{body}</svg>
'''
# 1. The square: one cell per problem, most-studied first
W, L, S, G, TOP = 720, 20, 62.6, 6, 118; H = 880
b = f'<text class="ink b" x="{L-3}" y="76" font-size="76">{n}</text>' + T(L + 112, 46, 'of the 100 most-studied open maths', 'ink', 21) + T(L + 112, 74, f'problems were solved in 2026', 'ink', 21)
b += T(L, 104, f'{ai} of the {n} with AI. Not every proof has been checked by outsiders yet.', 'tm', 14)
for i, r in enumerate(rows):
    x, y = L + i % 10 * (S + G), TOP + i // 10 * (S + G); c = 'g' if not r['solved'] else 'o' if r['with_ai'] == 'yes' else 'p'
    b += f'<rect class="{c}" x="{x:.1f}" y="{y:.1f}" width="{S}" height="{S}"><title>{escape(r["problem"])}</title></rect>'
    if r['problem'] in MILL: b += f'<rect class="k" x="{x+1.7:.1f}" y="{y+1.7:.1f}" width="{S-3.4:.1f}" height="{S-3.4:.1f}"/>'
    b += T(x + S / 2, y + S / 2 + 7, r['rank'], {'g': 'off', 'o': 'on', 'p': 'on pn'}[c], 19, 'middle')
ky = TOP + 10 * (S + G) + 12
for x, c, s in ((L, 'o', 'With AI'), (L + 118, 'p', 'People alone'), (L + 284, 'g', 'Still open'), (L + 432, 'k', 'Millennium Prize problem')):
    d = 1.7 if c == 'k' else 0; b += f'<rect class="{c}" x="{x+d}" y="{ky+d:.1f}" width="{16-2*d}" height="{16-2*d}"/>' + T(x + 24, ky + 13, s)
b += logo.replace('translate(X Y)', f'translate({L} {H-28})') + T(W - L, H - 15, 'Paper counts: zbMATH, via D. Binder. 31 Dec 2026', 'tm', 12, 'end')
(ROOT / f'assets/maths-top-100-solved-{STAMP}.svg').write_text(svg(W, H, f'{n} of the 100 most-studied open maths problems were solved in 2026', f'A ten by ten grid, one square per problem. {n} are filled as solved: {ai} with AI, {n-ai} by people alone. {100-n} are still open. Of the five Millennium Prize problems in the list, Riemann, Birch and Swinnerton-Dyer and Navier-Stokes are solved; P versus NP and Hodge are open.', b))
# 1b. The same 100, each sized by how many papers name it
PAP = lambda r: int(r['papers'])
def squarify(items, x, y, w, h):  # standard squarified treemap; items sorted big to small
    out = []; scale = w * h / sum(map(PAP, items)); items = list(items)
    while items:
        side = min(w, h); row = []; worst = 1e9
        while items:
            a = [PAP(r) * scale for r in row + [items[0]]]; s = sum(a); q = max(max(side * side * v / s / s, s * s / side / side / v) for v in a)
            if q > worst: break
            worst = q; row.append(items.pop(0))
        s = sum(PAP(r) * scale for r in row); d = s / side; p = 0
        for r in row:
            e = PAP(r) * scale / d; out.append((r, x, y + p, d, e) if w >= h else (r, x + p, y, e, d)); p += e
        if w >= h: x += d; w -= d
        else: y += d; h -= d
    return out
SHORT = {'Birch and Swinnerton-Dyer conjecture': 'Birch & Swinnerton- Dyer', 'Exponential time hypothesis': 'Exponen- tial time', 'Strong exponential time hypothesis': 'Strong exp. time', 'Navier-Stokes regularity': 'Navier– Stokes', 'P versus NP': 'P versus NP', 'Jacobian conjecture': 'Jacobian', 'abc conjecture': 'abc', "Waring's problem": 'Waring', "Hilbert's sixteenth problem": 'Hilbert 16th', 'Goldbach conjecture': 'Goldbach', 'Hodge conjecture': 'Hodge', 'Cosmic censorship': 'Cosmic censorship', 'Unique games conjecture': 'Unique games', 'Baum-Connes conjecture': 'Baum– Connes', 'Collatz conjecture': 'Collatz', 'Riemann hypothesis': 'Riemann hypothesis', 'Twin prime conjecture': 'Twin primes', 'Graph isomorphism problem': 'Graph isomorphism', 'Invariant subspace problem': 'Invariant subspace', 'Ramanujan-Petersson conjecture': 'Rama- nujan', 'Penrose inequality': 'Penrose', 'Existence of one-way functions': 'One-way functions', 'Hadwiger conjecture (graph coloring)': 'Hadwiger', 'Schanuel conjecture': 'Schanuel', 'Dirichlet divisor problem': 'Dirichlet divisor', 'Tamagawa number conjecture': 'Tamagawa number', 'Standard conjectures': 'Standard', 'Bombieri–Lang conjecture': 'Bombieri –Lang', 'Lindelöf hypothesis': 'Lindelöf', 'Kakeya conjecture': 'Kakeya'}
share = sum(PAP(r) for r in solved) / sum(map(PAP, rows)); W, H, TOP2 = 720, 886, 124
b3 = f'<text class="ink b" x="{L-3}" y="76" font-size="76">{n}</text>' + T(L + 112, 46, "of maths' 100 biggest problems", 'ink', 21) + T(L + 112, 74, 'were solved in 2026', 'ink', 21) + T(L, 106, 'Bigger box: more papers written about it, 1996 to 2025.', 'tm', 14)
for r, x, y, w, h in squarify(sorted(rows, key=PAP, reverse=True), L, TOP2, 680, 680):
    c = 'g' if not r['solved'] else 'o' if r['with_ai'] == 'yes' else 'p'; m = r['problem'] in MILL
    b3 += f'<rect class="{c}" x="{x+1:.1f}" y="{y+1:.1f}" width="{w-2:.1f}" height="{h-2:.1f}"><title>{escape(r["problem"])}</title></rect>'
    if m: b3 += f'<rect class="k" x="{x+2.7:.1f}" y="{y+2.7:.1f}" width="{w-5.4:.1f}" height="{h-5.4:.1f}"/>'
    words = SHORT.get(r['problem'], re.sub(r" (conjectures?|problem|hypothesis)\b.*| \(.*", '', r['problem'])).split()
    lines = []
    if PAP(r) < 150: continue  # name only the bigger boxes
    for z in (24, 17, 14, 12) if PAP(r) > 500 else (17, 14, 12, 10.5):
        lines = []
        for wd in words:
            if lines and len(lines[-1] + ' ' + wd) * z * .61 < w - 14: lines[-1] += ' ' + wd
            else: lines.append(wd)
        if max(map(len, lines)) * z * .61 < w - 15 and len(lines) * z * 1.2 < h - 10: break
    else: continue
    for q, s in enumerate(lines): b3 += T(x + 9, y + 9 + z * .85 + q * z * 1.2, s, {'g': 'ink', 'o': 'on', 'p': 'on pn'}[c], z)
ky = TOP2 + 692
for x, c, s in ((L, 'o', 'With AI'), (L + 118, 'p', 'People alone'), (L + 284, 'g', 'Still open'), (L + 432, 'k', 'Millennium Prize problem')):
    d = 1.7 if c == 'k' else 0; b3 += f'<rect class="{c}" x="{x+d}" y="{ky+d:.1f}" width="{16-2*d}" height="{16-2*d}"/>' + T(x + 24, ky + 13, s)
b3 += logo.replace('translate(X Y)', f'translate({L} {H-28})') + T(W - L, H - 15, 'Paper counts: zbMATH, via D. Binder', 'tm', 12, 'end')
(ROOT / f'assets/maths-top-100-by-size-{STAMP}.svg').write_text(svg(W, H, f"{n} of maths' 100 biggest problems were solved in 2026", f'One box per problem, sized by how many papers name it. {n} are filled as solved, {ai} of them with AI. Together they account for {share:.0%} of the papers.', b3))
print('share of papers', share)
# 2. Every year since 1976, each against its own top 100. Millennium Prize problems ringed, famous ones named
hm = {int(h['year']): h for h in hist}; W, H, B, Q, V, ST = 720, 560, 498, 10.6, 7.8, 13.4; X0 = lambda y: L + (y - 1976) * ST
b = T(L, 40, f'2026: {n} solved', 'ink b', 20) + T(L, 66, '1976 to 2025: 53 solved, in 50 years', 'ink', 20)
assert sum(int(hm[y]['solved']) for y in range(1976, 2026)) == 53
OLD = {'Four color theorem': 'Four colours', "Fermat's last theorem": 'Fermat', 'Poincaré conjecture': 'Poincaré'}
for y in range(1976, 2026):
    for i, p in enumerate(x for x in hm[y]['problems'].split('; ') if x):
        b += f'<rect class="h" x="{X0(y):.1f}" y="{B-(i+1)*V:.1f}" width="{Q}" height="{V-1.6:.1f}"/>'
        if p == 'Poincaré conjecture': b += f'<rect class="k" style="stroke-width:2" x="{X0(y):.1f}" y="{B-(i+1)*V:.1f}" width="{Q}" height="{V-1.6:.1f}"/>'
        if p in OLD:
            top = B - int(hm[y]['solved']) * V - 4; b += f'<line class="r" x1="{X0(y)+Q/2:.1f}" x2="{X0(y)+Q/2:.1f}" y1="{top:.1f}" y2="{top-26:.1f}"/>' + T(X0(y) if y == 1976 else X0(y) + Q / 2, top - 32, OLD[p], 'ink', 14, 'start' if y == 1976 else 'middle')
NEW = {'Navier-Stokes regularity': 'Navier–Stokes (Sep)', 'Unique games conjecture': 'Unique games (Oct)', 'Kakeya conjecture': 'Kakeya (Oct)', 'Riemann hypothesis': 'Riemann hypothesis (Nov)', 'abc conjecture': 'abc (Dec)', 'Birch and Swinnerton-Dyer conjecture': 'Birch–Swinnerton-Dyer (Dec)', 'Cosmic censorship': 'Cosmic censorship (Dec)'}
last = B - 26
for i, r in enumerate(sorted(solved, key=lambda r: (r['solved'], int(r['rank'])))):
    y = B - (i + 1) * V; b += f'<rect class="{"o" if r["with_ai"] == "yes" else "h"}" x="{X0(2026):.1f}" y="{y:.1f}" width="{Q}" height="{V-1.6:.1f}"/>'
    if r['problem'] in MILL: b += f'<rect class="k" style="stroke-width:2" x="{X0(2026):.1f}" y="{y:.1f}" width="{Q}" height="{V-1.6:.1f}"/>'
    if r['problem'] in NEW:
        c = y + V / 2 - 1; last = min(c, last - 20); b += f'<path class="r" d="M{X0(2026)-4:.1f},{c:.1f} L{X0(2026)-18:.1f},{last:.1f} L{X0(2026)-26:.1f},{last:.1f}"/>' + T(X0(2026) - 31, last + 5, NEW[r['problem']], 'ink b' if r['problem'] in MILL else 'ink', 14, 'end')
for y in (1976, 1986, 1996, 2006, 2016, 2026): b += T(L if y == 1976 else X0(y) + (Q if y == 2026 else Q / 2), B + 20, str(y), 'ink b' if y == 2026 else 'tm', 14, 'start' if y == 1976 else 'end' if y == 2026 else 'middle')
b += f'<line class="r" x1="{L}" x2="{X0(2026)+Q:.1f}" y1="{B+1}" y2="{B+1}"/>' + T(X0(2026) + Q, B - n * V - 10, str(n), 'ink b', 20, 'end')
for yy, c, s in ((92, 'h', 'Solved by people'), (114, 'o', 'Solved with AI'), (136, 'k', 'Millennium Prize problem')):
    d = 1.2 if c == 'k' else 0; b += f'<rect class="{c}" {"style='stroke-width:2.4'" if d else ""} x="{L+d}" y="{yy+d}" width="{13-2*d}" height="{13-2*d}"/>' + T(L + 22, yy + 11, s)
b += logo.replace('translate(X Y)', f'translate({L} {H-28})') + T(W - L, H - 15, 'Paper counts: zbMATH, via D. Binder', 'tm', 12, 'end')
(ROOT / f'assets/maths-top-100-by-year-{STAMP}c.svg').write_text(svg(W, H, 'Top-100 maths problems solved each year, 1976 to 2026', f'From 1976 to 2025 people solved 53 problems from the top 100 of their year, at most 4 a year, including the four colour theorem, Fermat and Poincaré. In 2026 it was {n}, {ai} of them with AI. Millennium Prize problems are ringed: Poincaré in 2003, and Navier-Stokes, Riemann and Birch and Swinnerton-Dyer in 2026.', b))
# 2b. What experts expected. IMO: Forecasting Research Institute (post of 28 Dec 2026). Unsolved problem: AI Impacts survey, Oct 2023, median 27 years (arXiv:2401.02843)
W, H = 720, 300; X = lambda y: 40 + (y - 2023) * 23.2; b = ''
for y0, head, hit, guess in ((36, 'Win gold at the maths olympiad', (2025, '2025'), ((2030, 'Experts: 2030'), (2035, 'Top forecasters: 2035'))), (146, 'Solve a famous unsolved maths problem', (2026, '2026'), ((2050, 'Experts: 2050'),))):
    b += T(L, y0, head, 'ink b', 17); y = y0 + 34; far = guess[-1][0]
    b += f'<line x1="{X(hit[0]):.1f}" x2="{X(far):.1f}" y1="{y}" y2="{y}" class="r" stroke-width="3"/>'
    for g, s in guess: b += f'<circle class="h" cx="{X(g):.1f}" cy="{y}" r="8"/>' + T(X(g), y + 30, s, 'tm', 14, 'end' if g > 2045 else 'middle' if g < 2033 else 'start')
    b += f'<circle class="o" cx="{X(hit[0]):.1f}" cy="{y}" r="9"/>' + T(X(hit[0]), y + 31, hit[1], 'ink b', 15, 'middle')
b += f'<circle class="o" cx="{L+8}" cy="238" r="7"/>' + T(L + 24, 243, 'When AI did it') + f'<circle class="h" cx="{L+188}" cy="238" r="7"/>' + T(L + 204, 243, 'Typical forecast')
b += logo.replace('translate(X Y)', f'translate({L} {H-28})') + T(W - L, H - 15, 'AI Impacts 2023; Forecasting Research Institute', 'tm', 12, 'end')
(ROOT / 'assets/maths-ai-forecasts-2027-01.svg').write_text(svg(W, H, 'When experts expected AI to reach two milestones in maths, and when it did', 'Maths olympiad gold: typical expert 2030, typical top forecaster 2035, happened 2025. Solving a long-standing unsolved problem such as a Millennium Prize problem: typical AI researcher in 2023 said 2050, happened 2026.', b))
# 3. The list page
table = '| # | Problem | Open since | Solved | By | Proof |\n|---|---|---|---|---|---|\n'
for r in rows:
    links = ', '.join(f'[{k}]({r[c]})' for k, c in (('paper', 'written_proof'), ('Lean', 'lean_proof')) if r[c]) or (f'[source]({r["source"]})' if r['source'] else '')
    name = f'**{r["problem"]}**' if r['solved'] else r['problem']; word = {'disproved': ' (false)'}.get(r['result'], '')
    table += f'| {r["rank"]} | {name}{word} | {r["posed"]} | {r["solved"] or "open"} | {dict(yes="AI", no="People").get(r["with_ai"], "")} | {links} |\n'
p = ROOT / 'ref/maths-top-100.md'; t = p.read_text(); p.write_text(re.sub(r'(<!-- table -->\n\n).*', lambda m: m[1] + table, t, flags=re.S))
print(n, ai, sum(2026 - int(r['posed']) for r in solved) / n, sum(r['proof'] != 'written only' for r in solved))
# 4. Zoom in on 2026: running total by day, with the big ones named
import datetime, collections
days = collections.Counter(r['solved'] for r in solved); D = lambda s: (datetime.date.fromisoformat(s) - datetime.date(2026, 1, 1)).days
W, H, B, TP = 720, 540, 470, 70; XD = lambda d: L + d * (W - 2 * L) / 365; YN = lambda k: B - k * (B - TP) / n
tot = 0; pts = [(XD(0), YN(0))]; at = {}
for s in sorted(days): pts += [(XD(D(s)), YN(tot))]; tot += days[s]; pts += [(XD(D(s)), YN(tot))]; at[s] = tot
pts.append((XD(364), YN(tot))); assert tot == n
path = ' L'.join(f'{x:.1f},{y:.1f}' for x, y in pts)
b4 = f'<path class="o" opacity=".16" d="M{path} L{XD(364):.1f},{B} Z"/><path d="M{path}" style="fill:none;stroke:#d9541e;stroke-width:3;stroke-linejoin:round"/>'
b4 += T(L, 40, 'Top-100 maths problems solved in 2026, running total', 'ink b', 17)
by = {r['problem']: r['solved'] for r in rows}
LAB = [('Jacobian conjecture', 'Jacobian', 0), ('Navier-Stokes regularity', 'Navier–Stokes', 0), ('Unique games conjecture', f'OpenAI releases {days["2026-10-06"]} at once', 0), ('Exponential time hypothesis', 'Exponential time, Kakeya', 0), ('Riemann hypothesis', 'Riemann hypothesis', 0), ('abc conjecture', 'abc', 0), ('Birch and Swinnerton-Dyer conjecture', 'Birch–Swinnerton-Dyer', 0), ('Cosmic censorship', 'Cosmic censorship', 0)]
last = B - 14
for p, name, _ in LAB:
    s = by[p]; x, y = XD(D(s)), YN(at[s]); yl = min(y, last - 23); last = yl; d = datetime.date.fromisoformat(s)
    b4 += f'<circle class="o" cx="{x:.1f}" cy="{y:.1f}" r="4.5"/>' + (f'<path class="r" d="M{x-7:.1f},{y:.1f} L{x-16:.1f},{yl:.1f}"/>') + T(x - 20, yl + 5, f'{name}, {d.day} {d:%b}', 'ink b' if p in MILL else 'ink', 14, 'end')
yp = YN(1); b4 += f'<line x1="{L}" x2="{XD(364):.1f}" y1="{B}" y2="{yp:.1f}" class="k" style="stroke-width:1.6;stroke-dasharray:5 4"/>' + T(L, B - 17, 'Usual pace: one a year', 'tm', 14)
b4 += T(XD(364), YN(n) - 12, str(n), 'ink b', 22, 'end') + f'<line class="r" x1="{L}" x2="{W-L}" y1="{B}" y2="{B}"/>'
for m, s in ((1, 'Jan'), (3, 'Mar'), (5, 'May'), (7, 'Jul'), (9, 'Sep'), (11, 'Nov')): b4 += T(XD((datetime.date(2026, m, 1) - datetime.date(2026, 1, 1)).days), B + 20, s, 'tm', 14)
b4 += T(W - L, B + 20, 'Dec', 'tm', 14, 'end') + logo.replace('translate(X Y)', f'translate({L} {H-28})') + T(W - L, H - 15, 'Bold: Millennium Prize problem', 'tm', 12, 'end')
(ROOT / f'assets/maths-top-100-during-2026.svg').write_text(svg(W, H, 'Top-100 maths problems solved during 2026, running total', 'None until late May, 3 by the end of August, ' + ', '.join(f'{sum(v for k, v in days.items() if k <= e)} by the end of {m}' for m, e in (('September', '2026-09-30'), ('October', '2026-10-31'), ('November', '2026-11-30'), ('December', '2026-12-31'))) + '. The usual pace is about one a year.', b4))
print(sorted(days.items()))
