# Risk closures

Locked 27 Nov 2026 for the *Structures* draft. No file under `results/` was edited. The 168-design sweep was not rerun. ShellBench tag on every row below is `v0.3.0`.

The sentences in sections 1–3 are the wording for the abstract, the methods box and the citations. The manuscript is not in this repository (`paper/README.md`). Copy these sentences into the draft. Do not round them again.

## 1. Boundary first

Source: `paper/tables/tab_85mm_boundary.csv`, built by `paper/scripts/make_85mm_boundary_table.py`.

Eigenvalue trials are `results/batch_all_meta.json`, key `tried` (1078 rows). Accepted thickness, A1–A3 carbon and `steel_from_seismic_kg` are `results/batch_all.csv`. Carbon is not stored on a rejected trial. Headline counts are `results/sensitivity_summary.csv`.

### Abstract sentence

Thickness is set by a linear buckling factor λ₁ ≥ 5 on the corner shells, and by the 50 mm floor on the edge shells. The strategy changes a thickness only when a shell sits within one 5 mm step of that limit. On the 10 m corner shells at rise/span 0.15, the gravity form at 85 mm has λ₁ = 4.978497 at every Sa from 0 to 0.6 g, and it fails. The seismic-aware form at 85 mm passes at 0.1–0.5 g (λ₁ = 5.015647, 5.043591, 5.051928, 5.045256, 5.027792) and fails at 0.6 g (λ₁ = 4.999365). Accepted thickness is 90 mm against 85 mm at 0.1–0.5 g, and 90 mm for both forms at 0 and at 0.6 g. A1–A3 carbon, central factors, is 39.850 kgCO₂e/m² at 90 mm on the gravity form. At 85 mm it is 37.667, 37.666, 37.650, 37.626 and 37.590 kgCO₂e/m², which is −5.48 %, −5.48 %, −5.52 %, −5.58 % and −5.67 %. `steel_from_seismic_kg` is 0 on every row of this family. The gap is one thickness step of concrete, plus the minimum steel that scales with volume.

The same one-step mechanism, inside the 5 % rule, is the 20 m corner pair at rise/span 0.10. At 0.5 g and at 0.6 g the gravity form is 265 mm (λ₁ = 4.967416 at 260 mm, fail) and the seismic-aware form is 260 mm (λ₁ = 5.003262 and 5.011580, pass). Carbon changes by −1.93 % and −1.99 %.

At λ ≥ 3 the sign of the only differences that cross 5 % reverses. On the 10 m span, two cells are gravity-cheaper. The largest absolute difference is 8.4 % in Table 5 (`sensitivity_summary.csv` gives 0.08387149265624222). The pre-registered headline, rise/span 0.15 and both support types at Sa ≥ 0.2 g, holds in 4 of 10 scope cells on the 10 m baseline and in 0 of 10 on the 20 m baseline. It holds in 0 of 10 cells on each span at λ ≥ 3, at λ ≥ 8, and on the 61 × 61 network. The headline is not made.

## 2. Mechanical model

Put this box in the methods, not in the last paragraph.

Buckling is a linear CalculiX `*BUCKLE` factor. The sizing limit is λ₁ ≥ 5. The same designs are repeated at 3 and at 8. Imperfection, creep and cracking are not in the mesh.

The seismic action is Sa × G_E as a static horizontal load, taken separately in each plan direction. There is no vertical component. It is not a response-spectrum analysis and not a time history (pre-registration section 4).

Corner shells are on the plateau (baseline T₁ up to 0.308 s, T_g = 0.35 s). Seventy of 84 edge shells have T₁ < 0.1 s and sit on the rising branch, so the plateau value of Sa is an upper value for them. Their thickness is the 50 mm floor, and λ₁ runs from 14 to 252, so a smaller Sa would not move them either.

Serviceability uses the characteristic live load, live factor 1, not the quasi-permanent combination named in the pre-registration. The `sizing.py` docstring records the substitution. The check does not govern. On the sized set the peak deflection demand is 0.2846 of span/300 (`figures/fig02_mechanism.json`, 20 m corners). Fig. 2 states this as at most 0.28 of L/300. Fig. 6 is the carbon–λ₁ plot at limits 3, 5 and 8. It is not the deflection plot.

Compression omits a zone of radius 0.20 × span at each corner. The elastic peak at a point support is singular (decision D4-2).

V2 compares 61 nodes per side with 81. The tolerance is 0.015 (`results/verify_meta.json`). The buckling factor changes by at most 0.006230964372963554 and passes. Corner SLS deflection changes by 0.05817705984846855 and fails. `passed_deflection` is false. Edge deflection changes by 0.01476507534126914, which is inside the tolerance. The largest deflection ratio on the 81-node mesh is 0.18230638721548786 of span/300. The failed mesh check does not size a shell.

