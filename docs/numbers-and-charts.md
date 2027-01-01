# Paragraphs, numbers and charts

House rules for every page we publish (posts, refs, weekly issues) and for the
email. Voice lives in [brand.md](brand.md); this is about making dense material
readable, especially on a phone.

## Paragraphs

- At most about 60 words or four sentences.
- Break where the thought turns: from what happened to the caveat, or from the
  facts to our take ("We think…").
- A bold lead sentence plus one long block is still a wall. Split it.

## Numbers: table first

Three or more comparable figures (scores, prices, speeds, counts) go in a small
Markdown table, not a sentence. Two figures stay in prose.

```markdown
| Terminal-Bench 4.0 | Score |
|---|---|
| **Claude Opus 5.5** | **66.4%** |
| GPT-6 Astra | 57.9% |
| Claude Opus 5 | 52.3% |

*Vendor figures; GPT-6 Astra as reported by OpenAI.*
```

- One measure per table: first header is the measure, second the unit.
- At most five rows (eight in a ref), best first.
- The subject of the story in **bold** (label and value).
- A one-line italic source caption straight after the table. Say whose
  figures they are.
- Wider tables (several measures) are fine in refs; keep them out of the
  weekly.

In the email, a two-column table whose values are all percentages renders as a
bar chart (0–100% scale, bold row in blue). Other tables render as hairline
rows. The table is always the source of truth.

## Charts: small, where they earn it

Aim for a small chart when a picture shows the point faster than the table:

- **Bars:** 3–8 items on one measure (benchmarks, prices, adoption).
- **Line:** one measure over time, four or more points (scores by release,
  cost per token by month).
- **Before/after:** one pair per item when change is the story.

Skip a chart for two numbers, mixed units, or figures we can't source.

On posts and refs, add the chart as an SVG in `assets/` named
`<topic>-<yyyy-mm>.svg`, embedded with a descriptive alt text, and keep the
table (or the figures in prose) next to it. The weekly email never carries SVG
or images for data: Gmail and Outlook drop SVG, and the newsletter renderer
rejects HTML. Use the Markdown table there; it becomes the bar chart.

### Chart style ("blue pencil")

- About 720 px wide, short (bars: 32–40 px per row). Fits a 44rem column.
- Background `#fbfbf9` or transparent; ink `#1b1b1d`; muted text `#5f5f66`;
  rules `#e2e2de`.
- One accent: the subject in editor's blue `#2140c4`, everything else grey
  `#c4c4bf`. No rainbow palettes, no gradients, no 3D, no rounded bars.
- Labels in `'IBM Plex Mono', ui-monospace, SFMono-Regular, Menlo, monospace`
  (an SVG in `<img>` cannot load web fonts, so the fallbacks matter).
- Label things directly (value at the bar end, name at the line end); no
  legend when direct labels fit. Baseline only, no gridlines unless reading
  values off a line needs them.
- Honest scales: bars start at zero; percentages on 0–100% unless the caption
  says otherwise.
- Title goes in the Markdown (heading or caption), not inside the image.
  Include `<title>` and `<desc>` with the figures for screen readers.
- Dark mode: add a `prefers-color-scheme: dark` block (paper `#0e0e10`, ink
  `#e9e9e6`, accent `#93a6ff`, grey `#4a4a50`).

### Claim trees

To show an argument and where it fails, draw a claim tree left to right: the claim in a solid blue box, its parts in blue outline, the reasons in grey, each with a short reply. Verdict marks are the one exception to the single accent: red cross for fails, faded green tick for holds, grey question mark for open. `scripts/claim-tree/tree.py` draws it, with a stacked version for phones. Example: `assets/stochastic-parrot-claim-tree-2027-01.svg`.

### Sign every image we make

Every chart, diagram or map we make carries a small Way Into AI mark: the logo tile, then `wayintoai.com` in grey. It credits the image when someone shares it on its own, and should stay discreet. Don't add it to other people's images (screenshots, vendor charts, photos).

- Bottom left, aligned with the image's left margin (`X`). Use empty space inside the image if there is some; `Y` is the top of the 18 px tile.
- If the bottom left is taken (say by a source line), add 28 px to the SVG's height, `viewBox` and background rect, and put the mark under it.
- Keep it this size: 18 px tile, 11.5 px text. No bold, no rule, no box.
- Copy the paths below as they are. The logo and the IBM Plex Mono text are outlines, because an SVG in `<img>` can't load `logo.png` or web fonts.
- `tm` is the muted text class (`#5f5f66`, `#a5a5ad` in dark mode); use the image's own muted class or fill. The tile stays blue in both modes.

