#!/usr/bin/env python3
"""Draw assets/readme_board.svg for the ShellForm README.

Colours are the light-theme roles in docs/visual_style.md. Blue is the
gravity-only strategy and orange is the seismic-aware strategy. The 84
cells are figures/fig03_strategy_difference.json. A cell is marked when
its relative difference exceeds the file's 5% rule.

GitHub shows the file through an img tag, so motion is CSS inside the SVG.
"""

from __future__ import annotations

import json
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "assets" / "readme_board.svg"
FIG = ROOT / "figures" / "fig03_strategy_difference.json"

PAPER = "#f2f4f6"
PANEL = "#ffffff"
INK = "#12161b"
MUTED = "#52514e"
QUIET = "#898781"
LINE = "#d6d4cb"
WASH = "#efeee9"
BLUE = "#2a78d6"
ORANGE = "#eb6834"
SANS = "Inter, Arial, Helvetica, sans-serif"

PANELS = (
    ("10m_corners", "10 m, corners", 0, 0),
    ("10m_edges", "10 m, edges", 1, 0),
    ("20m_corners", "20 m, corners", 0, 1),
    ("20m_edges", "20 m, edges", 1, 1),
)
RISES = ("0.10", "0.15", "0.20")
SA = ("0", "0.1", "0.2", "0.3", "0.4", "0.5", "0.6")


def load() -> list[dict]:
    data = json.loads(FIG.read_text(encoding="utf-8"))
    if float(data["meaningful_difference"]) != 0.05:
        raise SystemExit("the 5% rule in the figure file changed")
    cells = []
    quiet = marked = 0
    for key, _label, _col, _row in PANELS:
        panel = data["panels"][key]
        for rise in RISES:
            values = panel["rel_central_pct"][rise]
            if len(values) != 7:
                raise SystemExit(f"{key} {rise} does not have 7 Sa levels")
            for index, value in enumerate(values):
                hot = abs(float(value)) > 5.0
                cells.append({"panel": key, "rise": rise, "sa": index, "hot": hot})
                marked += hot
                quiet += not hot
    if quiet != 79 or marked != 5:
        raise SystemExit(f"expected 79 within 5% and 5 outside, got {quiet} and {marked}")
    expected = {
        ("10m_corners", "0.15", index) for index in range(1, 6)
    }
    found = {(c["panel"], c["rise"], c["sa"]) for c in cells if c["hot"]}
    if found != expected:
        raise SystemExit(f"the five cells moved: {sorted(found)}")
    return cells


