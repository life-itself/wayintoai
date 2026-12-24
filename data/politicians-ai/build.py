"""Build the US politics pages from the YAML files in this folder.

Usage: python3 data/politicians-ai/build.py
For the US: writes ref/politicians-ai-us-evidence.md, fills the {{placeholders}}
in us-page.md to make ref/politicians-ai-us.md, and draws the chart in assets/.
For Europe and the rest of the world: makes one page each, with the evidence
below the table. Edit the YAML or the *-page.md templates, never the output. To check quotes against
their sources first, run check.py.
"""
import collections, pathlib, re, datetime
import yaml
import charts

HERE = pathlib.Path(__file__).parent
ROOT = HERE.parent.parent
ASKS = collections.OrderedDict([
    ("ban", ("Ban", "Ban superintelligence")),
    ("pause", ("Pause", "Pause frontier AI")),
    ("rsi", ("AI building AI", "Limit AI building AI")),
    ("power", ("Power to stop", "Power to stop a model")),
    ("rules", ("Safety rules", "Safety rules")),
    ("treaty", ("Deal between countries", "Deal between countries")),
    ("chips", ("Chips", "Chip controls")),
    ("datacentres", ("Data centres", "Data centre pause")),
])
OTHER = {"unspecified": "Wants action, measure not named", "opposes": "Opposes or resists limits"}
CHART = "politicians-ai-us-asks-2026-12.svg"
load = lambda f: yaml.safe_load((HERE / f).read_text()) if (HERE / f).exists() else []
TITLE = {"senate": "Sen.", "house": "Rep."}

def day(d):
    if isinstance(d, datetime.date):
        return f"{d.day} {d.strftime('%b %Y')}"
    return datetime.date.fromisoformat(f"{d}-01").strftime("%b %Y")

def slug(s):
    return re.sub(r" ", "-", re.sub(r"[^\w\- ]", "", s.lower()))

def heading(p):
    seat = "-".join(x for x in (p.get("party"), p.get("state")) if x)
    who = " ".join(x for x in (TITLE.get(p["group"]), p["name"]) if x)
    if p.get("leaving"):
        seat += ", leaving"
    if p.get("elect"):
        who = who.replace("Sen.", "Senator-elect").replace("Rep.", "Representative-elect")
    return f"{who} ({seat})" if seat else who

def collect(p, bills):
    """Return {ask: 'stated' | 'reading'} from bills and statements."""
    got = {}
    for b in bills:
        for a in b["asks"]:
            got[a] = "stated"
    for e in p.get("entries", []):
        soft = set(e.get("read_asks", e["asks"])) if e.get("reading") else set()
        for a in e["asks"]:
            if a in soft:
                got.setdefault(a, "reading")
            else:
                got[a] = "stated"
    if set(got) & set(ASKS):
        got.pop("unspecified", None)
    return got

def order(p):
    keys = list(ASKS)
    ranks = [keys.index(a) for a in p["got"] if a in ASKS]
    return (min(ranks) if ranks else 99, -len(ranks), p["name"].split()[-1])

def grid(people):
    out = ["| Who | " + " | ".join(s for s, _ in ASKS.values()) + " |", "|---|" + ":-:|" * len(ASKS)]
    for p in sorted(people, key=order):
        cells = [{"stated": "●", "reading": "○"}.get(p["got"].get(a), "") for a in ASKS]
        name = heading(p).replace("Rep. ", "").replace("Sen. ", "")
        out.append(f"| [{name}](/ref/politicians-ai-us-evidence#{slug(heading(p))}) | " + " | ".join(cells) + " |")
    return "\n".join(out)

def evidence(p, region=False):
    got = [n + (" (our reading)" if p["got"][a] == "reading" else "") for a, (_, n) in ASKS.items() if a in p["got"]]
    got += [v for k, v in OTHER.items() if k in p["got"]]
    out = [f"### {p['name']} ({p['country']})" if region else f"### {heading(p)}", ""]
    if p.get("office"):
        out += [f"{p['office']}.", ""]
    out += [f"**{'; '.join(got)}**", ""]
    for e in sorted(p.get("entries", []), key=lambda e: str(e["date"]), reverse=True):
        quote = f": \"{e['quote']}\"" if e.get("quote") else ""
        via = f" (transcript by {e['via']})" if e.get("via") else ""
        extra = f"\n  - *Our reading:* {e['reading']}" if e.get("reading") else f"\n  - {e['note']}" if e.get("note") else ""
        out.append(f"- {day(e['date'])}, [{e['where']}]({e['url']}){via}{quote}{extra}")
    for b, role, when in p["bills"]:
        when = datetime.date.fromisoformat(str(when))
        out.append(f"- {day(when)}, {role} the [{b['title']}]({b['url']}) ({b['id']})")
    return "\n".join(out) + "\n"

