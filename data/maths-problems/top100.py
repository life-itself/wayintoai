"""Snapshot the top 100 open maths problems, and how many of each year's top 100 were solved, from Damon Binder's tracker and essay.
Writes top-100.csv and solved-by-year.csv. Run: python3 top100.py, then python3 top100_chart.py"""
import csv, json, pathlib, urllib.request
HERE = pathlib.Path(__file__).parent; BASE = 'https://defensesindepth.bio/'
get = lambda p: urllib.request.urlopen(urllib.request.Request(BASE + p, headers={'User-Agent': 'Mozilla/5.0'}), timeout=60).read().decode()
def first_json(text, start, bracket): return json.JSONDecoder().raw_decode(text[text.index(bracket, text.index(start)):])[0]
P = first_json(get('mathocalypse-tracker/data.js'), 'PROBLEMS', '[')
fields = ['rank', 'problem', 'field', 'posed', 'papers', 'solved', 'result', 'with_ai', 'who_or_what', 'proof', 'written_proof', 'lean_proof', 'source']
# Our rule: any AI in the solution counts as AI. The tracker splits "AI" from "people with AI"; we don't.
rows = []
for p in P:
    done = bool(p.get('date')) and p.get('level') != 'announced'
    rows.append(dict(rank=p['rank'], problem=p['name'], field=p['field'], posed=p['posed'], papers=p['papers'], solved=p['date'] if done else '', result=p['kind'].replace('other', 'resolved') if done else '',
        with_ai='' if not done else 'no' if p['by'] == 'people' else 'yes', who_or_what=(p.get('who') or '') if done else '',
        proof={'both': 'written and Lean', 'written': 'written only', 'formal': 'Lean only'}[p['level']] if done else '',
        written_proof=p.get('written', '') if done else '', lean_proof=p.get('formal', '') if done else '', source=p.get('source', '') if done else ''))
# What we have found that the tracker doesn't have yet. An entry is ignored once the tracker lists the problem as solved.
for c in csv.DictReader(open(HERE / 'our-additions.csv')):
    r = next(r for r in rows if r['problem'] == c['problem'])
    if not r['solved']: r.update({k: v for k, v in c.items() if k not in ('problem', 'note')})
def write(name, cols, rs):
    with open(HERE / name, 'w', newline='') as fh: w = csv.DictWriter(fh, cols, lineterminator='\n'); w.writeheader(); w.writerows(rs)
write('top-100.csv', fields, rows)
D = first_json(get('quantifying-the-mathocalypse/interactive/'), 'RANKINGS', '{'); hist = []
for y in range(1975, 2026):
    s = [D['problems'][e[0]] for e in D['top'][str(y)][:100]]; s = [p for p in s if p.get('resolved') == y]
    hist.append(dict(year=y, solved=len(s), with_ai=sum(p['by'] != 'human' for p in s), problems='; '.join(p['name'] for p in s)))
s = [r for r in rows if r['solved']]; hist.append(dict(year=2026, solved=len(s), with_ai=sum(r['with_ai'] == 'yes' for r in s), problems='see top-100.csv'))
write('solved-by-year.csv', ['year', 'solved', 'with_ai', 'problems'], hist)
print(len(rows), 'problems,', len(s), 'solved,', hist[-1]['with_ai'], 'with AI; mean age', sum(2026 - r['posed'] for r in s) / len(s), '; 1977-2025:', sum(h['solved'] for h in hist if 1977 <= h['year'] <= 2025))
