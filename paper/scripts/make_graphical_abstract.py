"""paper/scripts/make_graphical_abstract.py

Elsevier graphical abstract for the Structures submission.

The picture uses only Figs 1--3:

- Fig. 1, ``figures/gallery_10m.png``, the gravity-only shell at rise/span 0.15
- Fig. 2, ``figures/fig02_mechanism.json``, which check sets the thickness
- Fig. 3, ``figures/fig03_strategy_difference.json``, the 84 carbon differences

The robustness clause (0 of 10) is read from ``results/sensitivity_summary.csv``.
That count is not drawn on Figs 1--3. It is the same count as Table 5.

Minimum size recorded in ``paper/audit/FACTS.md`` from the Structures guide:
1328 x 531 pixels (width x height). This file is 2656 x 1062 pixels
(twice that minimum) at 300 dpi, so the short side stays readable at 5 cm.

Run from the repository root::

    python paper/scripts/make_graphical_abstract.py
"""

from __future__ import annotations

import csv
import json
import re
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib import font_manager  # noqa: E402
from PIL import Image  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
FIG = ROOT / "figures"
OUT_DIR = ROOT / "paper" / "submission"
PNG_OUT = OUT_DIR / "graphical_abstract.png"
PDF_OUT = OUT_DIR / "graphical_abstract.pdf"

# Structures guide minimum, as recorded in paper/audit/FACTS.md (width, height).
MIN_WIDTH_PX = 1328
MIN_HEIGHT_PX = 531
# Twice the minimum. 300 dpi keeps the PNG inside the journal's pixel rule.
SCALE = 2
DPI = 300
WIDTH_PX = MIN_WIDTH_PX * SCALE
HEIGHT_PX = MIN_HEIGHT_PX * SCALE

INK = "#0b0b0b"
MUTED = "#5c5b57"
BAND = "#efeee9"
HAIR = "#c3c2b7"
GRAVITY = "#2a78d6"
BUCKLING = "#6250d6"
TMIN = "#1baf7a"
MARKERS = {"0.10": "o", "0.15": "s", "0.20": "^"}
SA_G = [0.0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6]


def use_arial() -> None:
    """Use Arial. Elsevier's artwork page lists it; Inter is the paper figure face."""
    regular = Path(r"C:\Windows\Fonts\arial.ttf")
    bold = Path(r"C:\Windows\Fonts\arialbd.ttf")
    if not regular.is_file() or not bold.is_file():
        raise RuntimeError("Arial is not in C:\\Windows\\Fonts")
    font_manager.fontManager.addfont(str(regular))
    font_manager.fontManager.addfont(str(bold))
    plt.rcParams["font.family"] = "Arial"
    plt.rcParams["pdf.fonttype"] = 42
    plt.rcParams["ps.fonttype"] = 42


def crop_shell(source: Path) -> Image.Image:
    """Return Fig. 1 panel a: the 10 m gravity-only shell, and its own caption.

    Panel a is the first block of ink in the upper row. The crop stops at the
    white gap before the height-change map, so the next panel's axis stays out.
    """
    image = Image.open(source).convert("RGB")
    width, height = image.size
    y0, y1 = int(height * 0.105), int(height * 0.52)
    pixels = image.load()
    ink_cols = []
    for x in range(width):
        ink = False
        for y in range(y0, y1, 3):
            red, green, blue = pixels[x, y]
            if red < 245 or green < 245 or blue < 245:
                ink = True
                break
        ink_cols.append(ink)
    runs = []
    start = None
    for x, on in enumerate(ink_cols + [False]):
        if on and start is None:
            start = x
        elif not on and start is not None:
            runs.append((start, x - 1))
            start = None
    # Skip the vertical "Corner supports" label. Panel a is the first wide block.
    wide = [run for run in runs if run[1] - run[0] > 200]
    if not wide:
        raise RuntimeError("Fig. 1 panel a was not found")
    x0, x1 = wide[0]
    # The unit superscript sits in a few light pixels past the shell block.
    x1 = min(width - 1, x1 + 90)
    window = image.crop((x0, y0, x1, y1))
    wp = window.load()
    xs, ys = [], []
    for y in range(window.height):
        for x in range(window.width):
            red, green, blue = wp[x, y]
            if red < 235 or green < 235 or blue < 235:
                xs.append(x)
                ys.append(y)
    pad = 6
    box = (
        max(0, min(xs) - pad),
        max(0, min(ys) - pad),
        min(window.width, max(xs) + pad),
        min(window.height, max(ys) + pad),
    )
    return window.crop(box)