```svg
<g id="wayintoai" transform="translate(X Y)"><svg width="18" height="18" viewBox="0 0 512 512"><rect width="512" height="512" fill="#2140c4"/><path fill="#fbfbf9" fill-rule="evenodd" d="M125,183H167L210,339H178L168,300H122L112,339H81Z M145,212L163,275H128Z M204,265H292L278,251L292,238L324,270V286L292,318L278,304L292,290H204Z M335,169H405V370H335V349H381V190H335Z"/></svg><path class="tm" d="M25.34 6.97H26.16L26.84 12.1H26.94L27.96 6.97H28.97L29.98 12.1H30.08L30.76 6.97H31.55L30.65 12.9H29.45L28.51 7.93H28.42L27.45 12.9H26.25ZM37.59 12.9Q37.05 12.9 36.82 12.62Q36.59 12.35 36.53 11.93H36.48Q36.28 12.45 35.85 12.74Q35.42 13.04 34.69 13.04Q33.76 13.04 33.21 12.55Q32.66 12.07 32.66 11.23Q32.66 10.4 33.26 9.96Q33.87 9.51 35.21 9.51H36.48V8.92Q36.48 8.27 36.11 7.94Q35.74 7.61 35.06 7.61Q34.46 7.61 34.09 7.85Q33.71 8.08 33.48 8.48L32.85 8.02Q32.97 7.79 33.16 7.58Q33.36 7.36 33.65 7.19Q33.94 7.02 34.3 6.93Q34.67 6.83 35.12 6.83Q36.17 6.83 36.78 7.36Q37.4 7.89 37.4 8.83V12.1H38.23V12.9ZM34.86 12.27Q35.21 12.27 35.51 12.18Q35.8 12.1 36.02 11.95Q36.24 11.81 36.36 11.61Q36.48 11.41 36.48 11.18V10.2H35.21Q34.38 10.2 34 10.43Q33.62 10.66 33.62 11.09V11.34Q33.62 11.8 33.95 12.03Q34.28 12.27 34.86 12.27ZM44.17 6.97H45.09L42.15 14.2Q42.04 14.45 41.92 14.64Q41.79 14.83 41.62 14.95Q41.45 15.07 41.2 15.14Q40.96 15.2 40.63 15.2H39.75V14.42H41.13L41.8 12.79L39.41 6.97H40.35L41.35 9.45L42.24 11.7H42.28L43.17 9.45ZM49.52 5.66Q49.12 5.66 48.95 5.49Q48.79 5.32 48.79 5.07V4.88Q48.79 4.63 48.95 4.46Q49.12 4.3 49.52 4.3Q49.92 4.3 50.08 4.46Q50.24 4.63 50.24 4.88V5.07Q50.24 5.32 50.08 5.49Q49.92 5.66 49.52 5.66ZM46.92 12.12H49.06V7.75H46.92V6.97H49.98V12.12H51.98V12.9H46.92ZM53.73 12.9V6.97H54.65V7.93H54.69Q54.78 7.71 54.92 7.51Q55.06 7.31 55.26 7.16Q55.46 7.01 55.74 6.92Q56.02 6.83 56.38 6.83Q57.31 6.83 57.88 7.42Q58.44 8.01 58.44 9.09V12.9H57.52V9.25Q57.52 8.44 57.17 8.04Q56.81 7.64 56.12 7.64Q55.84 7.64 55.58 7.71Q55.31 7.78 55.11 7.92Q54.9 8.06 54.77 8.28Q54.65 8.5 54.65 8.78V12.9ZM63.24 12.9Q62.56 12.9 62.24 12.52Q61.93 12.14 61.93 11.54V7.75H59.95V6.97H61.42Q61.72 6.97 61.84 6.85Q61.96 6.72 61.96 6.43V4.87H62.85V6.97H65.55V7.75H62.85V12.12H65.55V12.9ZM69.85 13.04Q69.23 13.04 68.73 12.82Q68.23 12.6 67.88 12.19Q67.53 11.78 67.34 11.22Q67.16 10.65 67.16 9.93Q67.16 9.23 67.34 8.66Q67.53 8.08 67.88 7.67Q68.23 7.27 68.73 7.05Q69.23 6.83 69.85 6.83Q70.47 6.83 70.97 7.05Q71.47 7.27 71.82 7.67Q72.17 8.08 72.36 8.66Q72.54 9.23 72.54 9.93Q72.54 10.65 72.36 11.22Q72.17 11.78 71.82 12.19Q71.47 12.6 70.97 12.82Q70.47 13.04 69.85 13.04ZM69.85 12.24Q70.62 12.24 71.09 11.78Q71.56 11.32 71.56 10.36V9.51Q71.56 8.54 71.09 8.08Q70.62 7.62 69.85 7.62Q69.08 7.62 68.61 8.08Q68.14 8.54 68.14 9.51V10.36Q68.14 11.32 68.61 11.78Q69.08 12.24 69.85 12.24ZM78.99 12.9Q78.45 12.9 78.22 12.62Q77.99 12.35 77.93 11.93H77.88Q77.68 12.45 77.25 12.74Q76.82 13.04 76.09 13.04Q75.16 13.04 74.61 12.55Q74.06 12.07 74.06 11.23Q74.06 10.4 74.66 9.96Q75.27 9.51 76.61 9.51H77.88V8.92Q77.88 8.27 77.51 7.94Q77.14 7.61 76.46 7.61Q75.86 7.61 75.48 7.85Q75.11 8.08 74.88 8.48L74.25 8.02Q74.37 7.79 74.56 7.58Q74.76 7.36 75.05 7.19Q75.34 7.02 75.7 6.93Q76.07 6.83 76.52 6.83Q77.57 6.83 78.18 7.36Q78.8 7.89 78.8 8.83V12.1H79.62V12.9ZM76.26 12.27Q76.61 12.27 76.91 12.18Q77.2 12.1 77.42 11.95Q77.64 11.81 77.76 11.61Q77.88 11.41 77.88 11.18V10.2H76.61Q75.78 10.2 75.4 10.43Q75.02 10.66 75.02 11.09V11.34Q75.02 11.8 75.35 12.03Q75.68 12.27 76.26 12.27ZM84.02 5.66Q83.62 5.66 83.45 5.49Q83.29 5.32 83.29 5.07V4.88Q83.29 4.63 83.45 4.46Q83.62 4.3 84.02 4.3Q84.42 4.3 84.58 4.46Q84.74 4.63 84.74 4.88V5.07Q84.74 5.32 84.58 5.49Q84.42 5.66 84.02 5.66ZM81.42 12.12H83.56V7.75H81.42V6.97H84.48V12.12H86.48V12.9H81.42ZM90.55 13Q90.08 13 89.89 12.81Q89.7 12.61 89.7 12.31V12.11Q89.7 11.81 89.89 11.61Q90.08 11.42 90.55 11.42Q91.02 11.42 91.21 11.61Q91.4 11.81 91.4 12.11V12.31Q91.4 12.61 91.21 12.81Q91.02 13 90.55 13ZM97.66 13.04Q97.01 13.04 96.51 12.81Q96.01 12.59 95.67 12.19Q95.32 11.78 95.14 11.21Q94.97 10.63 94.97 9.93Q94.97 9.23 95.15 8.66Q95.33 8.08 95.68 7.67Q96.02 7.27 96.52 7.05Q97.01 6.83 97.65 6.83Q98.51 6.83 99.05 7.21Q99.59 7.59 99.84 8.2L99.11 8.59Q98.95 8.13 98.57 7.87Q98.2 7.62 97.65 7.62Q97.24 7.62 96.93 7.75Q96.61 7.89 96.39 8.13Q96.17 8.37 96.06 8.7Q95.96 9.04 95.96 9.43V10.44Q95.96 10.83 96.06 11.16Q96.17 11.5 96.39 11.74Q96.61 11.98 96.93 12.11Q97.25 12.24 97.67 12.24Q98.27 12.24 98.66 11.97Q99.05 11.69 99.28 11.21L99.93 11.66Q99.67 12.26 99.11 12.65Q98.55 13.04 97.66 13.04ZM104.35 13.04Q103.73 13.04 103.23 12.82Q102.73 12.6 102.38 12.19Q102.03 11.78 101.84 11.22Q101.66 10.65 101.66 9.93Q101.66 9.23 101.84 8.66Q102.03 8.08 102.38 7.67Q102.73 7.27 103.23 7.05Q103.73 6.83 104.35 6.83Q104.97 6.83 105.47 7.05Q105.97 7.27 106.32 7.67Q106.67 8.08 106.86 8.66Q107.04 9.23 107.04 9.93Q107.04 10.65 106.86 11.22Q106.67 11.78 106.32 12.19Q105.97 12.6 105.47 12.82Q104.97 13.04 104.35 13.04ZM104.35 12.24Q105.12 12.24 105.59 11.78Q106.06 11.32 106.06 10.36V9.51Q106.06 8.54 105.59 8.08Q105.12 7.62 104.35 7.62Q103.58 7.62 103.11 8.08Q102.64 8.54 102.64 9.51V10.36Q102.64 11.32 103.11 11.78Q103.58 12.24 104.35 12.24ZM108.42 12.9V6.97H109.27V7.66H109.32Q109.46 7.31 109.71 7.07Q109.96 6.83 110.46 6.83Q110.97 6.83 111.23 7.09Q111.48 7.35 111.54 7.76H111.57Q111.73 7.36 112.03 7.09Q112.33 6.83 112.86 6.83Q113.58 6.83 113.83 7.33Q114.08 7.84 114.08 8.78V12.9H113.23V8.93Q113.23 8.17 113.07 7.88Q112.92 7.59 112.5 7.59Q112.14 7.59 111.91 7.82Q111.68 8.06 111.68 8.54V12.9H110.82V8.93Q110.82 8.17 110.67 7.88Q110.51 7.59 110.11 7.59Q109.74 7.59 109.51 7.82Q109.27 8.06 109.27 8.54V12.9Z"/></g>
```

Example: `assets/ai-catastrophic-risk-argument-map-five-branches-2026-12.svg`.
