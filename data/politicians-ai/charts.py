"""Draw the maps and seat charts for the politicians pages. Called by build.py.

House style: docs/numbers-and-charts.md. One blue, a lighter blue where a second
step is needed, grey for the rest. map-shapes.json holds country outlines from
Natural Earth (public domain, via the world-atlas package).
"""
import json, math, pathlib, re, textwrap
from xml.sax.saxutils import escape

HERE = pathlib.Path(__file__).parent
ROOT = HERE.parent.parent
CSS = (".bg{fill:#fbfbf9}.t{fill:#1b1b1d}.tm{fill:#5f5f66}.g{fill:#dcdcd7}.l{fill:#a9b6ea}.c{fill:#c8611a}.k{fill:none;stroke:#1b1b1d;stroke-width:1.8}.a{fill:#2140c4}.w{fill:#fbfbf9}"
       ".o{fill:#fbfbf9;stroke:#2140c4;stroke-width:2}.r{stroke:#e2e2de;fill:none}.e{stroke:#fbfbf9;stroke-width:.7}"
       ".f{font:13px 'IBM Plex Mono',ui-monospace,SFMono-Regular,Menlo,monospace}.s{font-weight:600}.x{font-size:11px}.big{font-size:17px}.n{font-size:17px}.m{fill:#8a8a90}"
       "@media (prefers-color-scheme:dark){.bg{fill:#0e0e10}.t{fill:#e9e9e6}.tm{fill:#a5a5ad}.g{fill:#34343a}.l{fill:#4a5a9e}.c{fill:#e8894a}.k{stroke:#e9e9e6}.a{fill:#93a6ff}.w{fill:#0e0e10}"
       ".o{fill:#0e0e10;stroke:#93a6ff}.r{stroke:#2c2c31}.e{stroke:#0e0e10}}")
# Countries whose leader or minister has signed the joint call, as of December 2026.
SIGNED = """Norway Finland Armenia Australia Austria Bahrain Canada Costa_Rica Croatia Cyprus Denmark Estonia France Germany
Greece Iceland Ireland Kazakhstan Kenya Latvia Liechtenstein Luxembourg Moldova Monaco Mongolia Netherlands Peru Poland Portugal
Romania Singapore Sierra_Leone Spain South_Africa Switzerland Türkiye United_Arab_Emirates""".split()
SIGNED = {s.replace("_", " ") for s in SIGNED}
ATLAS = {"Turkey": "Türkiye", "Greenland": "Denmark", "Faeroe Is.": "Denmark", "Åland": "Finland"}
STATES = """AK0,0 ME11,0 VT10,1 NH11,1 WA1,2 ID2,2 MT3,2 ND4,2 MN5,2 IL6,2 WI7,2 MI8,2 NY9,2 RI10,2 MA11,2 OR1,3 NV2,3 WY3,3 SD4,3 IA5,3
IN6,3 OH7,3 PA8,3 NJ9,3 CT10,3 CA1,4 UT2,4 CO3,4 NE4,4 MO5,4 KY6,4 WV7,4 VA8,4 MD9,4 DE10,4 AZ2,5 NM3,5 KS4,5 AR5,5 TN6,5 NC7,5 SC8,5
OK4,6 LA5,6 MS6,6 AL7,6 GA8,6 HI1,7 TX4,7 FL9,7""".split()
HOUSE = dict(AL=7, AK=1, AZ=9, AR=4, CA=52, CO=8, CT=5, DE=1, FL=28, GA=14, HI=2, ID=2, IL=17, IN=9, IA=4, KS=4, KY=6, LA=6, ME=2, MD=8,
             MA=9, MI=13, MN=8, MS=4, MO=8, MT=2, NE=3, NV=4, NH=2, NJ=12, NM=3, NY=26, NC=14, ND=1, OH=15, OK=5, OR=6, PA=17, RI=2, SC=7,
             SD=1, TN=9, TX=38, UT=4, VT=1, VA=11, WA=10, WV=2, WI=8, WY=1)

def save(name, h, title, desc, body, logo_y=None):
    logo = re.search(r'<g id="wayintoai".*?</g>', (ROOT / "docs/numbers-and-charts.md").read_text(), re.S).group(0)
    (ROOT / "assets" / name).write_text("\n".join([
        f'<svg xmlns="http://www.w3.org/2000/svg" width="720" height="{h}" viewBox="0 0 720 {h}" role="img">',
        f"<title>{escape(title)}</title>", f"<desc>{escape(desc)}</desc>", f"<style>{CSS}</style>",
        f'<rect class="bg" width="720" height="{h}"/>', *body, logo.replace("translate(X Y)", f"translate(20 {logo_y or h - 28})"), "</svg>"]) + "\n")

