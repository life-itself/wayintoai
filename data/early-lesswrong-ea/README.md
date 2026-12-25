---
title: "Data: AI politics and alignment on LessWrong and the EA Forum, 2010–2020"
publish: false
---

Scripts and small tables behind [the findings note](../../drafts/early-ea-lesswrong-ai-politics-findings.md). The raw posts and comments are not here and should not be committed: this repository is public. A private copy, with every coding decision, is in Rufus's Life Itself Google Drive, in `My Drive/Way Into AI - research data/2026-12 LessWrong and EA Forum 2010-2020`. Start with its `README.md`.

| File | What it is |
|---|---|
| `codebook.md` | Search terms and coding rules, written before counting, with later changes listed |
| `fetch.py` | Downloads public posts and comments through each forum's own API, slowly and one request at a time |
| `match.py` | Finds AI items and keyword matches; writes `keyword-counts.csv` |
| `sample.py` | Makes the reading packs and random check samples |
| `tables.py` | Turns the reading results into the coded tables below |
| `funding.py` | Builds the Open Philanthropy tables from the Donations List Website data |
| `keyword-counts.csv` | Items, words and keyword matches by forum, kind and year |
| `coded-counts.csv` | Topic and stance of every political candidate, by forum, kind and year |
| `reasons.csv` | Reasons given, by forum and stance |
| `political-items.csv` | Links to every item coded as political action, with its codes. The codes are a machine's reading, not the author's own label |
| `checks.csv` | Error rates from the hand checks |
| `funding-grants.csv`, `funding-by-year.csv` | Open Philanthropy's AI grants to the end of 2020 |

To repeat it: run `fetch.py lw` and `fetch.py ea` into a folder outside the repository (over an hour, because the forums ask for slow crawling), then `match.py`, `sample.py`, read and code the packs, then `tables.py`.