def region(key, slugname):
    """Build ref/<slugname>.md from <key>.yaml and <key>-page.md."""
    if not (HERE / f"{key}-page.md").exists():
        return []
    joint, people = load("joint.yaml"), load(f"{key}.yaml")
    for p in people:
        p.update(bills=[], group=p.get("group", "region"), entries=[{**joint[e["joint"]], **e} if "joint" in e else e for e in p["entries"]])
        p["got"] = collect(p, [])
    head = lambda p: f"{p['name']} ({p['country']})"
    used = [a for a in ASKS if any(a in p["got"] for p in people)]
    rows = ["| Who | " + " | ".join(ASKS[a][0] for a in used) + " |", "|---|" + ":-:|" * len(used)]
    for p in sorted((p for p in people if set(p["got"]) & set(ASKS)), key=lambda p: (order(p)[:2], p["country"], p["name"])):
        cells = [{"stated": "●", "reading": "○"}.get(p["got"].get(a), "") for a in used]
        rows.append(f"| [{p['name']}](/ref/{slugname}#{slug(head(p))}), {p['country']} | " + " | ".join(cells) + " |")
    lst = lambda k: ", ".join(f"[{p['name']}](/ref/{slugname}#{slug(head(p))}) ({p['country']})" for p in people if k in p["got"])
    body = []
    for c in sorted({p["country"] for p in people}):
        body += [f"### {c}", ""] + [evidence(p, region=True).replace("### ", "#### ", 1) for p in people if p["country"] == c]
    ctx = {"grid": "\n".join(rows), "opposes": lst("opposes"), "vague": lst("unspecified"), "evidence": "\n".join(body)}
    text = (HERE / f"{key}-page.md").read_text()
    (ROOT / f"ref/{slugname}.md").write_text(re.sub(r"\{\{(\w+)\}\}", lambda m: ctx[m.group(1)], text))
    print(key, len(people), collections.Counter(a for p in people for a in p["got"]))
    return people

def chart(counts):
    logo = re.search(r'<g id="wayintoai".*?</g>', (ROOT / "docs/numbers-and-charts.md").read_text(), re.S).group(0)
    rows = sorted(counts.items(), key=lambda kv: -kv[1][0])
    x0, row, top = 250, 36, 12
    h = top + row * len(rows) + 40
    scale = 330 / max(t for _, (t, _) in rows)
    desc = "; ".join(f"{ASKS[a][1]} {t}, of whom {r} Republican" for a, (t, r) in rows)
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="720" height="{h}" viewBox="0 0 720 {h}" role="img">',
         "<title>Members of Congress supporting each kind of limit on frontier AI</title>", f"<desc>{desc}</desc>",
         "<style>.bg{fill:#fbfbf9}.t{fill:#1b1b1d}.tm{fill:#5f5f66}.b{fill:#c4c4bf}.a{fill:#2140c4}.f{font:13px 'IBM Plex Mono',ui-monospace,SFMono-Regular,Menlo,monospace}.s{font-weight:600}"
         "@media (prefers-color-scheme:dark){.bg{fill:#0e0e10}.t{fill:#e9e9e6}.tm{fill:#a5a5ad}.b{fill:#4a4a50}.a{fill:#93a6ff}}</style>",
         f'<rect class="bg" width="720" height="{h}"/>']
    for i, (a, (t, r)) in enumerate(rows):
        y = top + i * row
        s.append(f'<text class="t f{" s" if i == 0 else ""}" x="{x0 - 12}" y="{y + 20}" text-anchor="end">{ASKS[a][1]}</text>')
        s.append(f'<rect class="{"a" if i == 0 else "b"}" x="{x0}" y="{y + 5}" width="{t * scale:.1f}" height="22"/>')
        s.append(f'<text class="t f{" s" if i == 0 else ""}" x="{x0 + t * scale + 8:.1f}" y="{y + 20}">{t}<tspan class="tm" font-weight="400"> ({r} R)</tspan></text>')
    s += [logo.replace("translate(X Y)", f"translate(20 {h - 28})"), "</svg>"]
    (ROOT / "assets" / CHART).write_text("\n".join(s) + "\n")

