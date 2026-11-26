# Reviewer risk audit

Written as a desk-reject note for *Structures* (IStructE, Elsevier). Guide extract read 27 Nov 2026: <https://www.sciencedirect.com/journal/structures/publish/guide-for-authors>. Original research papers are preferably at most 30 double-spaced pages, including tables and figures. A graphical abstract is encouraged (minimum 531 × 1328 pixels, height × width) and is a separate file. A data statement is encouraged.

This note uses `paper/audit/FACTS.md`. It does not reopen the private manuscript. The public `paper/README.md` says the manuscript is not in this repository. The private log of 14 Nov records a Computers & Structures compile, and the 16 Nov handoff records an Engineering Structures package with *Structures* as a fallback. Those PDFs were not part of this check. Any sentence in them that disagrees with the files named below has to be rewritten before upload.

The result is strong enough for a research article if the first paragraph states a mechanical boundary. It will read as a null-result note if the first paragraph says that form-finding changed nothing.

## Risk 1. The five "savings" are a 5 mm eigenvalue step

**Why it rejects or forces a rewrite.** A reader who sees "seismic form-finding cut carbon by 5.5–5.7 %" will treat that as the finding. The frozen trials say otherwise. On 10 m corners at rise/span 0.15, the gravity form at 85 mm has λ₁ = 4.978497 at every Sa and fails. The seismic-aware form at 85 mm passes at 0.1–0.5 g (λ₁ = 5.015647 to 5.051928) and fails at 0.6 g (λ₁ = 4.999365). Carbon at 90 mm is 39.850 kgCO₂e/m². Carbon at 85 mm is 37.590–37.667. `steel_from_seismic_kg` on these rows is 0. The gap is one thickness step of concrete, plus the minimum steel that scales with volume.

The same mechanism, in the other direction, appears at λ ≥ 3: two 10 m cells where gravity is cheaper, up to 8.4 % (Table 5). A limit move of 2 flips the sign of the only differences that cross 5 %. Table 5 already shows the headline holds in 4 of 10 scope cells on the baseline and in 0 of 10 under every robustness run.

Two more one-step pairs (20 m, corners, rise/span 0.10, 0.5 g and 0.6 g, 265 mm against 260 mm) change carbon by 1.93 % and 1.99 % and stay inside the rule. They belong in the same paragraph, or a reviewer will find them and ask why the paper counted only five.

**Smallest closure.** No new analysis. One short table, built by a post-process read of `results/batch_all_meta.json` (`tried`) and `results/batch_all.csv`, with the six Sa rows for that 10 m family and the two 20 m rows. Put it next to Fig. 3. The abstract's first result sentence should be: thickness is set by λ₁ = 5 (corners) or by 50 mm (edges); the strategy changes a thickness only when a shell sits within one 5 mm step of the limit.

## Risk 2. Linear eigenvalue and equivalent-static Sa, stated too late

**Why it rejects.** *Structures* reviewers size real shells with cracked sections, geometric nonlinearity and a code spectrum. This study does none of those. The pre-registration is honest about the model. A paper that leaves the honesty to the last page will be read as having over-claimed seismic design.

What the frozen method actually is:

- Buckling is a linear `*BUCKLE` factor. Imperfection, creep and cracking are not in the mesh. They are the reason a judgement threshold of 5 was chosen, with repeats at 3 and 8. Dulácska & Kollár (1995), Table 3, p. 319, gives a safety factor of 1.50–3.00 by slenderness. It does not state the number 5. The 11 Nov amendment says the IASS Recommendations (1979) were not in a legal open copy and remain to be checked by the author. The discussion quotes an accidental imperfection of one quarter to three quarters of the thickness from the same paper, p. 317. No imperfect geometry was analysed.
- The seismic load is `Sa × G_E` as a static horizontal body force, four directions, no vertical component (pre-registration section 4). It is not a response-spectrum analysis and not a time history.
- S5 shows the plateau assumption is fair for the corner shells (`T₁` up to 0.308 s, `T_g` = 0.35 s, `alpha_shape` = 1). It is conservative for the edge shells: 70 of 84 have `T₁ < 0.1` s and sit on the rising branch. Edge thickness is the 50 mm floor anyway, with λ₁ from 14 to 252, so a smaller Sa would not move them either. Say that in one sentence so the rising branch does not look like a hidden non-conservatism.
- Serviceability uses the characteristic live load, not the quasi-permanent combination named in the pre-registration (`sizing.py` docstring). The check never governs (peak demand 0.285 of span/300). The substitution is an upper live load, and it has to be stated.
- Compression ignores a 0.20 × span zone at each corner because the elastic peak is singular (D4-2). V2 then shows the consequence: from 61 to 81 nodes, corner SLS deflection grows 3.8–5.8 % and `verify_meta.json` sets `passed_deflection` to false. λ₁ on that refinement changes by at most 0.62 %. The paper has to say the deflection check failed its own mesh test and still does not size a shell. Burying `passed_deflection: false` is how a reviewer loses trust.
- V1 stops at R/t 100. The sized shells are estimated at R/t about 78–520. The coarsest sphere mesh at R/t 50 is 3.55 % above the classical pressure, outside the 3 % limit. The finest is 1.96 % and 1.33 %. Quote the range of meshes, not only the finest.