def text(x, y, s, cls="t f", anchor="start"):
    return f'<text class="{cls}" x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}">{escape(s)}</text>'

def key(items, x, y):
    out = []
    for cls, label in items:
        out += [f'<rect class="{cls}" x="{x}" y="{y - 10}" width="12" height="12"/>', text(x + 18, y, label, "t f")]
        x += 18 + 8 * len(label) + 26
    return out

def world_map():
    m = json.loads((HERE / "map-shapes.json").read_text())["world"]
    body = []
    for n, d in m["paths"].items():
        body.append(f'<path class="{"a" if ATLAS.get(n, n) in SIGNED else "g"} e" d="{d}"/>')
    for n, (x, y) in m["dots"].items():
        if n in ("Singapore", "Bahrain"):
            body.append(f'<circle class="a" cx="{x}" cy="{y}" r="3.5"/>')
    for n, (x, y) in m["at"].items():
        if n != "Russia" and n not in ("UK", "Japan"):
            body.append(text(x, y + 5, n, "t f", "middle"))
    x, y = m["at"]["UK"]; body.append(text(x - 14, y + 1, "UK", "t f", "end"))
    x, y = m["at"]["Japan"]; body.append(text(x + 10, y + 8, "Japan", "t f"))
    body += key([("a", "Signed (37 countries)"), ("g", "Not signed")], 20, 382)
    assert len(SIGNED) == 37
    save("politicians-ai-joint-call-map-2026-12.svg", 428, "Countries whose leaders signed the joint call for control of frontier AI",
         "Signed: " + ", ".join(sorted(SIGNED)) + ". Not signed include the US, China, the UK, Japan, India and Brazil.", body)

def europe_map():
    m = json.loads((HERE / "map-shapes.json").read_text())["europe"]
    body = [f'<path class="{"a" if ATLAS.get(n, n) in SIGNED else "g"} e" d="{d}"/>' for n, d in m["paths"].items()]
    for n in ("Monaco", "Liechtenstein", "Luxembourg"):
        x, y = m["at"][n]; body.append(f'<circle class="a" cx="{x}" cy="{y}" r="4" stroke="#fbfbf9"/>')
    for n in ("UK", "Italy", "Sweden", "Ukraine"):
        x, y = m["at"][n]; body.append(text(x, y + 4, n, "t f", "middle"))
    for n in ("Norway", "Finland", "France", "Germany", "Spain", "Poland", "Romania", "Türkiye"):
        x, y = m["at"][n]; body.append(text(x, y + 4, n, "w f x" if n in ("Norway", "Finland") else "w f", "middle"))
    body += ['<rect class="bg" x="0" y="530" width="720" height="140"/>'] + key([("a", "Signed"), ("g", "Not signed")], 20, 556)
    save("politicians-ai-europe-joint-call-map-2026-12.svg", 600, "European countries whose leaders signed the joint call",
         "Not signed: the UK, Italy, Sweden, Hungary, Belgium, Czechia, Slovakia, Slovenia, Lithuania, Bulgaria, Malta and others.", body)

def seats(n, cx, cy, r0, r1, rows, dot):
    """Positions for n seats in a half circle, ordered left to right."""
    radii = [r0 + (r1 - r0) * i / (rows - 1) for i in range(rows)]
    per = [round(n * r / sum(radii)) for r in radii]
    per[-1] += n - sum(per)
    pts = [(math.pi * (1 - k / (c - 1)), r) for r, c in zip(radii, per) for k in range(c)]
    return [(cx + r * math.cos(a), cy - r * math.sin(a)) for a, r in sorted(pts, key=lambda p: (-round(p[0], 3), -p[1] if p[0] > math.pi / 2 else p[1]))]

OPPOSED = {"nopause", "norules"}
LIMITS = {"ban", "pause", "rsi", "power", "rules", "treaty", "chips", "datacentres"}

def side(p):
    """Which group a member's seat goes in. Backing a limit outranks also rejecting a pause."""
    got = set(p["got"])
    return "a" if got & {"ban", "pause"} else "l" if got & LIMITS else "c" if got & OPPOSED else "g"

