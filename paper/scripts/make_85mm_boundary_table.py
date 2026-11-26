"""paper/scripts/make_85mm_boundary_table.py

Build the eigenvalue-step boundary table from the frozen record.

Reads, and does not rewrite:

- ``results/batch_all_meta.json`` key ``tried`` (load factor at a thickness)
- ``results/batch_all.csv`` (accepted thickness, A1--A3 carbon, seismic steel)
- ``results/sensitivity_summary.csv`` (headline cells, 10 per span)

Writes ``paper/tables/tab_85mm_boundary.csv`` and
``paper/tables/tab_85mm_boundary.tex``.

Run from the repository root::

    python paper/scripts/make_85mm_boundary_table.py
"""

from __future__ import annotations

import csv
import json
from decimal import Decimal
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
META_PATH = ROOT / "results" / "batch_all_meta.json"
BATCH_PATH = ROOT / "results" / "batch_all.csv"
SUMMARY_PATH = ROOT / "results" / "sensitivity_summary.csv"
CSV_OUT = ROOT / "paper" / "tables" / "tab_85mm_boundary.csv"
TEX_OUT = ROOT / "paper" / "tables" / "tab_85mm_boundary.tex"

# The 10 m family named in the Structures audit. Rise/span is the id token.
FAMILY_10 = "L10-corners-r0.15-"
# One thickness step in the sizing loop (pre-registration section 5).
STEP_M = Decimal("0.005")
BELOW_10_M = Decimal("0.085")
LIMIT = Decimal("5")


def as_decimal(text: str) -> Decimal:
    """Return a decimal copied from a file token, with no binary float."""
    return Decimal(text)


def six(value: float) -> str:
    """Return a load factor to 6 decimal places, the spacing used in ``tried``."""
    return f"{value:.6f}"


def mm(thickness_m: str) -> str:
    """Return a thickness in millimetres as an integer token."""
    value = as_decimal(thickness_m) * Decimal(1000)
    if value != value.to_integral_value():
        raise RuntimeError(f"thickness is not a whole millimetre: {thickness_m}")
    return f"{int(value)}"


def load_trials() -> tuple[dict, dict[tuple[str, str], dict]]:
    """Return the meta object and trials keyed by (design id, thickness in m)."""
    meta = json.loads(META_PATH.read_text(encoding="utf-8"))
    trials: dict[tuple[str, str], dict] = {}
    for row in meta["tried"]:
        thickness = f"{row['thickness_m']:.6f}"
        key = (row["design_id"], thickness)
        if key in trials:
            raise RuntimeError(f"duplicate trial {key}")
        trials[key] = row
    return meta, trials


def load_accepted() -> dict[str, dict[str, str]]:
    """Return accepted designs from ``batch_all.csv``, values kept as text."""
    with BATCH_PATH.open(encoding="utf-8", newline="") as handle:
        return {row["design_id"]: row for row in csv.DictReader(handle)}


def trial_at(trials: dict[tuple[str, str], dict], design_id: str, thickness_m: str) -> dict:
    """Return the one trial of ``design_id`` at ``thickness_m`` (6 decimal places)."""
    key = (design_id, f"{Decimal(thickness_m):.6f}")
    if key not in trials:
        raise RuntimeError(f"no trial for {key}")
    return trials[key]


def design_id(span_token: str, supports: str, rise: str, strategy: str, sa: str) -> str:
    """Return a batch design id. ``sa`` is the file token, such as ``0.1``."""
    return f"L{span_token}-{supports}-r{rise}-{strategy}-sa{sa}"


