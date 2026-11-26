# FACTS

Verified from the public tree at `af9f7c6` (`v0.2.0-10-gaf9f7c6`) on 27 Nov 2026. The sized-design numbers are the freeze run, tag `freeze-2026-11-09`, commit `fd5cc85b2ca704f31d3e7640fd388bde0633cd61`, ShellBench `v0.3.0`, CalculiX 2.21 (`results/freeze_meta.json`). A diff from tag `v0.2.0` to this commit changes wording markers in a few JSON sidecars and in `paper/numbers.md`. It does not change `results/batch_all.csv` or the figure JSON.

No file under `paper/`, `figures/`, `results/` or `docs/` was edited to produce this note. There is no `validation/` directory. Verification outputs are `results/verify_v*.csv`.

## 1. Asset inventory

### Paper

`paper/README.md`: the manuscript is not in this repository. The folder holds the number ledger and the tables.

| Path | Role |
|---|---|
| `paper/numbers.md` | One row per number intended for the manuscript, with its source file. The "Checked by Syed" column is empty on every row. |
| `paper/tables/table1_design_space.md` | Design space |
| `paper/tables/table2_inputs.md` | Materials, loads, factors, carbon factors |
| `paper/tables/table3_validation.md` | S1–S5 and the solver cross-check |
| `paper/tables/table4_sized_designs.md` | Sized designs by span, supports and rise |
| `paper/tables/table5_verdicts.md` | Pre-registered 5 % verdicts |
| `paper/tables/tableS1_all_designs.md` and `.csv` | All 168 designs |
| `paper/tables/tables.json` | Same tables as JSON |
| `paper/tables/latex/*.tex` | booktabs copies, including `tableS1_all_designs_long.tex` |

Built by `python scripts/day14_paper_tables.py` and `python scripts/day18_manuscript_tables.py`. `tests/test_paper_tables.py` checks the markdown against `results/`.

### Figures

Regenerated from `results/`. Listed in `figures/README.md`. Each stem has `.png` (600 dpi), `.pdf` (190 mm) and `.json` (plotted numbers and the ShellBench tag). ShellBench tag on the JSON is `v0.3.0`.

| Stem | Paper role in `figures/README.md` |
|---|---|
| `gallery_10m`, `gallery_20m` | Fig. 1 |
| `fig02_mechanism` | Fig. 2 |
| `fig03_strategy_difference` | Fig. 3 |
| `fig04_carbon_drivers` | Fig. 4 |
| `fig05_s5_periods` | Fig. 5 |
| `fig06_carbon_stability` | Fig. 6 |
| `figS1_verification` | Fig. S1 |

No graphical abstract file is in the tree.

### Results

`results/README.md` is the index. The freeze record is `batch_all.csv` (168 rows, ShellBench `v0.3.0`, 0 mismatches against the Day 4–6 columns; `batch_all_meta.json` field `record_check.mismatches` is 0). Sensitivity: `sens_lam3.csv`, `sens_lam8.csv`, `sens_mesh61.csv`, `sensitivity_cells.csv` (336 rows = 4 variants × 84 cells), `sensitivity_summary.csv`, `sensitivity_reference.csv`. Periods: `s5_plateau.csv`, `s5_summary.csv`. Solver: `fe_crosscheck.csv`. Verification: `verify_v1_zoelly.csv` through `verify_v5_formwork.csv`, `verify_meta.json`. Early day files (`day03`–`day07`, pin-move batches, `buckling_modes_check*.csv`) stay as history. `results/ccx/day03_*` holds two CalculiX decks from the first shell.

`results/day03_one_shell.json` still says Poisson's ratio and density were unverified placeholders. That sentence is the Day 3 snapshot. Table 2 and the freeze use the ShellBench values. Do not quote Day 3 for the paper.

### Citation and Zenodo

No `.zenodo.json` in the tree.

`CITATION.cff` (version 0.2.0, released 16 Nov 2026) records:

- concept DOI `10.5281/zenodo.24084110` (also the file's top-level `doi`)
- version DOI `10.5281/zenodo.24084111` for v0.1.0

It does not record a v0.2.0 version DOI. `docs/releases/v0.2.0.md` says to cite the concept DOI. `docs/REPRODUCE.md` repeats the concept DOI and the v0.1.0 DOI.

The Zenodo API record `24084110`, read 27 Nov 2026, resolves to version **v0.2.0**, DOI **`10.5281/zenodo.24281917`**, publication date 2026-11-16, file `syednafizreja/ShellForm-v0.2.0.zip`, concept DOI `10.5281/zenodo.24084110`. That version DOI is the one to cite for this release. It is not in `CITATION.cff`.

### ShellLab

`README.md` (commit `7c56433`, and the same sentence now) links [ShellLab](https://syednafizreja.github.io/ShellLab/) as a browser port of this force-density solver. The explorer here uses bundled three.js r128 (`explorer/vendor/three.min.js`). ShellLab is a separate repository.

ShellLab `test/fdm.test.mjs`, read 27 Nov 2026, compares its solver with fixtures whose header names ShellForm `v0.2.0-6-g8e83d50`. The coordinate tolerance in that test is **`1e-9` m**, not `1e-13` m. This audit did not run the ShellLab tests, so it does not report an achieved residual. Do not write "within 10⁻¹³ m" from this repository.

## 2. Experimental matrix and form-finding protocol

Source: `docs/preregistration.md` sections 2–8, `src/shellform/design_space.py`, `paper/tables/table1_design_space.md`, `paper/tables/table2_inputs.md`.

### Design space

168 sized designs = 2 × 2 × 3 × 2 × 7.

| Variable | Levels |
|---|---|
| Plan | square |
| Span | 10 m, 20 m |
| Supports | four corners, or four continuous edges |
| Rise / span | 0.10, 0.15, 0.20 |
| Strategy | gravity-only, seismic-aware |
| Plateau spectral acceleration Sa | 0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6 g |

84 paired cells: same span, supports, rise and Sa, two strategies. All 168 are feasible (`batch_all.csv`, `feasible` is `True` on every row).

Corner-supported free edges are inset by 0.10 × span (decision D3-1). Equal force densities pulled those edges in by 0.24 × span and kept 38 % of the plan (`notes/day03_one_shell.md`). The boundary force-density factor used for the inset is 18.5, the same for every span and rise (31 Oct amendment).

Network: 41 × 41 nodes. Sensitivity network: 61 × 61. CalculiX mesh: 8-node S8R, one element per 3 × 3 patch, so 20 × 20 = 400 elements on the 41-node grid (`src/shellform/fe.py`; `fe_crosscheck.csv` column `elements` is 400).

### Strategies

Force density, Schek's form, stated in `README.md`: free coordinates solve `C_f^T Q C_f x_f = p_f − C_f^T Q C_x x_x`, with nodal load `p = W (Sa, 0, −1)`.

A thrust surface at scale λ is the gravity form scaled in z by λ and shifted in plan by `−Sa λ z` along one of ±x, ±y (`src/shellform/strategies.py`, finding F1). The seismic-aware mid-surface is the midrange of those four surfaces, scaled to the target rise. At Sa = 0 the two strategies match (test S1).

Decision P1's paragraph still says "thrust-surface mean". The same-day amendment, and `strategies.py`, use the midrange. The operative definition is the midrange.

`t_env` is reported and is not a sizing check.

### Sizing

`src/shellform/sizing.py`, pre-registration section 5.

| Check | Rule |
|---|---|
| Linear buckling | minimum load factor over the load cases, `λ₁ ≥ 5`. Sensitivity repeats the space at 3 and at 8. CalculiX is asked for 4 factors (D10-1, 7 Nov). |
| Compression | principal compression outside a radius 0.20 × span of each plan corner ≤ `f_c` (D4-2). The zone is omitted because the elastic stress at a point support is singular. |
| Deflection | ≤ span/300. The pre-registration names the quasi-permanent combination. The code uses the characteristic combination (live factor 1), because that live factor is not in ShellBench. The docstring records this. |
| Minimum thickness | 50 mm, then 5 mm steps. Above span/50 the design would be infeasible. None is. |
| Steel | `A_s = T / f_y`, at least `ρ_min` each way. `results/day05_meta.json` records `ρ_min` = 0.0021375. Slab rule from ShellBench, applied to the shell. Support zones may be thickened locally and their concrete is counted. |

Uniform thickness, except those support zones.

### Loads and properties

Read from ShellBench `v0.3.0` through `shellform.inputs` and `shellform.carbon`. Table 2. Confirm each code clause in the author's own copy.

| Quantity | Value |
|---|---|
| `E_c` | 32.5 GPa |
| `ν_c` | 0.2 (GB 50010-2010 (2015) cl. 4.1.5, as ShellBench's note records it) |
| Unit weight | 25.0 kN/m³ |
| Superimposed dead load | 1.224 kPa on plan |
| Roof live load | 0.5 kPa on plan, non-accessible |
| `f_c`, `f_t`, `f_y` | 19.1 MPa, 1.71 MPa, 360 MPa |
| `γ_G`, `γ_Q` | 1.3, 1.5 |
| Seismic combination | 1.3 `G_E` + 1.4 `E_h` (GB 55002-2021 cl. 4.3.2, as ShellBench records it) |
| Live load in `G_E` | 0 |
| `T_g` | 0.35 s |
| Carbon, A1–A3 | C40 concrete 340 kgCO₂e/m³; HRB400 2.34 kgCO₂e/kg (GB/T 51366-2019 via ShellBench). Each factor is also evaluated at ±25 %, four corners (decision P3). Per m² of plan area. |

Seismic action in the analysis is an equivalent static horizontal load `Sa × G_E` in each plan direction, taken separately. Vertical seismic action is not included (pre-registration section 4).

`results/day05_meta.json` records a derived density 2549.2905 kg/m³ next to the 25.0 kN/m³ unit weight. Quote the unit weight in the paper. The Day 3 file's 2500 kg/m³ is the old placeholder.

### Decision rule

Pre-registration section 7. At each cell, relative carbon `(seismic − gravity) / gravity`. Under 5 % in absolute value: "no meaningful difference". The headline "seismic-aware form-finding is cheaper" is allowed only if it holds at all four factor-band corners, at rise/span 0.15, for both support types, at every Sa ≥ 0.2 g (10 cells per span), and it must be re-checked at λ ≥ 3, λ ≥ 8 and on the 61 × 61 network. `paper/tables/table5_verdicts.md`: the headline is not made in any run.

### CalculiX

`src/shellform/fe.py` writes the S8R deck (static, frequency, `*BUCKLE`). The module docstring still says ShellBench's wrapper was untagged. That sentence is stale. The 7 Nov cross-check ran `fe.py` against `shellbench.shellfe` on four gravity shells and kept `fe.py` because the difference was inside 2 % (`docs/preregistration.md`, 7 Nov amendment; `results/fe_crosscheck.csv`).

Freeze: 9 steps, 6740 s, 4 workers, CalculiX 2.21, 168 of 168 feasible, 0 record mismatches (`results/freeze_meta.json`).

## 3. Quantitative results

Baseline cells: `results/sensitivity_cells.csv`, `variant = baseline`, 84 rows. Absolute carbon and λ: `results/batch_all.csv`. Trials at the rejected thickness: `results/batch_all_meta.json`, key `tried` (1078 rows). Counts below were computed from those files on 27 Nov 2026. The CSV files were not pasted into the audit session.

### What sets the thickness

| Group | n | Governing check | Thickness | λ₁ |
|---|---|---|---|---|
| Corner supports | 84 | buckling on every row | 75–265 mm (Table 4) | min 5.003, quartile 5.055, median 5.136, quartile 5.360, max 5.633 |
| Edge supports | 84 | `t_min` on every row | 50 mm on every row | min 14.005, median 60.41, max 252.17 |

Compression demand / `f_c` peaks at 0.505. Deflection / (span/300) peaks at 0.285. Neither check governs a design. Figure 2's rounded statement "at most 0.51 `f_c`" and "at most 0.28 of L/300" matches these peaks (`paper/numbers.md`).

Concrete is 79.9–81.2 % of central-factor carbon (Table 4).

Steel attributed to the seismic case (`steel_from_seismic_kg`), maximum by group: 0.820 kg (10 m corners), 0 kg (10 m edges), 57.876 kg (20 m corners), 0.953 kg (20 m edges). The 20 m corner total is 2028–2953 kg (Table 4). On the five cells that cross 5 %, `steel_from_seismic_kg` is 0. The carbon gap there is the 5 mm concrete step, and the minimum reinforcement that scales with it.

Gravity-form cost of resilience (carbon at Sa divided by carbon at Sa = 0), from `sensitivity_summary.csv`: 1.000–1.00004 on the 10 m cells and 1.000–1.0040 on the 20 m cells. That is the "within 0.4 %" line.

### The 84 pairs

Relative difference on the 84 baseline cells, `(C_seismic − C_gravity) / C_gravity` at the central factors:

| | value |
|---|---|
| minimum | −0.056711 |
| first quartile | −0.000327 |
| median | +0.000066 |
| third quartile | +0.000653 |
| interquartile range | 0.000980 |
| maximum | +0.014441 |

77 of 84 pairs have the same thickness to 1 µm.

Two further pairs move by one 5 mm step and stay inside 5 %. Both are 20 m, corners, rise/span 0.10, buckling governs both strategies.

| Sa | t gravity | t seismic | λ at 260 mm, gravity | λ at 260 mm, seismic | C gravity | C seismic | relative |
|---|---|---|---|---|---|---|---|
| 0.5 g | 265 mm | 260 mm | 4.967416 (fail) | 5.003262 (pass) | 117.1553 | 114.8924 | −1.932 % |
| 0.6 g | 265 mm | 260 mm | 4.967416 (fail) | 5.011580 (pass) | 117.3500 | 115.0109 | −1.993 % |

Carbon unit is kgCO₂e/m² of plan. The 20 m row of Table 5 reports the largest absolute difference as 2.0 %. `sensitivity_summary.csv` gives 0.019932 for that span. These two cells are "no meaningful difference".

79 = 77 identical thicknesses + these two cells.

### The five cells outside 5 %

All five: 10 m, corners, rise/span 0.15, Sa 0.1–0.5 g. Gravity 90 mm, seismic 85 mm. Both governed by buckling. The verdict is "seismic cheaper" at all four factor-band corners (`verdict_same_at_all_corners` is `True`).

At 85 mm the gravity form fails on every Sa, with λ₁ = 4.978497. The stored factor does not change with Sa for that geometry. `sizing.py` stores the minimum factor over the load cases, so the seismic combination is not the case that sets it. The seismic-aware geometry at 85 mm passes at 0.1–0.5 g and fails at 0.6 g.

| Sa | λ₁ seismic at 85 mm | pass at 85 mm | C gravity (90 mm) | C seismic (85 mm) | relative (`sensitivity_cells.csv`) |
|---|---|---|---|---|---|
| 0.1 g | 5.015647 | yes | 39.84961784567137 | 37.66686657316823 | −0.054775 |
| 0.2 g | 5.043591 | yes | same | 37.66575558322337 | −0.054803 |
| 0.3 g | 5.051928 | yes | same | 37.64950528828931 | −0.055210 |
| 0.4 g | 5.045256 | yes | same | 37.62555880943475 | −0.055811 |
| 0.5 g | 5.027792 | yes | same | 37.589709624529256 | −0.056711 |
| 0.6 g | 4.999365 | no | same thickness as gravity, 90 mm | | inside the 5 % band |
| 0.0 g | 4.978497 | no | same form as gravity (S1) | | inside the 5 % band |

The 0.6 g miss is 0.000635 below the limit of 5. `paper/numbers.md` already records the gravity value 4.978 and the seismic band 5.016–5.052. The 0.6 g failure 4.999365 is in the same `tried` list and should be quoted with them.

Headline scope is rise 0.15, both supports, Sa ≥ 0.2 g: 10 cells per span. Four of the five crossings sit in that scope, all of them 10 m corners. Table 5: 4/10 on the 10 m baseline, 0/10 on the 20 m baseline, 0/10 on λ ≥ 3, λ ≥ 8 and the 61 × 61 network. Headline made: no.

At λ ≥ 3 the 10 m span has two cells where gravity is cheaper, largest difference 8.4 % (Table 5). Those are the cells where the seismic-aware form needs one extra step (`paper/numbers.md`: λ at 55 mm is 3.0003 for gravity and 2.936 / 2.846 for seismic at 0.5 g and 0.6 g). The direction of the one-step artefact reverses when the limit moves.

### Carbon level

168 designs, kgCO₂e/m² of plan, central factors (`batch_all.csv`): minimum 21.588, first quartile 22.375, median 28.881, third quartile 55.314, maximum 117.350. Edge shells sit in a band of about 21.6–23.8. Corner shells sit on the buckling limit and run from 34.0 to 117.3 (Table 4).

Moving the corner-shell limit from 5 to 3 multiplies carbon by 0.736–0.812 relative to the gravity form at Sa = 0. Moving it from 5 to 8 multiplies carbon by 1.220–1.295 (`paper/numbers.md`, from `sensitivity_reference.csv`). The threshold moves carbon by about a fifth to three tenths. The strategy does not.

## 4. Verification and tests

### Analytical and numerical checks

Tolerances were set in pre-registration section 8 before the design runs. Table 3 and `paper/numbers.md`.

| Check | Result | Status |
|---|---|---|
| S1, Sa = 0 | largest Δx = 0 m on four 41 × 41 networks | pass |
| S2, equilibrium at 0.6 g | residual 1.4 × 10⁻¹¹, tolerance 1 × 10⁻⁹ | pass |
| S3, rotation | 5.4 × 10⁻¹⁶, tolerance 1 × 10⁻⁹ | pass |
| S4 | closed-form lean of a parabolic arch, 2.1 × 10⁻¹¹, tolerance 1 × 10⁻⁹, 18 arch and 72 shell cases | pass. This is the fallback. It is not a reproduction of a Michiels & Adriaenssens published arch. Table 3 says so. Crown lean at rise/span 1/4, 10 m, 0.3 g: 0.75 m (`day07_s4_arch.csv`). |
| S5, `T₁ ≤ 0.35` s | 0 failures. Baseline `T₁` 0.029–0.308 s. Longest in any variant 0.341 s (λ ≥ 3, 20 m corners). | pass |
| `fe.py` vs `shellbench.shellfe` | four gravity shells, displacement relative difference 0, buckling relative difference at most 0.002575 (0.26 %), tolerance 2 % | pass (`fe_crosscheck.csv`) |

S5 caveat, from `s5_summary.csv`: every 10 m edge design (42) and 28 of 42 of the 20 m edge designs are on the rising branch. `paper/numbers.md` aggregates these as 70 of 84 edge designs with `T₁ < 0.1` s and `alpha` 0.607–0.946 of `alpha_max`. The plateau value of Sa is an upper value for those shells. Corner designs are on the plateau (`alpha_shape` 1, `rising_branch` 0).

One requested buckling factor read high by up to 0.26 % near λ = 5 and up to 3.6 % near λ = 8. From 7 Nov the deck requests 4. After that change, 173 designs were rechecked and 0 would have failed (`paper/numbers.md`, D10-1).

### V1–V5 (14 Nov, after the freeze, not pre-registered)

`results/verify_meta.json`, `notes/day17_verification.md`. CalculiX 2.21.

| Check | Result |
|---|---|
| V1, complete sphere, classical pressure, same S8R and `*BUCKLE` path. R = 5 m, t = 0.10 m and 0.05 m (R/t 50 and 100). Meshes 384 to 3456 elements. | Finest mesh: relative error +0.019645 (R/t 50) and +0.013278 (R/t 100). Limit 3 %. The 384-element mesh at R/t 50 is +0.03547 and fails that limit. Membrane displacement is stiff by 1.49 % and 0.75 %. The sized shells are estimated at R/t about 78–520. The sphere was not run above R/t 100. |
| V2, eight designs, 21 to 81 nodes per side, frozen thickness | λ₁ changes by at most 0.00623 from 61 to 81 nodes (limit 0.015): pass. SLS deflection at corners changes by 0.0582: **fail** (`passed_deflection` is false). Largest deflection ratio on the 81-node mesh is 0.182 of span/300. |
| V3, force-density residual, 84 solves, unit nodal weights | worst 2.183 × 10⁻¹¹ N, tolerance 1 × 10⁻¹⁰ N: pass |
| V4, membrane share of strain energy | gravity case 0.763–0.999; seismic case 0.772–0.999. Notes give corners 76.3–89.2 % and edges 91.0–99.9 %. |
| V5, formwork area | 84 cells. Worst absolute area difference 0.014441. `verdict_safe_for_any_formwork` is true on 79 cells and false on the same five grid-step cells. On those five the area difference is between −0.00222 and +0.000069. |

### Tests, 27 Nov 2026

`python -m pytest --collect-only -q` in the `shellform` environment collected **125 tests in 2.26 s**. They were not executed in this audit. The suite includes CalculiX cases (`tests/test_fe.py`, `tests/test_sizing.py`, `tests/test_day10.py`, `tests/test_verification.py`).

The last recorded full pass is 125 passed with CalculiX 2.21 (`docs/CHANGELOG.md` for v0.2.0; `notes/day17_verification.md`). `.github/workflows/tests.yml` runs `pytest -v` on Ubuntu with `calculix-ccx`. That package is not pinned to 2.21.

`test_figure_metadata_names_the_tag_and_width` is parametrised for Figs 2–5 and the two galleries. Fig. 6 and Fig. S1 are not in that parameter list.

## 5. Figure and dataset paths

Page width of the existing art is 190 mm (`figures/README.md`). Structures' guide, extract read 27 Nov 2026 from <https://www.sciencedirect.com/journal/structures/publish/guide-for-authors>, asks for an original research paper of preferably at most 30 double-spaced pages including tables and figures, and encourages a graphical abstract of at least 531 × 1328 pixels (height × width), readable at 5 × 13 cm. The abstract image is a separate file. None exists yet.

Suggested set. Items 1–4 and 6 carry the argument. Item 5 and Fig. S1 can sit in the supplement if the page budget requires it. The private Engineering Structures compile already moved some of these; this audit did not reopen that PDF.

| # | Claim it must carry | File | Columns / JSON fields |
|---|---|---|---|
| 1 | The seismic-aware form rises and does not shift sideways | `figures/gallery_10m.json`, `figures/gallery_20m.json` (PNG/PDF alongside). Record named in the JSON. | Top level: `shellbench_tag`, `span_m`, `rise_ratio`, `grid_n`, `record`, `rows.corners`, `rows.edges`. The manuscript ledger reads `dz_max_mm`, `dz_min_mm`, `max_horizontal_shift_mm`. Quoted rises at 0.6 g and rise/span 0.15: corners 72 mm (10 m) and 144 mm (20 m); edges 63 mm and 125 mm. Corner dip at most 4.2 mm (20 m, 0.3 g). |
| 2 | Buckling or the 50 mm floor sets the thickness. Compression and deflection do not. | `figures/fig02_mechanism.json` from `results/batch_all.csv` | `f_c_pa`, `lambda_min`, `t_min_m`, `deflection_span_ratio`, `panels.{10,20}m_{corners,edges}.governing`, `ratio_range` with one entry per check (buckling, `t_min`, compression, deflection). Each design's inputs are `sa_g`, `rise_ratio`, `strategy`, `buckling_factor`, `thickness_m`, `max_compression_mpa`, `max_deflection_m`, `span_m`. |
| 3 | 79 cells inside ±5 %, five cells below −5 %, and those five are one thickness step | `figures/fig03_strategy_difference.json` from `results/sensitivity_cells.csv` (`variant = baseline`) | `meaningful_difference` (0.05), `panels.{span}_{supports}`. Cell columns: `sa_g`, `rise_ratio`, `rel_central`, `rel_c-s-`, `rel_c-s+`, `rel_c+s-`, `rel_c+s+`, `verdict_central`, `thickness_gravity_m`, `thickness_seismic_m`. |
| 4 | Sa and the strategy move carbon by about 1 %. The buckling limit moves it by about 20–30 %. The factor band does not flip a verdict. | `figures/fig04_carbon_drivers.json` | `ranges` keyed by driver: Sa on each strategy, strategy ratio, λ from 5 to 3, λ from 5 to 8, 41 to 61 nodes, ±25 % band. Sources: `batch_all.csv`, `sensitivity_cells.csv`, `sens_lam3.csv`, `sens_lam8.csv`, `sens_mesh61.csv`. |
| 5 | Every `T₁` is below `T_g`. Edge shells are on the rising branch, so the plateau load is high for them. | `figures/fig05_s5_periods.json` from `results/s5_plateau.csv` | `tg_s`, `plateau_start_s`, `groups.{span}_{supports}`. CSV columns include `t1` via `s5_summary.csv` (`t1_min_s`, `t1_max_s`, `rising_branch`, `alpha_shape_min`) and the row file `s5_plateau.csv`. |
| 6 | The trade-off is support type and the λ limit. The two strategies lie on top of each other. | `figures/fig06_carbon_stability.json` | `record` lists `batch_all.csv`, `sens_lam3.csv`, `sens_lam8.csv`. `panels.{10m,20m}.front[]` has `design_id`, `lambda_min_run`, `lambda_1`, `carbon_kgco2e_m2`. Point cloud columns: `buckling_factor`, `carbon_gbt51366_kgco2e_m2`, `strategy`, `supports`, `span_m`. |
| S1 | Solver evidence, including the deflection failure at point supports | `figures/figS1_verification.json` | `panels`: `a_zoelly`, `b_buckling_factor`, `c_sls_deflection_m`, `d_fdm_residual`, `e_membrane_share`, `f_formwork`. CSV: `verify_v1_zoelly.csv` (`relative_error`, `r_over_t`, `elements`, `membrane_ur_fe_m`, `membrane_ur_closed_form_m`), `verify_v2_hconv.csv`, `verify_v3_fdm_residual.csv`, `verify_v4_energy.csv`, `verify_v5_formwork.csv`. |
| GA | One strip: shape change, the check that governs, the 5 % band with five markers | Not drawn. Build from the JSON of Figs 1, 2 and 3. Do not add a number that is not in those files. | Elsevier minimum 1328 × 531 pixels (width × height), separate file. A vector PDF at the same aspect is the editable master. |

Table S1 for the supplement is `paper/tables/tableS1_all_designs.csv`. Columns follow `batch_all.csv` as exported by `scripts/day14_paper_tables.py`. The comparison columns a reviewer will ask for are `design_id`, `span_m`, `supports`, `rise_ratio`, `strategy`, `sa_g`, `thickness_m`, `governing_check`, `buckling_factor`, `steel_kg`, `steel_from_seismic_kg`, `carbon_gbt51366_kgco2e_m2`, and the four band columns `carbon_kgco2e_m2_c-s-`, `c-s+`, `c+s-`, `c+s+`.

Dataset citation for the submission: Hasib, ShellForm, v0.2.0, Zenodo, 2026, DOI `10.5281/zenodo.24281917`. The concept DOI `10.5281/zenodo.24084110` is the "all versions" pointer. ShellBench stays identified by git tag `v0.3.0`, as `docs/REPRODUCE.md` says. That tag is not a Zenodo release of its own in this file.