**Smallest closure.** A methods box of ten lines, "Mechanical model", with those six boundaries and the V2 failure. Fig. 6 is the companion plot: carbon against λ₁ at limits 3, 5 and 8, both strategies on the same points, edge shells on the 50 mm floor at λ₁ 14–252. That figure is already drawn (`figures/fig06_carbon_stability.json`). Do not start a nonlinear campaign in order to submit. If a reviewer asks for one imperfect shell, that is a revision, and it should be one shell at the 85 mm step, not a new 168.

## Risk 3. Sentences that the frozen files do not support

Each of these is a desk-level trust failure if it reaches the PDF.

1. **Formwork.** `README.md` says no formwork factor or reuse count can move a verdict across the 5 % rule. `results/verify_v5_formwork.csv` marks `verdict_safe_for_any_formwork` false on the five grid-step cells. `notes/day17_verification.md` is the accurate text: the soffit areas differ by at most 1.44 %; on the 79 cells inside the band, no positive formwork term can push a difference across 5 %; on the five cells, a large formwork term pulls the −5.5 % carbon difference back toward an area difference of at most 0.22 %. The private log line of 14 Nov ("formwork cannot move a verdict") matches the README, not the CSV. Use the note. Absolute A5 still needs a factor. ShellBench has none, and this repo must not invent one.

2. **Michiels & Adriaenssens.** `notes/michiels2017.md` records that the C&S paper uses thrust lines and the IASS paper uses dynamic relaxation. ShellForm's lateral load on a force-density net is a shear of the gravity form (finding F1, confirmed in `tests/test_formfind.py`). Four directions then cancel the horizontal shift. The gallery JSON reports no horizontal shift, and a rise of tens of millimetres. S4 is a closed-form parabola, not their published arch (Table 3). The paper can say the load idea follows their first-order horizontal acceleration. It cannot say the algorithm was reproduced. The word "mean" still sitting in decision P1 is superseded by the same-day midrange amendment. Quote `strategies.py`.

3. **ShellLab.** The coordinate test in ShellLab is `1e-9` m (`test/fdm.test.mjs`). This repo does not contain a `1e-13` m result. Leave ShellLab as a browser port of the form finder, or re-run its test and quote the printed residual.

4. **DOI.** Cite `10.5281/zenodo.24281917` for v0.2.0. `CITATION.cff` still stops at the concept DOI `10.5281/zenodo.24084110` and the v0.1.0 DOI `10.5281/zenodo.24084111`. There is no `.zenodo.json`. Fix the citation file in a later commit; this audit was not allowed to edit it.

5. **Author column and code clauses.** `paper/numbers.md` has an empty check column on every row. Table 2 tells the author to confirm GB 50010-2010 (2015), GB 55002-2021, GB 50011-2010 and GB/T 51366-2019 in their own copies. IASS (1979) is still unchecked. *Structures* will ask. Those confirmations are the author's, on paper, not a new simulation.

6. **Stale files.** `src/shellform/fe.py` still says the ShellBench wrapper was not tagged. The cross-check of 7 Nov is in `fe_crosscheck.csv`. `results/day03_one_shell.json` still calls ν and density unverified placeholders and gives density 2500 kg/m³. The freeze uses ShellBench's 0.2 and 25.0 kN/m³. `results/README.md` still opens on the word "provisional" and corrects it only at the freeze paragraph. Point the data statement at `batch_all.csv`, `freeze_meta.json` and `verify_meta.json`, not at `day03`.

7. **Length and the graphical abstract.** The guide's 30 pages are double-spaced and include figures. Fig. 6 should stay in the article because it is the boundary result. Figs 5 and S1 can move to the supplement. The graphical abstract is not in the tree. Build it from Figs 1–3 only, at least 1328 × 531 pixels, with no sentence that Risks 1–3 forbid. Inter is the figure type (`docs/visual_style.md`). Elsevier's artwork guidance prefers Arial, Helvetica, Courier, Symbol or Times. That is a production fix, not a scientific one. Confirm it on the current artwork page before export.

8. **Tests.** 125 tests collect. They were not run for this audit. The last written full pass is 125 with CalculiX 2.21. CI installs Ubuntu's `calculix-ccx` without pinning 2.21. Fig. 6 and Fig. S1 are outside the metadata parametrisation. Run the suite once on the submission machine and record the CalculiX version string next to the freeze's "Version 2.21". That is the reproducibility line a reviewer can check.

## What not to add before drafting

A second material model, a time-history, a Eurocode redesign of all 168, or a new sweep. The pre-registered robustness runs already exist (λ = 3, λ = 8, 61 × 61, four carbon-factor corners). The manuscript's job is to put the boundary in the abstract and to delete every sentence the CSV marks as false.

## Order of work before a draft

1. Write the 85 mm / 260 mm trial table from `batch_all_meta.json` into the results section. Draft the abstract from that table, Fig. 2 and Fig. 6.
2. Write the mechanical-model box, including V2's failed deflection test and the S4 fallback.
3. Align the formwork, Michiels, ShellLab and DOI sentences with the files named above. Author confirms the four code copies and IASS (1979), and fills the check column in `paper/numbers.md`.
4. Draw the graphical abstract from existing JSON. Check double-spaced length against 30 pages after the supplement split.
5. Run `pytest` once and paste the CalculiX version into the data statement with DOI `10.5281/zenodo.24281917`.