def pair_row(
    trials: dict[tuple[str, str], dict],
    accepted: dict[str, dict[str, str]],
    span_m: str,
    supports: str,
    rise: str,
    sa: str,
    below_m: str,
    block: str,
) -> dict[str, str]:
    """One Sa row: the rejected step and the two accepted designs."""
    span_token = str(int(Decimal(span_m)))
    gravity_id = design_id(span_token, supports, rise, "gravity", sa)
    seismic_id = design_id(span_token, supports, rise, "seismic", sa)
    g_acc = accepted[gravity_id]
    s_acc = accepted[seismic_id]
    g_try = trial_at(trials, gravity_id, below_m)
    s_try = trial_at(trials, seismic_id, below_m)
    carbon_g = as_decimal(g_acc["carbon_gbt51366_kgco2e_m2"])
    carbon_s = as_decimal(s_acc["carbon_gbt51366_kgco2e_m2"])
    rel = ((carbon_s - carbon_g) / carbon_g).quantize(Decimal("1e-16"))
    return {
        "block": block,
        "span_m": span_m,
        "supports": supports,
        "rise_ratio": rise,
        "sa_g": sa,
        "t_below_mm": mm(below_m),
        "t_gravity_mm": mm(g_acc["thickness_m"]),
        "t_seismic_mm": mm(s_acc["thickness_m"]),
        "lambda1_gravity_at_below": six(g_try["buckling_factor"]),
        "pass_gravity_at_below": str(bool(g_try["passed"])),
        "lambda1_seismic_at_below": six(s_try["buckling_factor"]),
        "pass_seismic_at_below": str(bool(s_try["passed"])),
        "lambda1_gravity_accepted": g_acc["buckling_factor"],
        "lambda1_seismic_accepted": s_acc["buckling_factor"],
        "governing_gravity": g_acc["governing_check"],
        "governing_seismic": s_acc["governing_check"],
        "carbon_gravity_kgco2e_m2": g_acc["carbon_gbt51366_kgco2e_m2"],
        "carbon_seismic_kgco2e_m2": s_acc["carbon_gbt51366_kgco2e_m2"],
        "rel_carbon": format(rel, "f"),
        "steel_from_seismic_gravity_kg": g_acc["steel_from_seismic_kg"],
        "steel_from_seismic_seismic_kg": s_acc["steel_from_seismic_kg"],
        "variant": "",
        "headline_scope_cells": "",
        "headline_cells_holding": "",
        "headline_holds": "",
    }


def differing_pairs(accepted: dict[str, dict[str, str]]) -> list[tuple[str, str]]:
    """Return (gravity id, seismic id) whose accepted thicknesses differ by one step."""
    found = []
    for design_id_text, row in accepted.items():
        if "-gravity-" not in design_id_text:
            continue
        other_id = design_id_text.replace("-gravity-", "-seismic-")
        other = accepted[other_id]
        gap = abs(as_decimal(row["thickness_m"]) - as_decimal(other["thickness_m"]))
        if gap == STEP_M:
            found.append((design_id_text, other_id))
    return found


def sensitivity_rows() -> list[dict[str, str]]:
    """Headline counts. Each span has 10 scope cells (rise/span 0.15, Sa >= 0.2 g)."""
    rows = []
    with SUMMARY_PATH.open(encoding="utf-8", newline="") as handle:
        for source in csv.DictReader(handle):
            rows.append({
                "block": "sensitivity",
                "span_m": source["span_m"],
                "supports": "",
                "rise_ratio": "",
                "sa_g": "",
                "t_below_mm": "",
                "t_gravity_mm": "",
                "t_seismic_mm": "",
                "lambda1_gravity_at_below": "",
                "pass_gravity_at_below": "",
                "lambda1_seismic_at_below": "",
                "pass_seismic_at_below": "",
                "lambda1_gravity_accepted": "",
                "lambda1_seismic_accepted": "",
                "governing_gravity": "",
                "governing_seismic": "",
                "carbon_gravity_kgco2e_m2": "",
                "carbon_seismic_kgco2e_m2": "",
                "rel_carbon": source["max_abs_rel_diff_central"],
                "steel_from_seismic_gravity_kg": "",
                "steel_from_seismic_seismic_kg": "",
                "variant": source["variant"],
                "headline_scope_cells": source["headline_scope_cells"],
                "headline_cells_holding": source["headline_cells_holding"],
                "headline_holds": source["headline_holds"],
                "shellbench_tag": source["shellbench_tag"],
            })
    return rows


