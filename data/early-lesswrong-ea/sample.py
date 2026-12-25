#!/usr/bin/env python3
"""Make reading packs from the private item file (see codebook.md). Everything it writes is private.

Usage: [SITE=lw|ea] [KIND=posts|comments] [PACKS=n] python3 sample.py ITEMS.jsonl.gz OUTDIR   (not -I: it imports match.py)
- code-NN.txt    all political candidates (POL packs), author and karma hidden, snippets around each control term
- double.txt     60 random candidates, for a second independent coding
- check-tech.txt, check-advice.txt   random keyword matches, to measure false matches
- missed.txt     random AI items that did not match the political terms, whole text up to 2,500 characters
"""
import gzip, json, os, random, sys

ITEMS, OUT = sys.argv[1:3]
random.seed(20261225)
os.makedirs(OUT, exist_ok=True)
SITE = os.environ.get("SITE")  # lw or ea; default both
KIND = os.environ.get("KIND")  # posts or comments; default both
rows = [d for d in map(json.loads, gzip.open(ITEMS, "rt")) if SITE in (None, d["site"]) and KIND in (None, d["kind"])]
rows.sort(key=lambda d: d["id"])


def snip(d, starts, w=420, cap=4):
    t, out, last = d["text"], [], -1
    for s in starts:
        if s < last or len(out) == cap:
            continue
        a, b = max(0, s - w), min(len(t), s + w); last = b
        out.append(("…" if a else "") + t[a:b].replace("\n", " ") + ("…" if b < len(t) else ""))
    return out


def head(n, d):
    return f"\n=== {n} | id={d['id']} | {d['site']} {d['kind'][:-1]} {d['date']} | on: {d['title']}\n"


pol = [d for d in rows if d["political"]]
random.shuffle(pol)
size = max(1, -(-len(pol) // int(os.environ.get("PACKS", "10"))))
for k in range(0, len(pol), size):
    with open(f"{OUT}/code-{k // size:02d}.txt", "w") as f:
        for i, d in enumerate(pol[k:k + size]):
            f.write(head(k + i, d) + "\n".join("- " + s for s in snip(d, [s[0] for s in d["spans"]])) + "\n")
with open(f"{OUT}/double.txt", "w") as f:
    for i, d in enumerate(random.sample(pol, min(60, len(pol)))):
        f.write(head(i, d) + "\n".join("- " + s for s in snip(d, [s[0] for s in d["spans"]])) + "\n")
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from match import A, T
for name, key, rx in (("tech", "tech", T), ("advice", "advice", A)):
    m = [d for d in rows if d[key]]
    with open(f"{OUT}/check-{name}.txt", "w") as f:
        for i, d in enumerate(random.sample(m, min(60, len(m)))):
            f.write(head(i, d) + "\n".join("- " + s for s in snip(d, [x.start() for x in rx.finditer(d["text"])], 220, 2)) + "\n")
no = [d for d in rows if not d["political"]]
with open(f"{OUT}/missed.txt", "w") as f:
    for i, d in enumerate(random.sample(no, min(200, len(no)))):
        f.write(head(i, d) + d["text"][:2500].replace("\n", " ") + "\n")
print(len(rows), "AI items;", len(pol), "political candidates;", size, "per pack")