def fig2_counts(payload: dict) -> dict[str, int]:
    """Return design counts from Fig. 2. Each panel holds 42 designs."""
    panels = payload["panels"]
    corner = sum(panels[name]["governing"].get("buckling", 0) for name in ("10m_corners", "20m_corners"))
    edge = sum(panels[name]["governing"].get("t_min", 0) for name in ("10m_edges", "20m_edges"))
    designs = sum(panel["designs"] for panel in panels.values())
    if corner != 84 or edge != 84 or designs != 168:
        raise RuntimeError(f"Fig. 2 counts are not 84/84/168: {corner}, {edge}, {designs}")
    if payload["t_min_m"] != 0.05 or payload["lambda_min"] != 5.0:
        raise RuntimeError("Fig. 2 limit is not 50 mm or λ₁ = 5")
    return {"designs": designs, "corner_buckling": corner, "edge_floor": edge}


def fig3_series(payload: dict) -> tuple[list[tuple[str, str, float]], int]:
    """Return (rise key, unused, relative percent) points and the count inside ±5 %."""
    if payload["meaningful_difference"] != 0.05:
        raise RuntimeError("Fig. 3 band is not 5 %")
    points = []
    inside = 0
    for panel in payload["panels"].values():
        for rise, values in panel["rel_central_pct"].items():
            if len(values) != len(SA_G):
                raise RuntimeError("Fig. 3 Sa list is not seven values")
            for value in values:
                points.append((rise, value))
                if abs(value) < 5.0:
                    inside += 1
    if len(points) != 84 or inside != 79:
        raise RuntimeError(f"Fig. 3 is not 79/84 inside 5 %: {inside} of {len(points)}")
    return points, inside


def robustness_is_zero(path: Path) -> None:
    """Require 0 of 10 headline cells on λ ≥ 3, λ ≥ 8, and the 61×61 network."""
    with path.open(encoding="utf-8", newline="") as handle:
        rows = list(csv.DictReader(handle))
    wanted = {"lam3", "lam8", "mesh61"}
    seen = [row for row in rows if row["variant"] in wanted]
    if len(seen) != 6:
        raise RuntimeError("sensitivity summary is missing a robustness span")
    for row in seen:
        if row["headline_scope_cells"] != "10" or row["headline_cells_holding"] != "0":
            raise RuntimeError(f"robustness headline is not 0 of 10: {row['variant']} {row['span_m']}")


def blank_pdf_dates(path: Path) -> None:
    """Replace CreationDate and ModDate with spaces so the xref stays valid."""
    data = path.read_bytes()

    def blanks(match: re.Match[bytes]) -> bytes:
        return b" " * (match.end() - match.start())

    cleaned, n_created = re.subn(rb"/CreationDate\s*\([^)]*\)", blanks, data)
    cleaned, n_modified = re.subn(rb"/ModDate\s*\([^)]*\)", blanks, cleaned)
    if n_created + n_modified == 0:
        raise RuntimeError("PDF had no date keys to clear")
    path.write_bytes(cleaned)


