"""Check that every quote in the data files still appears at its source.

Usage: python3 data/politicians-ai/check.py [file.yaml ...]
Prints OK, MISSING (quote not in the page text) or the fetch error. X posts are
read through publish.twitter.com, which shortens long posts.
"""
import html, json, re, subprocess, sys, tempfile, urllib.parse, pathlib
from concurrent.futures import ThreadPoolExecutor
import yaml

HERE = pathlib.Path(__file__).parent

def norm(s):
    s = html.unescape(s)
    s = re.sub(r"[‘’‛]", "'", s); s = re.sub(r"[“”]", '"', s)
    s = re.sub(r"[–—−]", "-", s)
    return re.sub(r"[\W_]+", " ", s.lower()).strip()

def fetch(url):
    x = re.match(r"https://(x|twitter)\.com/", url)
    u = "https://publish.twitter.com/oembed?omit_script=1&url=" + urllib.parse.quote(url, safe="") if x else url
    with tempfile.NamedTemporaryFile() as f:
        r = subprocess.run(["curl", "-sSL", "-m", "35", "-A", "Mozilla/5.0", "-o", f.name, "-w", "%{http_code}", u], capture_output=True, text=True)
        if r.stdout != "200":
            return None, r.stdout or r.stderr[:80]
        raw = pathlib.Path(f.name).read_bytes()
        if raw[:4] == b"%PDF":
            return "\n".join(subprocess.run(["pdftotext", *mode, f.name, "-"], capture_output=True, text=True).stdout for mode in ([], ["-layout"])), "pdf"
    t = raw.decode("utf-8", "ignore")
    if x:
        t = json.loads(t)["html"]
    t = t.replace("\\u2019", "'").replace("\\u2014", "-").replace('\\"', '"')
    return re.sub(r"<[^>]+>", " ", t), "ok"

def main():
    files = [pathlib.Path(a) for a in sys.argv[1:]] or [HERE / f for f in ("us-states.yaml", "us-congress.yaml", "europe.yaml", "world.yaml")]
    joint = yaml.safe_load((HERE / "joint.yaml").read_text())
    rows = [(p["name"], e) for f in files if f.exists() for p in yaml.safe_load(f.read_text()) for e in p.get("entries", []) if "joint" not in e]
    rows += [("Joint statement", e) for e in joint.values()]
    src = lambda e: e.get("check", e["url"])
    urls = sorted({src(e) for _, e in rows})
    with ThreadPoolExecutor(8) as ex:
        pages = dict(zip(urls, ex.map(fetch, urls)))
    bad = 0
    for name, e in rows:
        text, status = pages[src(e)]
        if text is None:
            res = "FETCH " + status
        elif not e.get("quote"):
            res = "NO QUOTE"
        else:
            page = norm(text)
            parts = [norm(q) for q in re.split(r"\[[^\]]*\]|…|\.\.\.", e.get("original", e["quote"]))]
            res = "OK" if all(q in page for q in parts if q) else "MISSING"
        if res != "OK":
            bad += 1
            print(f"{res:12} {name}: {(e.get('quote') or '')[:70]} | {e['url']}")
    print(f"{len(rows) - bad} of {len(rows)} quotes found at their source")

main()
