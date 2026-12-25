#!/usr/bin/env python3
"""Fetch public LessWrong or EA Forum posts and comments, 2010-2020, through each forum's own API.

Usage: python3 -I fetch.py lw|ea OUTDIR

LessWrong: the GraphQL API documented for agents at https://www.lesswrong.com/api/SKILL.md (robots.txt crawl delay 3 s).
EA Forum: forum-bots.effectivealtruism.org, the forum's own read-only site for bots (robots.txt crawl delay 1 s).
One request at a time, generic client name, resumable. Write OUTDIR outside the repository: the raw text must not be committed.
"""
import gzip, json, os, sys, time, urllib.error, urllib.request

SITE, OUT = sys.argv[1], sys.argv[2]
HOST = {"lw": "https://www.lesswrong.com/graphql", "ea": "https://forum-bots.effectivealtruism.org/graphql"}[SITE]
DELAY = {"lw": 3.0, "ea": 1.5}[SITE]
START, END = "2010-01-01", "2021-01-01"
os.makedirs(OUT, exist_ok=True)
P_FIELDS = "_id title slug postedAt baseScore commentCount pageUrl draft user{displayName slug} contents{html}"
C_FIELDS = "_id postId parentCommentId postedAt baseScore pageUrl deleted user{displayName slug} contents{html}"


def gql(query):
    for attempt in range(6):
        try:
            req = urllib.request.Request(HOST, data=json.dumps({"query": query}).encode(),
                                         headers={"Content-Type": "application/json", "User-Agent": "research-script/1.0"})
            d = json.load(urllib.request.urlopen(req, timeout=90))
            time.sleep(DELAY)
            if d.get("errors") and not d.get("data"):
                raise RuntimeError(str(d["errors"])[:400])
            return d["data"]
        except urllib.error.HTTPError as e:
            body = e.read()[:400]
            if e.code == 400 or e.code == 403:
                sys.exit(f"refused {e.code}: {body}")
            wait = 180 if e.code == 429 else 20 * (attempt + 1)
        except Exception as e:  # timeouts and dropped connections
            body, wait = repr(e), 20 * (attempt + 1)
        print("retry", attempt, body, flush=True)
        time.sleep(wait)
    sys.exit("gave up")


def save(name, rows, seen):
    n = 0
    with gzip.open(os.path.join(OUT, name), "at") as f:
        for r in rows:
            if r and r["_id"] not in seen:
                seen.add(r["_id"]); f.write(json.dumps(r) + "\n"); n += 1
    return n


def load(name):
    p = os.path.join(OUT, name)
    return [json.loads(l) for l in gzip.open(p, "rt")] if os.path.exists(p) else []


def by_cursor(name, build, limit):
    """Walk forward in time: each page starts at the date of the last item of the page before."""
    old = load(name)
    seen = {r["_id"] for r in old}
    cur = max((r["postedAt"] for r in old), default=START)
    while True:
        rows = gql(build(cur, limit))["r"]["results"]
        n = save(name, rows, seen)
        last = max((r["postedAt"] for r in rows if r), default=cur)
        print(name, cur[:16], len(rows), n, len(seen), flush=True)
        if n == 0 and len(rows) < limit:  # pages can be short in the middle, because the server filters some items out
            return
        if last == cur:
            sys.exit(f"stuck at {cur}")
        cur = last


if SITE == "lw":
    by_cursor("posts.jsonl.gz", lambda a, n: '{r:posts(selector:{default:{after:"%s",before:"%s",sortedBy:"old"}},limit:%d){results{%s}}}' % (a, END, n, P_FIELDS), 200)
    by_cursor("comments.jsonl.gz", lambda a, n: '{r:comments(selector:{allRecentComments:{after:"%s",before:"%s",sortBy:"old"}},limit:%d){results{%s}}}' % (a, END, n, C_FIELDS), 1200)
else:
    by_cursor("posts.jsonl.gz", lambda a, n: '{r:posts(input:{terms:{view:"old",after:"%s",before:"%s",limit:%d}}){results{%s}}}' % (a, END, n, P_FIELDS), 200)
    posts = [p for p in load("posts.jsonl.gz") if p["commentCount"]]
    have = load("comments.jsonl.gz")
    seen, done = {c["_id"] for c in have}, {c["postId"] for c in have}
    todo = [p["_id"] for p in posts if p["_id"] not in done]
    for i in range(0, len(todo), 15):
        q = "{" + " ".join('c%d:comments(input:{terms:{view:"postCommentsOld",postId:"%s",limit:1000}}){results{%s}}' % (j, pid, C_FIELDS)
                           for j, pid in enumerate(todo[i:i + 15])) + "}"
        d = gql(q)
        rows = [c for v in d.values() if v for c in v["results"]]
        print("comments", i, len(todo), save("comments.jsonl.gz", rows, seen), len(seen), flush=True)
print("DONE", flush=True)
