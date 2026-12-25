"""Rebuild problems.csv from two saved versions of Wikipedia's list. Run: python3 build.py OLD.txt NEW.txt
OLD is the wikitext of revision 1329047636 (23 Dec 2025), NEW is the wikitext as of 24 Dec 2026.
Rules: top-level entries only (consequences listed underneath are not counted), 2000 on, first year given."""
import csv, re, sys, pathlib
HERE = pathlib.Path(__file__).parent
def clean(s):
    s = re.sub(r'<ref[^>/]*/>', '', s); s = re.sub(r'<ref[^>]*>.*?</ref>', '', s, flags=re.S)
    for _ in range(3): s = re.sub(r'\{\{[^{}]*\}\}', '', s)
    s = re.sub(r'\[\[([^|\]]*\|)?([^\]]*)\]\]', r'\2', s); return re.sub(r"'''?|</?math>", '', s)
def solved(path):
    t = clean(open(path).read()); i = re.search(r'== *Problems solved since', t).start(); s = t[i:t.index('== See also', i)]
    for b in re.split(r'\n(?=\*|=)', s):
        b = re.sub(r'\s+', ' ', b).strip()
        if b.startswith('*') and not b.startswith('**'): yield b.lstrip('* ')
rows, seen = [], set()
for src, path in (('Wikipedia, 23 Dec 2025', sys.argv[1]), ('Wikipedia, 24 Dec 2026', sys.argv[2])):
    for b in solved(path):
        y = re.search(r'\(([^()]*?),? ?(?:series of preprints in )?((?:19|20)\d\d)', b)
        name = re.split(r' \((?=[A-ZL][^()]*(?:19|20)\d\d|Various)', b)[0].split(':')[0].strip()
        key = re.sub(r'\W', '', name.lower().replace('disproof of', ''))[:18]
        if not y or int(y[2]) < 2000 or int(y[2]) > 2025 or key in seen: continue
        seen.add(key); rows.append([y[2], '', name, y[1].strip(' ,'), 'no', '', src])
rows.sort(key=lambda r: (r[0], r[2]))
new = list(csv.reader(open(HERE / '2026.csv')))[1:]
with open(HERE / 'problems.csv', 'w', newline='') as f:
    w = csv.writer(f, lineterminator='\n'); w.writerow('year,date,problem,solved_by,with_ai,ai_system,source'.split(',')); w.writerows(rows + new)
print(len(rows), len(new))