def board(cells: list[dict]) -> str:
    cell_w, gap = 28.0, 6.0
    block_w = 7 * cell_w + 6 * gap
    block_h = 3 * cell_w + 2 * gap
    origin_x = (590.0, 590.0 + block_w + 48.0)
    origin_y = (118.0, 118.0 + block_h + 64.0)
    lookup = {(c["panel"], c["rise"], c["sa"]): c["hot"] for c in cells}

    bits = []
    for key, label, col, row in PANELS:
        ox, oy = origin_x[col], origin_y[row]
        bits.append(f'<text class="group" x="{ox:.0f}" y="{oy - 16:.0f}">{label}</text>')
        for r_i, rise in enumerate(RISES):
            bits.append(
                f'<text class="tick" x="{ox - 10:.0f}" y="{oy + r_i * (cell_w + gap) + 18:.0f}" text-anchor="end">{rise}</text>'
            )
            for s_i, _sa in enumerate(SA):
                x = ox + s_i * (cell_w + gap)
                y = oy + r_i * (cell_w + gap)
                hot = lookup[(key, rise, s_i)]
                if hot:
                    bits.append(
                        f'<rect class="glow" style="animation-delay:{-s_i * 0.18:.2f}s" '
                        f'x="{x:.1f}" y="{y:.1f}" width="{cell_w}" height="{cell_w}" rx="2"/>'
                    )
                    bits.append(
                        f'<rect x="{x:.1f}" y="{y:.1f}" width="{cell_w}" height="{cell_w}" rx="2" '
                        f'fill="{PANEL}" stroke="{ORANGE}" stroke-width="1.4"/>'
                    )
                    cx, cy = x + cell_w / 2, y + cell_w / 2
                    bits.append(
                        f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="6" fill="none" stroke="{ORANGE}" stroke-width="1.5"/>'
                    )
                    bits.append(
                        f'<circle class="ring" style="animation-delay:{-s_i * 0.2:.2f}s" cx="{cx:.1f}" cy="{cy:.1f}" r="6"/>'
                    )
                    bits.append(
                        f'<circle class="ring back" style="animation-delay:{-s_i * 0.2:.2f}s" cx="{cx:.1f}" cy="{cy:.1f}" r="9"/>'
                    )
                else:
                    delay = (row * 21 + r_i * 7 + s_i) * 0.08
                    bits.append(
                        f'<rect x="{x:.1f}" y="{y:.1f}" width="{cell_w}" height="{cell_w}" rx="2" '
                        f'fill="{WASH}" stroke="{LINE}"/>'
                    )
                    bits.append(
                        f'<rect class="spark" style="animation-delay:{delay:.2f}s" '
                        f'x="{x:.1f}" y="{y:.1f}" width="{cell_w}" height="{cell_w}" rx="2"/>'
                    )
        if row == 1:
            for s_i, sa in enumerate(SA):
                x = ox + s_i * (cell_w + gap) + cell_w / 2
                bits.append(
                    f'<text class="tick" x="{x:.1f}" y="{oy + block_h + 18:.0f}" text-anchor="middle">{sa}</text>'
                )
        # A reading bar visits each Sa column. It is not a data colour.
        for s_i in range(7):
            x = ox + s_i * (cell_w + gap)
            bits.append(
                f'<rect class="read" style="animation-delay:{s_i * 0.7:.1f}s" '
                f'x="{x:.1f}" y="{oy:.1f}" width="{cell_w}" height="{block_h:.1f}" rx="2"/>'
            )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 460" role="img" aria-labelledby="title desc">
  <title id="title">ShellForm. 79 of 84 strategy pairs differ by less than 5 percent.</title>
  <desc id="desc">Gravity-only against seismic-aware form-finding. 168 sized shells. Five cells, at 10 m with corner supports, rise 0.15 and Sa from 0.1 g to 0.5 g, are the exception. They are one thickness step from the buckling limit.</desc>
  <style>
    .kicker {{ fill: {MUTED}; font-family: {SANS}; font-size: 14px; }}
    .count {{ fill: {INK}; font-family: {SANS}; font-size: 72px; font-weight: 600; }}
    .beside {{ fill: {INK}; font-family: {SANS}; font-size: 22px; font-weight: 600; }}
    .body {{ fill: {MUTED}; font-family: {SANS}; font-size: 15px; }}
    .group {{ fill: {INK}; font-family: {SANS}; font-size: 13px; font-weight: 600; }}
    .tick {{ fill: {QUIET}; font-family: {SANS}; font-size: 11px; }}
    .swatch {{ fill: {MUTED}; font-family: {SANS}; font-size: 13px; }}
    .ring {{ fill: none; stroke: {ORANGE}; stroke-width: 1.6; stroke-linecap: round; stroke-dasharray: 8 30; animation: draw 2.4s linear infinite; }}
    .ring.back {{ stroke-width: 1; stroke-dasharray: 3 40; animation-direction: reverse; opacity: 0.85; }}
    .glow {{ fill: {ORANGE}; opacity: 0.12; animation: glow 2.2s ease-in-out infinite backwards; }}
    .spark {{ fill: {INK}; opacity: 0; animation: spark 3.6s ease-in-out infinite backwards; }}
    .read {{ fill: {INK}; opacity: 0; animation: visit 5.6s ease-in-out infinite backwards; }}
    .trace {{ fill: none; stroke: {INK}; stroke-width: 1.35; stroke-linecap: round; stroke-dasharray: 16 84; animation: march 6.5s linear infinite; }}
    .trace.soft {{ stroke: {QUIET}; stroke-dasharray: 8 92; animation-duration: 8s; animation-direction: reverse; }}
    .rule {{ fill: none; stroke: {INK}; stroke-width: 1.5; stroke-linecap: round; stroke-dasharray: 18 80; animation: march 3.2s linear infinite; }}
    .pulse {{ fill: none; stroke: {BLUE}; stroke-width: 1.4; }}
    .legend-ring {{ fill: none; stroke: {ORANGE}; stroke-width: 1.6; stroke-dasharray: 6 24; animation: draw 2.2s linear infinite; }}
    @keyframes draw {{ to {{ stroke-dashoffset: -38; }} }}
    @keyframes march {{ to {{ stroke-dashoffset: -100; }} }}
    @keyframes glow {{
      0%, 100% {{ opacity: 0.08; }}
      50% {{ opacity: 0.34; }}
    }}
    @keyframes spark {{
      0%, 100% {{ opacity: 0; }}
      12% {{ opacity: 0.16; }}
    }}
    @keyframes visit {{
      0%, 100% {{ opacity: 0; }}
      10%, 24% {{ opacity: 0.16; }}
    }}
    @media (prefers-reduced-motion: reduce) {{
      .ring, .glow, .spark, .read, .trace, .rule, .legend-ring {{ animation: none; }}
      .pulse {{ display: none; }}
    }}
  </style>
  <rect width="1200" height="460" rx="4" fill="{PAPER}"/>
  <rect x="24" y="24" width="500" height="412" rx="4" fill="{PANEL}" stroke="{LINE}"/>
  <rect class="trace" x="24" y="24" width="500" height="412" rx="4" pathLength="100"/>
  <rect class="trace soft" x="24" y="24" width="500" height="412" rx="4" pathLength="100"/>
  <text class="kicker" x="52" y="68">ShellForm</text>
  <circle cx="168" cy="62" r="3" fill="{INK}">
    <animate attributeName="opacity" values="1;0.2;1" dur="2.2s" repeatCount="indefinite"/>
  </circle>
  <text class="count" x="48" y="168">79</text>
  <path class="rule" d="M52 184 H148" pathLength="100"/>
  <text class="beside" x="176" y="128">of 84 pairs</text>
  <text class="beside" x="176" y="160">within 5%</text>
  <text class="body" x="52" y="214">Gravity-only and seismic-aware forms.</text>
  <text class="body" x="52" y="238">168 sized shells.</text>
  <text class="body" x="52" y="278">Five cells are one 5 mm step from</text>
  <text class="body" x="52" y="302">the buckling limit: 10 m, corners,</text>
  <text class="body" x="52" y="326">rise 0.15, Sa 0.1 to 0.5 g.</text>
  <circle cx="60" cy="372" r="6" fill="{BLUE}"/>
  <circle class="pulse" cx="60" cy="372" r="6">
    <animate attributeName="r" values="7;16;7" dur="2.4s" repeatCount="indefinite"/>
    <animate attributeName="opacity" values="0.55;0;0.55" dur="2.4s" repeatCount="indefinite"/>
  </circle>
  <text class="swatch" x="76" y="377">Gravity-only</text>
  <circle cx="230" cy="372" r="6" fill="none" stroke="{ORANGE}" stroke-width="1.6"/>
  <circle class="legend-ring" cx="230" cy="372" r="6"/>
  <text class="swatch" x="246" y="377">Seismic-aware</text>
  <text class="tick" x="52" y="414">fig03_strategy_difference.json</text>
  {"".join(bits)}
  <text class="tick" x="590" y="430">Sa [g]</text>
  <rect x="0.5" y="0.5" width="1199" height="459" rx="4" fill="none" stroke="{LINE}"/>
  <rect class="trace" x="0.5" y="0.5" width="1199" height="459" rx="4" pathLength="100"/>
</svg>
'''


def main() -> None:
    text = board(load())
    if "\u2014" in text:
        raise SystemExit("em dash in the board")
    ET.fromstring(text)
    OUT.parent.mkdir(exist_ok=True)
    OUT.write_text(text, encoding="utf-8", newline="\n")
    print("[ok] assets/readme_board.svg")


if __name__ == "__main__":
    main()