def main():
    bills, people = load("us-bills.yaml"), {}
    for p in load("us-congress.yaml") + load("us-states.yaml"):
        p["bills"] = []
        people[p["name"]] = p
    for b in bills:
        for s in b["sponsors"]:
            p = people.setdefault(s["name"], dict(name=s["name"], party=s["party"], state=s["state"], group=s["group"], bills=[], entries=[]))
            if s.get("leaving"):
                p["leaving"] = True
            p["bills"].append((b, s["role"], s["date"]))
    for p in people.values():
        p["got"] = collect(p, [b for b, _, _ in p["bills"]])
    byg = lambda g, asks=None: [p for p in people.values() if p["group"] == g and (asks is None or set(p["got"]) & asks)]
    A = set(ASKS)
    sitting = [p for p in byg("senate", A) + byg("house", A) if not p.get("leaving")]
    counts = {a: (sum(a in p["got"] for p in sitting), sum(a in p["got"] and p["party"] == "R" for p in sitting)) for a in ASKS}
    chart(counts)
    names = lambda ps: ", ".join(f"[{heading(p)}](/ref/politicians-ai-us-evidence#{slug(heading(p))})" for p in sorted(ps, key=lambda p: p["name"].split()[-1]))
    vague = [p for p in byg("senate") + byg("house") if "unspecified" in p["got"]]
    ctx = {
        "chart": CHART, "senate_grid": grid(byg("senate", A)), "house_grid": grid(byg("house", A)),
        "governor_grid": grid(byg("governor", A)), "national_grid": grid(byg("national", A)), "vague": names(vague),
        "bill_table": "\n".join(["| Bill | What it would do | Sponsors |", "|---|---|---|"] + [f"| [{b['title']}]({b['url']}) ({b['id']}, {day(b['date'])}) | {b['does']} | {b['line']} |" for b in bills]),
        "count_table": "\n".join(["| What they support | Members of Congress | Republicans |", "|---|---|---|"] + [f"| {'**' if i == 0 else ''}{ASKS[a][1]}{'**' if i == 0 else ''} | {'**' if i == 0 else ''}{t}{'**' if i == 0 else ''} | {r} |" for i, (a, (t, r)) in enumerate(sorted(counts.items(), key=lambda kv: -kv[1][0]))]),
        "n_sitting": len(sitting), "n_senate": sum(p["group"] == "senate" for p in sitting), "n_house": sum(p["group"] == "house" for p in sitting), "n_vague": len(vague),
    }
    for a, (t, r) in counts.items():
        ctx["n_" + a], ctx["r_" + a] = t, r
    fill = lambda t: re.sub(r"\{\{(\w+)\}\}", lambda m: str(ctx[m.group(1)]), t)
    (ROOT / "ref/politicians-ai-us.md").write_text(fill((HERE / "us-page.md").read_text()))
    sections = [("senate", "Senate"), ("house", "House of Representatives"), ("whitehouse", "White House"), ("governor", "Governors"), ("national", "National figures out of office"), ("ag", "Attorneys general"), ("state", "State legislators"), ("mayor", "Mayors")]
    body = [fill((HERE / "us-evidence-intro.md").read_text())]
    for g, t in sections:
        ps = sorted(byg(g), key=lambda p: p["name"].split()[-1]) if g != "whitehouse" else byg(g)
        body += [f"## {t}", ""] + [evidence(p) for p in ps]
    (ROOT / "ref/politicians-ai-us-evidence.md").write_text("\n".join(body))
    print({k: v for k, v in ctx.items() if isinstance(v, int)})
    return sitting, list(people.values())

if __name__ == "__main__":
    sitting, everyone = main()
    everyone += region("europe", "politicians-ai-europe") + region("world", "politicians-ai-world")
    charts.draw_all(sitting, everyone)