def draw(shell: Image.Image, counts: dict[str, int], points: list[tuple[str, float]], inside: int) -> plt.Figure:
    """Draw the three panels. Font sizes are set for a later scale to about 13 cm."""
    fig = plt.figure(figsize=(WIDTH_PX / DPI, HEIGHT_PX / DPI), dpi=DPI, facecolor="white")
    fig.suptitle(
        r"One 5 mm step at $\lambda_1 = 5$, not a cheaper form",
        fontsize=14, color=INK, fontweight="bold", x=0.04, ha="left", y=0.95,
    )
    # Left. The shell image is Fig. 1. The count is Fig. 2 (42 designs x 4 panels).
    left = fig.add_axes((0.04, 0.46, 0.24, 0.40))
    left.imshow(shell)
    left.set_axis_off()
    fig.text(0.04, 0.40, "168 shells", fontsize=15, color=INK, fontweight="bold")
    fig.text(0.04, 0.32, "84 gravity–seismic pairs", fontsize=11, color=INK)
    fig.text(0.04, 0.22, "Fig. 1. Gravity-only shell.\n10 m, rise/span 0.15.", fontsize=8.5, color=MUTED, va="top")

    # Centre. Governing check, Fig. 2.
    fig.text(0.36, 0.78, "What sets the thickness", fontsize=12, color=INK, fontweight="bold")
    fig.text(0.36, 0.66, "Corner supports", fontsize=10, color=MUTED)
    fig.text(0.36, 0.56, "buckling on 84 of 84", fontsize=13, color=BUCKLING, fontweight="bold")
    fig.text(0.36, 0.44, "Edge supports", fontsize=10, color=MUTED)
    fig.text(0.36, 0.34, "50 mm floor on 84 of 84", fontsize=13, color=TMIN, fontweight="bold")
    fig.text(0.36, 0.22, "Fig. 2. The other checks do not govern.", fontsize=8.5, color=MUTED, va="top")

    # Right. Fig. 3 points. Robustness clause checked against the summary CSV.
    ax = fig.add_axes((0.69, 0.56, 0.27, 0.30))
    ax.axhspan(-5, 5, color=BAND, zorder=0)
    ax.axhline(0, color=HAIR, lw=0.6, zorder=1)
    for rise, marker in MARKERS.items():
        series = [value for key, value in points if key == rise]
        repeats = len(series) // len(SA_G)
        ax.plot(SA_G * repeats, series, linestyle="none", marker=marker, ms=3.5,
                mfc=GRAVITY if rise != "0.15" else "#1f1f1d", mec="none", zorder=2)
    ax.set_xlim(-0.05, 0.65)
    ax.set_ylim(-8.5, 4.5)
    ax.set_xticks([0.0, 0.3, 0.6])
    ax.set_yticks([-5, 0, 5])
    ax.tick_params(labelsize=7, length=2, colors=INK)
    ax.set_xlabel(r"$S_a$ (g)", fontsize=8, color=INK, labelpad=1)
    ax.set_ylabel("carbon difference (%)", fontsize=8, color=INK)
    for spine in ax.spines.values():
        spine.set_color(HAIR)
        spine.set_linewidth(0.6)
    fig.text(0.69, 0.42, "79 of 84 within 5%", fontsize=12, color=INK, fontweight="bold")
    fig.text(
        0.69, 0.34,
        "Five crossings: one 5 mm step at\n"
        r"$\lambda_1 = 5.0$. Gone on 61$\times$61" "\n"
        r"and at $\lambda \geq 3$ and $\lambda \geq 8$" "\n"
        "(0 of 10 headline cells on each span).",
        fontsize=8.5, color=INK, va="top",
    )
    fig.text(
        0.04, 0.035,
        r"Drawn from Figs 1–3. ShellBench v0.3.0. Linear buckling, equivalent-static horizontal $S_a$.",
        fontsize=7.5, color=MUTED,
    )
    return fig


def main() -> None:
    """Write the PNG and the PDF, then check the pixel size and the PDF dates."""
    use_arial()
    counts = fig2_counts(json.loads((FIG / "fig02_mechanism.json").read_text(encoding="utf-8")))
    points, inside = fig3_series(json.loads((FIG / "fig03_strategy_difference.json").read_text(encoding="utf-8")))
    robustness_is_zero(ROOT / "results" / "sensitivity_summary.csv")
    shell = crop_shell(FIG / "gallery_10m.png")
    fig = draw(shell, counts, points, inside)
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    fig.savefig(PDF_OUT, dpi=DPI, metadata={
        "Title": "Graphical abstract",
        "Creator": "paper/scripts/make_graphical_abstract.py",
    })
    fig.savefig(PNG_OUT, dpi=DPI)
    plt.close(fig)
    blank_pdf_dates(PDF_OUT)
    image = Image.open(PNG_OUT)
    if image.size[0] < MIN_WIDTH_PX or image.size[1] < MIN_HEIGHT_PX:
        raise RuntimeError(f"PNG is below the Elsevier minimum: {image.size}")
    pdf = PDF_OUT.read_bytes()
    if b"CreationDate" in pdf or b"ModDate" in pdf or b"2026" in pdf or b"2025" in pdf:
        raise RuntimeError("graphical abstract PDF still contains a date")
    print(f"wrote {PNG_OUT} {image.size[0]}x{image.size[1]} dpi {DPI}")
    print(f"wrote {PDF_OUT}")
    print(f"designs {counts['designs']} inside {inside}")


if __name__ == "__main__":
    main()