def check(boundary: list[dict[str, str]], sensitivity: list[dict[str, str]]) -> None:
    """Stop if the frozen record does not match the audit's boundary description."""
    family = [row for row in boundary if row["block"] == "boundary_10m"]
    if [row["sa_g"] for row in family] != ["0.0", "0.1", "0.2", "0.3", "0.4", "0.5", "0.6"]:
        raise RuntimeError("10 m family is missing an Sa row")
    lambdas = {row["lambda1_gravity_at_below"] for row in family}
    if lambdas != {"4.978497"}:
        raise RuntimeError(f"gravity λ at 85 mm is not one value: {lambdas}")
    if any(row["pass_gravity_at_below"] != "False" for row in family):
        raise RuntimeError("gravity form passes at 85 mm")
    expect_pass = {"0.1", "0.2", "0.3", "0.4", "0.5"}
    for row in family:
        passed = row["pass_seismic_at_below"] == "True"
        if passed != (row["sa_g"] in expect_pass):
            raise RuntimeError(f"seismic pass/fail at 85 mm is unexpected at Sa {row['sa_g']}")
        if Decimal(row["steel_from_seismic_gravity_kg"]) != 0:
            raise RuntimeError("gravity seismic-steel is not zero on the 10 m family")
        if Decimal(row["steel_from_seismic_seismic_kg"]) != 0:
            raise RuntimeError("seismic seismic-steel is not zero on the 10 m family")
    miss = family[-1]
    if miss["lambda1_seismic_at_below"] != "4.999365":
        raise RuntimeError("0.6 g seismic factor at 85 mm is not 4.999365")
    inside = [row for row in boundary if row["block"] == "onestep_inside_5pct"]
    if len(inside) != 2:
        raise RuntimeError(f"expected two further one-step pairs, found {len(inside)}")
    for row in sensitivity:
        if row["variant"] in {"lam3", "lam8", "mesh61"}:
            if row["headline_cells_holding"] != "0" or row["headline_scope_cells"] != "10":
                raise RuntimeError(f"sensitivity headline is not 0 of 10: {row['variant']} {row['span_m']}")
            if row["headline_holds"] != "False":
                raise RuntimeError("a sensitivity run makes the headline")


def write_csv(rows: list[dict[str, str]], tag: str, calculix: str) -> None:
    """Write the long table. Empty cells are runs that do not use that column."""
    for row in rows:
        row["shellbench_tag"] = row.get("shellbench_tag") or tag
        row["calculix"] = calculix
    fieldnames = list(rows[0].keys())
    with CSV_OUT.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames, extrasaction="raise")
        writer.writeheader()
        writer.writerows(rows)


def pct(rel_text: str) -> str:
    """Return a relative carbon as a percent with two decimal places."""
    return f"{(Decimal(rel_text) * Decimal(100)):.2f}"


def carbon3(text: str) -> str:
    """Return A1--A3 carbon with three decimal places, in kgCO2e/m2."""
    return f"{Decimal(text):.3f}"


def tex_boundary(rows: list[dict[str, str]]) -> str:
    """Booktabs rows for one thickness-step family."""
    lines = []
    for row in rows:
        lines.append(
            f"{row['sa_g']} & {row['t_gravity_mm']} & {row['t_seismic_mm']} & "
            f"{row['lambda1_gravity_at_below']} & {row['lambda1_seismic_at_below']} & "
            f"{'yes' if row['pass_seismic_at_below'] == 'True' else 'no'} & {carbon3(row['carbon_gravity_kgco2e_m2'])} & "
            f"{carbon3(row['carbon_seismic_kgco2e_m2'])} & {pct(row['rel_carbon'])} \\\\"
        )
    return "\n".join(lines)