def congress(people):
    """people: all sitting members we hold. Each needs label, url and got; key people also have a role."""
    body, desc, n_side = [], [], {}
    names = {"a": "backs a pause or ban", "l": "backs another limit", "c": "against a pause or binding rules", "g": "no clear position found"}
    for g, name, n, cx, r0, r1, rows, dot in (("senate", "Senate", 100, 145, 48, 122, 5, 5.6), ("house", "House", 435, 492, 78, 206, 10, 4.9)):
        by = {k: sorted((p for p in people if p["group"] == g and side(p) == k), key=lambda p: (not p.get("role"), p["name"].split()[-1])) for k in "alcg"}
        blank = [None] * (n - sum(map(len, by.values())))
        order = [(k, p) for k in "al" for p in by[k]] + [("g", p) for p in blank[:len(blank) // 2] + by["g"] + blank[len(blank) // 2:]] + [("c", p) for p in reversed(by["c"])]
        for (k, p), (x, y) in zip(order, seats(n, cx, 232, r0, r1, rows, dot)):
            c = f'<circle class="{k}" cx="{x:.1f}" cy="{y:.1f}" r="{dot}"/>'
            if p:
                ring = f'<circle class="k" cx="{x:.1f}" cy="{y:.1f}" r="{dot + .6}"/>' if p.get("role") else ""
                tip = f"{p['label']}: {names[k]}" + (f". {p['role']}" if p.get("role") else "")
                c = f'<a href="{escape(p["url"])}" target="_top"><title>{escape(tip)}</title>{c}{ring}</a>'
            body.append(c)
        yes, no = len(by["a"]) + len(by["l"]), len(by["c"])
        n_side[g] = yes, no
        body += [text(cx, 262, name, "t f s", "middle"), text(cx, 281, f"{yes} for limits", "t f", "middle"), text(cx, 298, f"{no} against", "t f", "middle")]
        desc.append(f"{name}: {len(by['a'])} back a pause or ban, {len(by['l'])} more back another limit, {no} are openly against, {n - yes - no} no clear position found")
    for (cls, label), (x, y) in zip([("a", "Backs a pause or ban"), ("l", "Backs another limit"), ("c", "Against a pause or rules"), ("g", "No clear position found")], [(20, 330), (250, 330), (20, 354), (250, 354)]):
        body += [f'<circle class="{cls}" cx="{x + 6}" cy="{y - 5}" r="6"/>', text(x + 20, y, label)]
    body += ['<circle class="g" cx="496" cy="325" r="5"/><circle class="k" cx="496" cy="325" r="6"/>', text(510, 330, "Party or committee leader")]
    save("politicians-ai-us-seats-2026-12.svg", 400, "Seats in the incoming US Congress by position on limits to frontier AI", "; ".join(desc), body)
    return n_side

def states(people):
    c, s = 56, 3
    body, desc, by = [], [], {}
    for p in people:
        by.setdefault(p.get("state"), []).append(p)
    for t in STATES:
        st, (col, row) = t[:2], map(int, t[2:].split(","))
        n, tot = len(by.get(st, [])), HOUSE[st] + 2
        share = n / tot
        op = 0 if not n else .3 if share < .2 else .55 if share < .4 else 1
        x, y = 24 + col * c, 12 + row * c * .86
        w, h = c - s, c * .86 - s
        body.append(f'<rect class="g" x="{x:.1f}" y="{y:.1f}" width="{w}" height="{h:.1f}" opacity=".55"/>' if not n else
                    f'<rect class="bg" x="{x:.1f}" y="{y:.1f}" width="{w}" height="{h:.1f}"/><rect class="a" x="{x:.1f}" y="{y:.1f}" width="{w}" height="{h:.1f}" opacity="{op}"/>')
        cls = "w" if op == 1 else "t"
        body += [text(x + w / 2, y + 19, st, f"{cls} f s", "middle"), text(x + w / 2, y + 36, f"{n}/{tot}", f"{cls if n else 'tm'} f x", "middle")]
        if n: desc.append(f"{st} {n} of {tot}")
    y = 12 + 8 * c * .86 + 24
    x = 24
    for op, label in ((0, "None"), (.3, "Under 20%"), (.55, "20-39%"), (1, "40% or more")):
        body += [f'<rect class="{"a" if op else "g"}" x="{x}" y="{y - 10:.1f}" width="12" height="12" opacity="{op or .55}"/>', text(x + 18, y, label)]
        x += 18 + 8 * len(label) + 26
    assert sum(HOUSE.values()) == 435 and len(STATES) == 50
    save("politicians-ai-us-states-2026-12.svg", int(y + 46), "Members of the incoming Congress who back at least one limit on frontier AI, by state", "; ".join(desc), body)

LADDER = [("ban", "Ban superintelligence"), ("pause", "Pause"), ("rsi", "Limit AI building AI"), ("power", "Power to stop"), ("rules", "Safety rules"),
          ("treaty", "Deal between countries"), ("unspecified", "Concerned, no measure named"), ("against", "Against a pause or new rules")]

def ladder(who):
    """who: list of (label, got) for senior figures; each is placed once: against limits, or at the furthest-reaching thing they back."""
    body, desc, y = [], [], 34
    for a, label in LADDER:
        here = []
        for n, got in who:
            against = OPPOSED & set(got)
            top = "against" if against and not set(got) & LIMITS or "norules" in got else next((k for k, _ in LADDER if k in got), None)
            if top == a:
                here.append((n, got[a] if a in got else min((got[k] for k in against), key=["stated", "reading"].index)))
        if not here:
            continue
        body.append(text(20, y, label, "t f s n"))
        y += 28
        for i in range(0, len(here), 2):
            for k, (n, st) in enumerate(here[i:i + 2]):
                x = 28 + k * 350
                cls = "o" if st == "reading" else "c" if a == "against" else "m" if a == "unspecified" else "a"
                body += [f'<circle class="{cls}" cx="{x}" cy="{y - 5}" r="6"/>', text(x + 15, y, n, "t f n")]
            y += 27
        body.append(f'<path class="r" d="M20 {y - 9}H700"/>')
        y += 21
        desc.append(f"{label}: " + ", ".join(n + (" (our reading)" if s == "reading" else "") for n, s in here))
    y += 2
    body += [f'<circle class="a" cx="28" cy="{y - 5}" r="6"/>', text(43, y, "said or signed it", "tm f"), f'<circle class="o" cx="218" cy="{y - 5}" r="6"/>', text(233, y, "our reading", "tm f")]
    save("politicians-ai-where-leaders-stand-2026-12.svg", y + 46, "Where senior politicians stand on limits to frontier AI", ". ".join(desc), body)

# Shown in the overview chart, in this order: (name in the YAML, label).
SENIOR = [("Bernie Sanders", "Bernie Sanders, US"), ("Abdul El-Sayed", "Abdul El-Sayed, US"), ("Ed Davey", "Ed Davey, UK"), ("German Greens", "German Greens"),
          ("Elizabeth Warren", "Elizabeth Warren, US"), ("Elissa Slotkin", "Elissa Slotkin, US"), ("Maura Healey", "Maura Healey, US"), ("Kamala Harris", "Kamala Harris, US"), ("Giorgia Meloni", "Giorgia Meloni, Italy"),
          ("Ursula von der Leyen", "Ursula von der Leyen, EU"), ("Hakeem Jeffries", "Hakeem Jeffries, US"), ("Cory Booker", "Cory Booker, US"),
          ("Pete Buttigieg", "Pete Buttigieg, US"), ("Andy Burnham", "Andy Burnham, UK"), ("Emmanuel Macron", "Emmanuel Macron, France"), ("Friedrich Merz", "Friedrich Merz, Germany"), ("Pedro Sánchez", "Pedro Sánchez, Spain"),
          ("Mark Carney", "Mark Carney, Canada"), ("Anthony Albanese", "Anthony Albanese, Australia"), ("Lawrence Wong", "Lawrence Wong, Singapore"), ("Cyril Ramaphosa", "Cyril Ramaphosa, South Africa"),
          ("Recep Tayyip Erdoğan", "R. T. Erdoğan, Türkiye"), ("Chuck Schumer", "Chuck Schumer, US"), ("Xi Jinping", "Xi Jinping, China"), ("Takaichi Sanae", "Takaichi Sanae, Japan"),
          ("Donald Trump", "Donald Trump, US"), ("Scott Bessent", "Scott Bessent, US"), ("Mike Johnson", "Mike Johnson, US"), ("Ted Cruz", "Ted Cruz, US"), ("Javier Milei", "Javier Milei, Argentina"), ("Ben Spencer", "Ben Spencer, UK")]

def draw_all(sitting, everyone):
    world_map(); europe_map(); states(sitting)
    got = {p["name"]: p["got"] for p in everyone}
    ladder([(label, got[n]) for n, label in SENIOR])
