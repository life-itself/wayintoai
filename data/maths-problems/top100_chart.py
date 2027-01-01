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
b += logo.replace('translate(X Y)', f'translate({L} {H-28})') + T(W - L, H - 15, 'Data: Damon Binder, plus one we added. 31 Dec 2026', 'tm', 12, 'end')
(ROOT / f'assets/maths-top-100-solved-{STAMP}.svg').write_text(svg(W, H, f'{n} of the 100 most-studied open maths problems were solved in 2026', f'A ten by ten grid, one square per problem. {n} are filled as solved: {ai} with AI, {n-ai} by people alone. {100-n} are still open. Of the five Millennium Prize problems in the list, Riemann, Birch and Swinnerton-Dyer and Navier-Stokes are solved; P versus NP and Hodge are open.', b))
# 2. Every year since 1975, each against its own top 100
yrs = [(int(h['year']), int(h['solved']), int(h['with_ai'])) for h in hist]; yrs[-1] = (2026, n, ai)
W, H, B, ST, Q, V = 720, 500, 436, 13.1, 10.6, 7.0
yrs = [v for v in yrs if v[0] >= 1976]; start = 1976; before = sum(k for y, k, a in yrs if y < 2026)  # the 50 years before 2026, a round number, not picked to fit
ST = 13.4
b = ''
for y, k, a in yrs:
    for i in range(k): b += f'<rect class="{"h" if y < 2026 else "o" if i < a else "p"}" x="{L+(y-1976)*ST:.1f}" y="{B-(i+1)*V:.1f}" width="{Q}" height="{V-1.4:.1f}"/>'
    if y in (1976, 1986, 1996, 2006, 2016, 2026): b += T(L if y == 1976 else L + 50 * ST + Q if y == 2026 else L + (y - 1976) * ST + Q / 2, B + 20, str(y), 'ink b' if y == 2026 else 'tm', 14, 'start' if y == 1976 else 'end' if y == 2026 else 'middle')
b += f'<line class="r" x1="{L}" x2="{L+50*ST+Q:.1f}" y1="{B+1.5}" y2="{B+1.5}"/>' + T(L + 50 * ST + Q, B - n * V - 10, str(n), 'ink b', 22, 'end')
b += T(L, 60, f'2026: {n} solved, {ai} with AI', 'ink b', 20) + T(L, 88, f'{start}–2025: {before} solved, in {2026-start} years', 'ink', 20) + T(L, 300, 'Top-100 problems solved each year. Never more than', 'tm', 14) + T(L, 320, f'{max(k for y, k, a in yrs if y < 2026)} a year, until 2026. One block is one problem.', 'tm', 14)
b += logo.replace('translate(X Y)', f'translate({L} {H-28})') + T(W - L, H - 15, 'Data: Damon Binder, plus one we added', 'tm', 12, 'end')
(ROOT / f'assets/maths-top-100-by-year-{STAMP}.svg').write_text(svg(W, H, f'Top-100 maths problems solved each year, 1976 to 2026', f'From {start} to 2025, {before} problems were solved from the top 100 of their year, at most 4 a year. In 2026 it was {n}, {ai} of them with AI.', b))
# 3. The list page
table = '| # | Problem | Open since | Solved | By | Proof |\n|---|---|---|---|---|---|\n'
for r in rows:
    links = ', '.join(f'[{k}]({r[c]})' for k, c in (('paper', 'written_proof'), ('Lean', 'lean_proof')) if r[c]) or (f'[source]({r["source"]})' if r['source'] else '')
    name = f'**{r["problem"]}**' if r['solved'] else r['problem']; word = {'disproved': ' (false)'}.get(r['result'], '')
    table += f'| {r["rank"]} | {name}{word} | {r["posed"]} | {r["solved"] or "open"} | {dict(yes="AI", no="People").get(r["with_ai"], "")} | {links} |\n'
p = ROOT / 'ref/maths-top-100.md'; t = p.read_text(); p.write_text(re.sub(r'(<!-- table -->\n\n).*', lambda m: m[1] + table, t, flags=re.S))
print(n, ai, before, start, sum(2026 - int(r['posed']) for r in solved) / n, sum(r['proof'] != 'written only' for r in solved))
