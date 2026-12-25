#!/usr/bin/env python3
"""Turn the reading results (one tab-separated line per candidate, see codebook.md stage 2) into the public tables.

Usage: python3 -I tables.py ITEMS.jsonl.gz PACKDIR [PACKDIR ...]
Reads PACKDIR/out-NN.tsv: id, topic, stance, reasons, quote, note. Writes next to this script:
- coded-counts.csv      topics and stances by forum, kind and year
- reasons.csv           reasons given, by forum and stance
- political-items.csv   every item coded POL or POL-NARROW, with its link and codes (no text, no author)
"""
import collections, csv, glob, gzip, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
TOPICS, STANCES = ["POL", "POL-NARROW", "SLOW-NONPOL", "ADVICE", "NONE"], ["FOR", "AGAINST", "MIXED", "MENTION"]
code = {}
for d in sys.argv[2:]:
    for p in sorted(glob.glob(os.path.join(d, "out-*.tsv"))):
        for line in open(p):
            f = line.rstrip("\n").split("\t")
            assert len(f) >= 4 and f[1] in TOPICS, (p, line[:120])
            assert f[0] not in code, f"coded twice: {f[0]}"
            code[f[0]] = f
items = {}
for line in gzip.open(sys.argv[1], "rt"):
    r = json.loads(line)
    if r["political"]:
        items[r["id"]] = r
missing = [i for i in items if i not in code]
print(len(items), "candidates;", len(missing), "not coded;", len([i for i in code if i not in items]), "coded but not candidates")
n, why, rows = collections.defaultdict(collections.Counter), collections.defaultdict(collections.Counter), []
for i, r in items.items():
    if i not in code:
        continue
    _, topic, stance, reasons = code[i][:4]
    close = "close" in code[i][5].lower() if len(code[i]) > 5 else False
    c = n[r["site"], r["kind"], r["date"][:4]]
    c["candidates"] += 1; c[topic] += 1
    if topic == "POL":
        assert stance in STANCES, code[i]
        c[stance] += 1
        for x in {x.strip() for x in reasons.split(",")} - {"", "-"}:
            why[r["site"], stance][x] += 1
    if topic.startswith("POL"):
        rows.append([r["date"], r["site"], r["kind"][:-1], topic, stance, reasons if reasons != "-" else "", "yes" if close else "", r["karma"], r["url"].replace("forum-bots.", "forum.")])


def write(name, head, data):
    with open(os.path.join(HERE, name), "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n"); w.writerow(head); w.writerows(data)


cols = ["candidates"] + TOPICS + STANCES
write("coded-counts.csv", ["forum", "kind", "year"] + cols, [list(k) + [n[k][c] for c in cols] for k in sorted(n)])
write("reasons.csv", ["forum", "stance", "reason", "items"], [[*k, x, v] for k in sorted(why) for x, v in why[k].most_common()])
write("political-items.csv", ["date", "forum", "kind", "topic", "stance", "reasons", "close_call", "karma", "url"], sorted(rows))
