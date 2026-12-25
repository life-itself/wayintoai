"""Build ref/politicians-ai-congress.html, the interactive chart of Congress.

Called by build.py. The page is one self-contained file: explorer.html with every
member's data put in. Flowershow serves .html files exactly as they are.
"""
import datetime, json, pathlib, re
import charts

HERE = pathlib.Path(__file__).parent
STATES = "AL Alabama,AK Alaska,AZ Arizona,AR Arkansas,CA California,CO Colorado,CT Connecticut,DE Delaware,FL Florida,GA Georgia,HI Hawaii,ID Idaho,IL Illinois,IN Indiana,IA Iowa,KS Kansas,KY Kentucky,LA Louisiana,ME Maine,MD Maryland,MA Massachusetts,MI Michigan,MN Minnesota,MS Mississippi,MO Missouri,MT Montana,NE Nebraska,NV Nevada,NH New Hampshire,NJ New Jersey,NM New Mexico,NY New York,NC North Carolina,ND North Dakota,OH Ohio,OK Oklahoma,OR Oregon,PA Pennsylvania,RI Rhode Island,SC South Carolina,SD South Dakota,TN Tennessee,TX Texas,UT Utah,VT Vermont,VA Virginia,WA Washington,WV West Virginia,WI Wisconsin,WY Wyoming"
plain = lambda s: re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", s)

def build(roster, members, asks, opp, day, checked):
    """roster: every seat. members: people we hold data on, as passed to charts.congress."""
    held = {(p["name"], p["group"]): p for p in members}
    out = []
    for r in roster:
        p = held.pop((r["name"], r["group"]), None)
        m = dict(n=r["name"], p=r["party"], s=r["state"], g=r["group"], k=charts.side(p) if p else "g")
        if r.get("district"): m["d"] = str(r["district"])
        if r.get("vacant"): m["v"] = r["vacant"]
        if p:
            assert (p["party"], p["state"]) == (r["party"], r["state"]), p["name"]
            if p.get("role"): m["r"] = p["role"]
            if p.get("office"): m["o"] = plain(p["office"])
            tags = [(a, asks[a][1]) for a in asks if a in p["got"]] + [(a, opp[a]) for a in opp if a in p["got"]]
            if "unspecified" in p["got"]: tags.append(("unspecified", "Wants some action, measure not named"))
            if tags: m["t"] = [[a, label, p["got"][a] == "reading"] for a, label in tags]
            q = [dict({k: plain(e[k]) for k in ("quote", "where", "url", "note", "reading") if e.get(k)}, date=day(e["date"])) for e in sorted(p.get("entries", []), key=lambda e: str(e["date"]), reverse=True)]
            if q: m["q"] = q
            b = [dict(title=b["title"], url=b["url"], role=role, does=plain(b["does"]), date=day(datetime.date.fromisoformat(str(when)))) for b, role, when in p.get("bills", [])]
            if b: m["b"] = b
            if q or b: m["u"] = p["url"]
        out.append(m)
    assert not held, f"not in us-members.yaml: {sorted(held)}"
    assert len(out) == 535
    ch = []
    for key, name, n, r0, r1, rows, dot in (("senate", "Senate", 100, 48, 122, 5, 5.6), ("house", "House", 435, 78, 206, 10, 4.9)):
        cx, cy = r1 + 12, r1 + 12
        ch.append(dict(key=key, name=name, r=dot, cx=cx, cy=cy, r0=r0, r1=r1, w=2 * cx, h=cy + 12, pts=[[round(x, 1), round(y, 1)] for x, y in charts.seats(n, cx, cy, r0, r1, rows, dot)]))
    data = dict(members=out, chambers=ch, states=dict(s.split(" ", 1) for s in STATES.split(",")), asks=[[a, v[1]] for a, v in asks.items()], opp=list(opp.items()))
    html = (HERE / "explorer.html").read_text().replace("__DATE__", checked).replace("__DATA__", json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/"))
    (HERE.parent.parent / "ref/politicians-ai-congress.html").write_text(html)
    return {g: tuple(sum(m["g"] == g and m["k"] in k for m in out) for k in ("al", "c")) for g in ("senate", "house")}
