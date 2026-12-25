#!/usr/bin/env python3
"""Open Philanthropy grants on AI, 2015-2020, coded by type.

Usage: python3 -I funding.py SQLDIR   -> writes funding-grants.csv and funding-by-year.csv next to this script

Source: Vipul Naik's Donations List Website (CC0), https://github.com/vipulnaik/donations, files
open-phil-ai-safety-grants.sql, open-phil-other-gcr-and-security-grants.sql and open-phil-other-grants.sql in
sql/donations/private-foundations/open-philanthropy/. Put those three files in SQLDIR.
"""
import collections, csv, glob, os, re, sys
def parse(s):
    """yield (columns, row values) for every INSERT tuple; handles '' quotes and /* */ comments"""
    i=0
    while True:
        m=re.compile(r'insert into donations\s*\((.*?)\)\s*values',re.S|re.I).search(s,i)
        if not m: return
        cols=[c.strip() for c in m.group(1).split(',')]; i=m.end(); row=None; cur=''; isq=False
        while i<len(s):
            c=s[i]
            if c=="'":
                j=i+1; b=[]
                while True:
                    if s[j]=="'":
                        if s[j+1]=="'": b.append("'"); j+=2; continue
                        break
                    if s[j]=='\\': b.append(s[j+1]); j+=2; continue
                    b.append(s[j]); j+=1
                cur=''.join(b); isq=True; i=j+1; continue
            if s.startswith('/*',i): i=s.index('*/',i)+2; continue
            if s.startswith('--',i) : i=s.index('\n',i); continue
            if c=='(' and row is None: row=[]; cur=''; isq=False
            elif c==',' and row is not None: row.append(cur if isq else (None if cur.strip().upper()=='NULL' else cur.strip())); cur=''; isq=False
            elif c==')' and row is not None:
                row.append(cur if isq else (None if cur.strip().upper()=='NULL' else cur.strip())); yield cols,row; row=None; cur=''; isq=False
            elif c==';' and row is None: i+=1; break
            elif not isq: cur+=c
            i+=1


# Codes by grantee (see codebook.md). LAB is OpenAI only: general support for an AI company, not a research grant.
CODE = {
    "TECHNICAL": ["Machine Intelligence Research Institute", "Center for Human-Compatible AI", "Stanford University", "Berkeley Existential Risk Initiative",
                  "Mila", "University of California, Berkeley", "AI Scholarships", "Open Phil AI Fellowship", "Ought", "GoalsRL",
                  "Daniel Kang|Jacob Steinhardt|Yi Sun|Alex Zhai", "RAND Corporation", "Johns Hopkins University", "Andrew Lohn",
                  "International Conference on Learning Representations", "Smitha Milli", "University of Toronto"],
    "POLICY": ["UCLA School of Law", "Yale University", "University of Oxford", "Center for a New American Security", "The Wilson Center",
               "Center for Security and Emerging Technology", "WestExec", "Study and Training Related to AI Policy Careers", "World Economic Forum",
               "Centre for the Governance of AI", "Center for Strategic and International Studies", "Center for International Security and Cooperation",
               "Rice, Hadley, Gates & Manuel LLC", "Electronic Frontier Foundation"],
    "LAB": ["OpenAI"],
    "OTHER": ["George Mason University", "AI Impacts", "Distill", "Press Shop", "Massachusetts Institute of Technology", "Future of Humanity Institute"],
}
BY_DONEE = {d: c for c, ds in CODE.items() for d in ds}
NOTE = {
    "Future of Humanity Institute": "Mixed: AI, biosecurity and macrostrategy; includes AI governance work",
    "Electronic Frontier Foundation": "AI scenarios and social impacts",
    "George Mason University": "Robin Hanson, future AI scenarios",
    "Center for Security and Emerging Technology": "Policy analysis and advice on emerging technology, with AI first",
    "Press Shop": "Publicity for Stuart Russell's book Human Compatible",
}
FLI = {"1186000": ("TECHNICAL", "FLI's 2015 research grants round, mostly technical"),
       "250000": ("OTHER", "General support; main use an AI safety research grants round"),
       "2016-03": ("OTHER", "General support: news, nuclear weapons campaign, AI safety conference"),
       "2017-05": ("OTHER", "General support; main use an AI safety research grants round"),
       "2019-10": ("OTHER", "General support")}
here = os.path.dirname(os.path.abspath(__file__))
rows = []
for f in sorted(glob.glob(os.path.join(sys.argv[1], "*.sql"))):
    for c, r in parse(open(f).read()):
        assert len(c) == len(r), (f, r[:3])
        d = dict(zip(c, r))
        ai_file = "ai-safety" in f
        if d["donation_date"] >= "2021" or not (ai_file or d["donee"] in ("Future of Life Institute", "Center for a New American Security", "Center for Security and Emerging Technology", "Future of Humanity Institute")):
            continue
        blob = " ".join(str(v) for v in d.values())
        if not ai_file and d["donee"] != "Future of Life Institute" and not re.search(r"\bAI\b|artificial intelligence", blob):
            continue
        ym = d["donation_date"][:7]
        if d["donee"] == "Future of Life Institute":
            code, note = FLI.get(d["amount"]) or FLI[ym]
        else:
            code, note = BY_DONEE[d["donee"]], NOTE.get(d["donee"], "")
        rows.append([ym, d["donee"], round(float(d["amount"])), code, note, d["url"]])
rows.sort()
with open(os.path.join(here, "funding-grants.csv"), "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n"); w.writerow(["month", "grantee", "usd", "code", "note", "source"]); w.writerows(rows)
codes = ["TECHNICAL", "POLICY", "POLITICAL", "LAB", "OTHER"]
t = collections.defaultdict(lambda: collections.Counter())
for r in rows:
    t[r[0][:4]][r[3]] += r[2]; t["total"][r[3]] += r[2]
with open(os.path.join(here, "funding-by-year.csv"), "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n"); w.writerow(["year"] + [c.lower() for c in codes] + ["all"])
    for y in sorted(t):
        w.writerow([y] + [t[y][c] for c in codes] + [sum(t[y].values())])
print(len(rows), "grants"); print(open(os.path.join(here, "funding-by-year.csv")).read())
