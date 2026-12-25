#!/usr/bin/env python3
"""Stage 1 of codebook.md: keyword matching. Counts by forum, kind and year, plus a private file of candidates.

Usage: python3 -I match.py RAWDIR OUTDIR
Reads RAWDIR/{lw,ea}/{posts,comments}.jsonl.gz from fetch.py. Writes keyword-counts.csv next to this script (public)
and OUTDIR/items.jsonl.gz, one line per AI item with its text (private, never committed).
"""
import collections, csv, gzip, html, json, multiprocessing, os, re, sys

RAW, OUT = sys.argv[1], sys.argv[2]
AI = r"(?:\bA\.?G?I\b\.?s?|\bAIs\b|\bAGIs\b|\b[uU]?FAIs?\b|\bUFAIs?\b|(?i:artificial(?: general)? intelligence|super-?intelligen(?:ce|ces|t)|machine intelligence|seed AI|intelligence explosion|\bsingularity\b))"
AI = AI.replace(r"\bA\.?G?I\b\.?s?", r"\bA\.?I\b|\bAGI\b")
T = re.compile(r"(?i:friendly (?:AI|AGI|artificial|super)|\bfriendliness\b|(?:\bAI|\bAGI|value|intent|inner|outer) alignment|alignment (?:problem|research)|aligned (?:AI|AGI|superintell)|value[- ](?:learning|loading)|(?:the|AI) control problem|\bAI control\b|corrigib|coherent extrapolated volition|\bAI[- ]box|boxed AI|box(?:ing)? (?:an |the )?AI|oracle AI|mesa-?optimi[sz]|agent foundations|technical AI safety|AI safety research|provably (?:safe|friendly))|\bFAIs?\b|\bCEV\b")
DO = r"(?:slow(?:s|ed|ing)?(?: down)?|delay(?:s|ed|ing)?|halt(?:s|ed|ing)?|stop(?:s|ped|ping)?|paus(?:e|es|ed|ing)|restrict(?:s|ed|ing|ions?)?)"
CTRL = re.compile(r"(?i:\bban(?:s|ned|ning)?\b|\bmoratori(?:um|a|ums)\b|\bprohibit|\boutlaw|\b(?:make|making|made|declare)\b.{0,30}\billegal\b|\brelinquish|\btreat(?:y|ies)\b|\b(?:de|over)?regulat(?:e|es|ed|ing|ion|ions|or|ors|ory)\b|\barms control|\bnon-?proliferation|\blobby(?:ing|ist|ists)?\b|\bprotest|\bactivis[mt]|\bpolitical (?:action|movement|pressure|campaign|solution|will)|\b(?:public|mass|social) movement|\b" + DO + r"\b(?=.{0,60}(?:\bAI|\bAGI|artificial|superintell|research|development|progress|technolog)))")
A = re.compile(r"(?i:\bAI[- ](?:policy|governance|strategy)|governance of (?:AI|artificial)|policy-?makers?|policy research|advis(?:e|es|ing) (?:the )?governments?|\bGovAI\b|Center for Security and Emerging Technology)|\bCSET\b")
AIR = re.compile(AI)


def text(h):
    h = re.sub(r"(?is)<(style|script)\b.*?</\1>", " ", h or "")  # styling code that comes with formulas
    h = re.sub(r"(?is)<blockquote.*?</blockquote>", " ", h)  # other people's words
    h = re.sub(r"(?i)</?(p|div|br|li|h\d|tr)[^>]*>", "\n", h)
    t = html.unescape(re.sub(r"<[^>]+>", "", h))
    t = "\n".join(l for l in t.split("\n") if not l.lstrip().startswith(">"))  # typed quote marks
    return re.sub(r"[ \t\r\f\v\u00a0]+", " ", t).strip()


def spans(t):
    ai = [m.start() for m in AIR.finditer(t)]
    out = []
    for m in CTRL.finditer(t):
        if any(m.start() - 200 <= a <= m.end() + 200 for a in ai):
            out.append((m.start(), m.group(0)[:40]))
    return out


def read(job):
    """One line of raw data to (forum, kind, year, words, AI item or None). Run in parallel."""
    site, kind, line = job
    r = json.loads(line)
    y = r["postedAt"][:4]
    if r.get("draft") or r.get("deleted") or not "2010" <= y <= "2020":
        return None
    t = text((r.get("contents") or {}).get("html"))
    if kind == "posts":
        t = r["title"] + "\n" + t
    item = None
    if AIR.search(t):
        sp = spans(t)
        item = {"id": r["_id"], "site": site, "kind": kind, "date": r["postedAt"][:10], "author": (r.get("user") or {}).get("displayName"),
                "karma": r["baseScore"], "url": r["pageUrl"], "title": r.get("title"), "post": r.get("postId"), "parent": r.get("parentCommentId"),
                "tech": bool(T.search(t)), "political": bool(sp), "advice": bool(A.search(t)), "spans": sp, "text": t}
    return site, kind, y, r["_id"], r.get("title"), t.count(" ") + 1, item


def lines():
    for site in ("lw", "ea"):
        for kind in ("posts", "comments"):
            path = os.path.join(RAW, site, kind + ".jsonl.gz")
            if os.path.exists(path):
                for line in gzip.open(path, "rt"):
                    yield site, kind, line


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    n = collections.defaultdict(collections.Counter)
    title, ids = {}, set()
    with multiprocessing.Pool(max(1, min(5, os.cpu_count() // 2))) as pool, gzip.open(os.path.join(OUT, "items.jsonl.gz"), "wt") as f:
        for res in pool.imap(read, lines(), 500):
            if not res or res[3] in ids:
                continue
            site, kind, y, i, name, words, d = res
            ids.add(i)
            if kind == "posts":
                title[i] = name
            c = n[site, kind, y]
            c["items"] += 1; c["words"] += words
            if d:
                d["title"] = d["title"] or title.get(d["post"])
                c["ai"] += 1
                for k in ("tech", "political", "advice"):
                    c[k] += d[k]
                c["tech_and_political"] += d["tech"] and d["political"]
                f.write(json.dumps(d) + "\n")
    cols = ["items", "words", "ai", "tech", "political", "advice", "tech_and_political"]
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "keyword-counts.csv"), "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n"); w.writerow(["forum", "kind", "year"] + cols)
        for k in sorted(n):
            w.writerow(list(k) + [n[k][c] for c in cols])