def write_tex(boundary_10: list[dict[str, str]], inside: list[dict[str, str]], sensitivity: list[dict[str, str]]) -> None:
    """Write the LaTeX fragment. Numbers are the CSV values, not a second rounding source."""
    sens_lines = []
    label = {
        "baseline": r"baseline ($\lambda \geq 5$, 41$\times$41)",
        "lam3": r"$\lambda \geq 3$",
        "lam8": r"$\lambda \geq 8$",
        "mesh61": r"61$\times$61 network",
    }
    for row in sensitivity:
        made = "yes" if row["headline_holds"] == "True" else "no"
        sens_lines.append(
            f"{label[row['variant']]} & {Decimal(row['span_m']):.0f} & "
            f"{row['headline_cells_holding']}/{row['headline_scope_cells']} & {made} \\\\"
        )
    text = rf"""% paper/tables/tab_85mm_boundary.tex
% Generated by paper/scripts/make_85mm_boundary_table.py. Do not edit the numbers by hand.
% Eigenvalue trials: results/batch_all_meta.json (tried). Accepted carbon: results/batch_all.csv.
% Headline counts: results/sensitivity_summary.csv. ShellBench tag is in the CSV.

\noindent The 10~m corner-supported shells at rise/span 0.15.
Gravity at 85~mm fails $\lambda_1 \geq 5$ at every $S_a$ ($\lambda_1 = 4.978497$).
The seismic-aware form at 85~mm passes at 0.1--0.5~g and fails at 0.6~g.
Carbon is A1--A3, central factors, kgCO$_2$e per square metre of plan.
\texttt{{steel\_from\_seismic\_kg}} is 0 on every row.

\scriptsize
\begin{{tabular}}{{rrrrrrrrr}}
\toprule
$S_a$ (g) & $t_\mathrm{{g}}$ (mm) & $t_\mathrm{{s}}$ (mm) & $\lambda_1$ g at 85~mm & $\lambda_1$ s at 85~mm & s passes 85~mm & $C_\mathrm{{g}}$ & $C_\mathrm{{s}}$ & $\Delta$ (\%) \\
\midrule
{tex_boundary(boundary_10)}
\bottomrule
\end{{tabular}}

\vspace{{0.6em}}
\noindent The other one-step pairs. Both stay inside the 5~\% rule.
Same sources. The lower step is 260~mm.

\scriptsize
\begin{{tabular}}{{rrrrrrrrr}}
\toprule
$S_a$ (g) & $t_\mathrm{{g}}$ (mm) & $t_\mathrm{{s}}$ (mm) & $\lambda_1$ g at 260~mm & $\lambda_1$ s at 260~mm & s passes 260~mm & $C_\mathrm{{g}}$ & $C_\mathrm{{s}}$ & $\Delta$ (\%) \\
\midrule
{tex_boundary(inside)}
\bottomrule
\end{{tabular}}

\vspace{{0.6em}}
\noindent Headline scope is rise/span 0.15, both support types, $S_a \geq 0.2$~g: 10 cells per span.
The five crossings above sit in the 10~m baseline (4 of those 10; the 0.1~g crossing is outside the scope).
They do not survive $\lambda \geq 3$, $\lambda \geq 8$, or the 61$\times$61 network.

\scriptsize
\begin{{tabular}}{{lccc}}
\toprule
Run & Span (m) & Headline cells holding & Headline made \\
\midrule
{chr(10).join(sens_lines)}
\bottomrule
\end{{tabular}}
"""
    TEX_OUT.write_text(text, encoding="utf-8")


def main() -> None:
    """Extract the boundary, check it, and write the CSV and the LaTeX fragment."""
    meta, trials = load_trials()
    accepted = load_accepted()
    sas = ["0.0", "0.1", "0.2", "0.3", "0.4", "0.5", "0.6"]
    boundary_10 = [
        pair_row(trials, accepted, "10.0", "corners", "0.15", sa, str(BELOW_10_M), "boundary_10m")
        for sa in sas
    ]
    inside = []
    for gravity_id, _seismic_id in differing_pairs(accepted):
        if gravity_id.startswith(FAMILY_10):
            continue
        # id: L20-corners-r0.10-gravity-sa0.5
        parts = gravity_id.split("-")
        span = parts[0][1:]
        supports = parts[1]
        rise = parts[2][1:]
        sa = parts[4][2:]
        gravity = accepted[gravity_id]
        below = as_decimal(gravity["thickness_m"]) - STEP_M
        inside.append(pair_row(
            trials, accepted, f"{Decimal(span):.1f}", supports, rise, sa, f"{below:.6f}", "onestep_inside_5pct",
        ))
    sensitivity = sensitivity_rows()
    check(boundary_10 + inside, sensitivity)
    tag = meta["shellbench_tag"]
    calculix = meta["calculix"]
    for row in boundary_10 + inside:
        row["shellbench_tag"] = tag
    write_csv(boundary_10 + inside + sensitivity, tag, calculix)
    write_tex(boundary_10, inside, sensitivity)
    print(f"wrote {CSV_OUT}")
    print(f"wrote {TEX_OUT}")
    print("tag", tag, "calculix", calculix)


if __name__ == "__main__":
    main()