S4 is the closed-form lean of a parabolic arch under uniform horizontal acceleration. It is not a Michiels & Adriaenssens arch. Table 3 says so (`paper/tables/table3_validation.md`: "not against Michiels & Adriaenssens' published arch").

## 3. Sentences the files support

### Formwork

`results/verify_v5_formwork.csv` has 84 cells, ShellBench `v0.3.0`. `verdict_safe_for_any_formwork` is false on five cells, and true on the other 79. The five are the 10 m corner shells at rise/span 0.15 and Sa = 0.1, 0.2, 0.3, 0.4 and 0.5 g. On those five the relative soffit-area difference (seismic minus gravity, over gravity) is +6.924587691559125e-05, −6.339011227407543e-05, −0.0005729127679526824, −0.0012456668018098194 and −0.00221730693134492. The largest absolute area difference on all 84 cells is 0.014441338775955659.

Use this sentence. Do not use the README V5 line, which still says that no formwork factor can move a verdict across 5 %.

The largest absolute relative area difference is 0.014441338775955659. On the 79 cells inside the 5 % carbon band, no positive formwork term can push a difference across 5 %. On the five cells above, a large formwork term pulls the carbon difference of −5.48 % to −5.67 % back toward an area difference no larger than 0.00221730693134492. Absolute formwork carbon still needs a factor. ShellBench has none, and this repository does not supply one.

### Michiels & Adriaenssens

The load idea follows their first-order horizontal acceleration. The algorithm was not reproduced. A lateral load on this force-density net shears the gravity form. Four directions then cancel the horizontal shift. S4 is the parabolic fallback in section 2, not their published arch.

### ShellLab

ShellLab is a browser port of the force-density solver. In `test/fdm.test.mjs` the coordinate tolerance is `const TOL = 1e-9` m. The same file also checks a rise of 3 m to 1e-12 and a symmetry residual to 1e-10. Those are not the fixture coordinate check. This repository does not contain a 10⁻¹³ m result. Do not write "within 10⁻¹³ m".

### DOI

Cite Hasib, ShellForm, v0.2.0, Zenodo, 2026, DOI `10.5281/zenodo.24281917`. The concept DOI `10.5281/zenodo.24084110` is the all-versions pointer. `CITATION.cff` still records the concept DOI and the v0.1.0 DOI `10.5281/zenodo.24084111`. It was not edited in this commit.

### Tests

`python -m pytest -q --tb=no` on 27 Nov 2026: **125 passed in 59.46 s**, exit code 0. The `ccx` on PATH was `C:\Users\ASUS\miniconda3\envs\shellform\Library\bin\ccx.EXE`. The binary contains the string `This is Version 2.23`. The freeze record and `results/verify_meta.json` both say `This is Version 2.21`. The passing suite does not replace that string. The sized-design numbers were not recomputed.

## 4. Figure date audit

Figs 1–6 and Fig. S1 are `gallery_10m`, `gallery_20m`, `fig02_mechanism`, `fig03_strategy_difference`, `fig04_carbon_drivers`, `fig05_s5_periods`, `fig06_carbon_stability` and `figS1_verification`, each as PDF, PNG and JSON.

PDF Info dictionaries carry Creator, Producer and Title. Fig. 6 also carries a Subject. No file carries `CreationDate` or `ModDate`, and no PDF contains a `D:` timestamp. PNG text chunks are Software and Title. No `tIME` chunk.

A byte search for a calendar token found one real date in figure text. The footer of Fig. 6 and of Fig. S1, in both the PDF and the PNG, contains the freeze tag `freeze-2026-11-09` (`src/shellform/verify_figures.py`). Other byte hits are compressed PNG streams or PDF byte offsets, not labels. Those two figures were not redrawn. Both are listed in `SHA256SUMS`.

The graphical abstract does not carry that tag. `paper/scripts/make_graphical_abstract.py` clears `CreationDate` and `ModDate` after Matplotlib writes the PDF, and the script stops if the PDF still contains `2026` or `2025`.

## 5. Graphical abstract

`paper/submission/graphical_abstract.png` is 2656 × 1062 pixels at 300 dpi. That is twice the 1328 × 531 minimum recorded in `paper/audit/FACTS.md`. `paper/submission/graphical_abstract.pdf` is the vector file at the same aspect.

Left: Fig. 1 panel a (10 m, gravity-only, rise/span 0.15) and the count 168 shells, 84 pairs. The count is the four panels of Fig. 2, 42 designs each. Centre: Fig. 2, buckling on 84 of 84 corner shells, 50 mm floor on 84 of 84 edge shells (`t_min_m` = 0.05, `lambda_min` = 5). Right: the 84 relative differences in Fig. 3. 79 lie inside ±5 %. The five squares are the 5 mm step. The line that they are gone at λ ≥ 3, λ ≥ 8 and on the 61 × 61 network is the 0-of-10 count in section 1, not a mark on Fig. 3.
