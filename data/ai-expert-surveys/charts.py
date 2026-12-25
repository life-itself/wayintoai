"""Draw the expert v public survey charts. Run: python3 data/ai-expert-surveys/charts.py

House style: docs/numbers-and-charts.md. Figures are typed in from the original sources:
- LEAP Wave 8 (Forecasting Research Institute, fielded 20 Apr - 11 May 2026): https://leap.forecastingresearch.org/reports/wave8
- LEAP Wave 12 (fielded 25 Aug - 15 Sep 2026): https://leap.forecastingresearch.org/reports/wave12
- Pew Research Center topline (public 12-18 Aug 2024, experts 14 Aug - 31 Oct 2024):
  https://www.pewresearch.org/wp-content/uploads/sites/20/2025/03/pi_2025.04.03_us-public-and-ai-experts_topline.pdf
"""
import pathlib, re
from xml.sax.saxutils import escape

ROOT = pathlib.Path(__file__).parent.parent.parent
CSS = (".bg{fill:#fbfbf9}.t{fill:#1b1b1d}.tm{fill:#5f5f66}.g{fill:#dcdcd7}.d{fill:#8a8a90}.a{fill:#2140c4}.w{fill:#fbfbf9}"
       ".f{font:14px 'IBM Plex Mono',ui-monospace,SFMono-Regular,Menlo,monospace}.s{font-weight:600}.x{font-size:12px}"
       "@media (prefers-color-scheme:dark){.bg{fill:#0e0e10}.t{fill:#e9e9e6}.tm{fill:#a5a5ad}.g{fill:#34343a}.d{fill:#77777f}.a{fill:#93a6ff}.w{fill:#0e0e10}}")
X, W = 210, 490  # left edge and width of the 0-100% scale

def text(x, y, s, cls="t f", anchor="start"):
    return f'<text class="{cls}" x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}">{escape(s)}</text>'

def save(name, h, title, desc, body):
    logo = re.search(r'<g id="wayintoai".*?</g>', (ROOT / "docs/numbers-and-charts.md").read_text(), re.S).group(0)
    (ROOT / "assets" / name).write_text("\n".join([
        f'<svg xmlns="http://www.w3.org/2000/svg" width="720" height="{h}" viewBox="0 0 720 {h}" role="img">',
        f"<title>{escape(title)}</title>", f"<desc>{escape(desc)}</desc>", f"<style>{CSS}</style>",
        f'<rect class="bg" width="720" height="{h}"/>', *body, logo.replace("translate(X Y)", f"translate(20 {h - 28})"), "</svg>"]) + "\n")

def stacked(name, title, labels, rows):
    """rows: (group, sample, [negative, middle, positive]). Drawn to the shares given; labels are rounded."""
    body, x = [], 20
    for cls, label in zip("dga", labels):
        body += [f'<rect class="{cls}" x="{x}" y="14" width="12" height="12"/>', text(x + 18, 25, label)]
        x += 18 + 8.5 * len(label) + 22
    y = 46
    for group, n, shares in rows:
        body += [text(20, y + 16, group, "t f s"), text(20, y + 32, n, "tm f x")]
        x, total = X, sum(shares)
        for cls, share, ink in zip("dga", shares, "wtw"):
            w = W * share / total
            body += [f'<rect class="{cls}" x="{x:.1f}" y="{y}" width="{w - 2:.1f}" height="38"/>',
                     text(x + w / 2 - 1, y + 24, f"{int(share + .5)}%", f"{ink} f s", "middle")]
            x += w
        y += 54
    desc = "; ".join(f"{g}: " + ", ".join(f"{l} {s}%" for l, s in zip(labels, sh)) for g, _, sh in rows)
    save(name, y + 34, title, desc, body)

def grouped(name, title, sections):
    body, y, desc = [], 28, []
    for head, rows in sections:
        body.append(text(20, y, head, "t f s")); y += 14
        for group, share, cls in rows:
            w = W * share / 100
            body += [text(20, y + 18, group), f'<rect class="{cls}" x="{X}" y="{y}" width="{w:.1f}" height="26"/>',
                     text(X + w + 8, y + 18, f"{share}%", "t f s")]
            y += 33
        desc.append(f"{head}: " + ", ".join(f"{g} {s}%" for g, s, _ in rows)); y += 26
    save(name, y + 14, title, "; ".join(desc), body)

stacked("ai-impact-experts-public-leap-2026-12.svg", "Expected impact of AI on the US over the next 20 years, by group",
        ["Negative", "Equally both", "Positive"],
        [("Superforecasters", "n=52", [11, 19, 69.8]), ("Experts", "n=205", [17, 25.5, 57.5]), ("Public", "n=601", [30, 28, 42])])
stacked("ai-concern-experts-public-pew-2026-12.svg", "How the increased use of AI in daily life makes people feel, by group",
        ["More concerned", "Equally both", "More excited"],
        [("AI experts", "n=1,013", [15, 38, 47]), ("US adults", "n=5,410", [51, 38, 11])])
grouped("ai-slowdown-support-leap-2026-12.svg", "Share saying an AI capability slowdown should be implemented, by group",
        [("Slowdown agreed by the US and China", [("AI risk experts", 87, "a"), ("Public", 76, "g"), ("Superforecasters", 65, "g"), ("Experts", 57, "g")]),
         ("Slowdown in the US alone", [("Public", 65, "g"), ("AI risk experts", 60, "a"), ("Superforecasters", 35, "g"), ("Experts", 33, "g")])])
