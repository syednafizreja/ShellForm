# Clause checklist

Confirm each item in your own copy of the code or the paper. Two minutes. The sentence is the one in `paper/main.tex`. ShellForm does not supply these values. They are cited as ShellBench records them.

## Codes and the two papers

1. GB 50010-2010 (2015), clause 4.1.5. Value in the table: Poisson's ratio 0.2.
   - "Poisson's ratio is the value ShellBench records against GB 50010-2010 (2015 edition), clause 4.1.5."
   - Table: "GB 50010-2010 (2015), cl. 4.1.5".

2. GB 55002-2021, clause 4.3.2. Value in the table: seismic combination 1.3 G_E + 1.4 E_h.
   - "The seismic combination is the factor pair ShellBench records against GB 55002-2021, clause 4.3.2."
   - Table: "GB 55002-2021, cl. 4.3.2".

3. GB 50011, T_g = 0.35 s. The manuscript does not name a clause number.
   - "The period T_g is the ShellBench anchor, read in the setting of the seismic code."
   - Table source column: "ShellBench anchor period", value 0.35 s.
   - Scope box: "baseline T_1 reaches 0.308 s against T_g = 0.35 s."
   - `refs.bib` titles the code GB 50011-2010 and gives the year 2010. It does not say 2016. Confirm the anchor, and the edition, in your copy.

4. GB/T 51366-2019. Table values: C40 concrete 340 kgCO2e/m3, HRB400 steel 2.34 kgCO2e/kg.
   - "Carbon is modules A1-A3 for concrete and bar steel, per square metre of plan, at the GB/T 51366-2019 factors in Table 2."
   - The decision-rule paragraph names the same standard for the 5% comparison.

5. ACI 318.2-14, clause 3.1.8.
   - "ACI 318.2-14 requires that instability of a thin shell be precluded and gives no numerical factor."
   - The factor of 5 is not taken from this clause. Confirm the clause text.

6. IASS 1979, Recommendations for Reinforced Concrete Shells and Folded Plates.
   - "The factor of 5 follows the reduction-factor approach for reinforced concrete shells in the IASS recommendations."
   - No clause number is printed. Confirm the recommendation in the 1979 text. The bib entry has no DOI.

7. Dulacska and Kollar 1995, Table 3. DOI 10.1016/0263-8231(95)00019-A matched Crossref for the article (Thin-Walled Structures, 23, 313-321, 1995). The table itself was not re-read here.
   - "Dulacska and Kollar give a safety factor from 1.50 to 3.00 that rises with slenderness (their Table 3)."
   - The next sentence treats 3.0 as that factor and gets the limits 3, 5 and 8 from 3.0 / 1.0, 3.0 / 0.6 and 3.0 / 0.375. Those three quotients are arithmetic in the paper, not a second table.
   - Same paragraph: accidental imperfection amplitudes of one quarter to three quarters of the wall thickness. Confirm the pages in your copy. They are not printed in the manuscript.

Also in the same table, with no clause number: roof live load 0.5 kPa, "read against the load code" (GB 50009-2012 in the bib). Confirm the clause if you want one named.

## Numbers to glance at

These match `paper/audit/FACTS.md`, `paper/audit/RISK_CLOSURES.md`, or Table 5, which those notes point at.

- 79 of 84 inside 5%. 77 share a thickness. Two 20 m corner pairs, rise/span 0.10, move 265 mm to 260 mm, carbon -1.93% and -1.99%.
- Five crossings: 10 m corners, rise/span 0.15, Sa 0.1 to 0.5 g. Gravity at 85 mm has lambda_1 = 4.978497 and fails. Seismic-aware factors 5.015647, 5.043591, 5.051928, 5.045256, 5.027792, and 4.999365 at 0.6 g. Carbon about -5.48% to -5.67%.
- Buckling governs 84 of 84 corners. The 50 mm floor governs 84 of 84 edges.
- Headline scope holds in 4 of 10 cells on the 10 m baseline and in 0 of 10 on the 20 m baseline, at lambda 3, at lambda 8, and on the 61 by 61 network (Table 5).
- The abstract and the conclusions now say that crossing "holds in 0 of 10" cells. The previous wording, "absent from 0 of 10", reversed the count.
- Formwork: `verdict_safe_for_any_formwork` is false on those same five cells. The five area ratios in the formwork table are the unrounded values in `RISK_CLOSURES.md`.

Not restated as a single range in the audit notes. They are in the manuscript. Check them in `paper/numbers.md` before you rely on them in a reply to a reviewer.

- Over all 84 corner designs, carbon at a limit of 3 divided by baseline carbon spans 0.732 to 0.826, and at a limit of 8 it spans 1.219 to 1.295. The gravity-at-Sa-0 ranges 0.736 to 0.812 and 1.220 to 1.295 are in the audit notes.
- "The seismic-aware cost of resilience spans -5.7% to +1.5%." The strategy-ratio upper end +1.4% matches the audit maximum +0.014441. The +1.5% end is not in the audit notes.
- On the 61 by 61 paragraph: carbon ratio 1.000 to 1.026 against the baseline, maximum T_1 0.318 s, and corner factors move by at most 2.0% at equal thickness. Table 5 does confirm the 1.5% and 2.6% paired differences and the thickness-change counts 5 and 12.

Abstract rounding: compression is written 0.51, which is the figure rounding of the peak 0.505. Deflection in the abstract is 0.285. The figure text says at most 0.28 of span/300. Both peaks are in the audit notes.

## References

Checked 27 Nov 2026 against the Crossref REST API, and the two software records against the Zenodo API.

- Every journal DOI in `refs.bib` returned a Crossref record whose year, volume, pages and title agree with the bib entry. Standards, the IASS 1979 recommendations, the Zoelly 1915 thesis, the 2014 Routledge book and Block and Ochsendorf 2007 have no DOI in the bib. That is absence, not a made-up DOI. Block 2007 is volume 48, number 3, pages 167-173, with the note "December, n. 155". Confirm that issue if you have it.
- Nuh, Oval and Orr 2025 had no page range on Crossref. The article number is 8. `pages = {8}` was added so the locator is not blank.
- Caycedo Garcia and co-authors: online 17 Dec 2024, print August 2025, volume 26, issue 4, pages 3852-3871. The bib year 2025 is the print year. Crossref splits the surname as Garcia. The bib uses Caycedo Garcia. Confirm the byline on the article.
- Perez Vega and co-authors 2026: Crossref has the title and the year, and no volume, issue or pages. None were invented.
- Bletzinger, Wüchner, Daoud and Camprubí 2005 matched Crossref, including the given name Fernaß.
- ShellForm v0.2.0 DOI 10.5281/zenodo.24281917 is the Zenodo version record (published 2026-11-16). Concept DOI 10.5281/zenodo.24084110 resolves to that version. v0.1.0 remains 10.5281/zenodo.24084111.
- ShellBench concept DOI 10.5281/zenodo.23851675 is real. On this date it resolves to ShellBench v1.0.0, DOI 10.5281/zenodo.24279743, not to git tag v0.3.0. The bib note already says the runs use git tag v0.3.0. Do not click the concept DOI and treat v1.0.0 as the factors in this paper. v0.1.0 remains 10.5281/zenodo.23851676.

## Clean copy

- No Unicode em dash in `main.tex`. The class date is empty, and the title-page footer is "Preprint submitted to Structures" with no date. Years that name a code or a paper stay in the text. They are not a submission date.
- PDF `CreationDate` and `ModDate` are stripped on `paper/submission/em_latex/main.pdf` after the Tectonic build. The same keys are not a reason to delete 2010 or 2015 from the prose.
- Citation keys in `main.tex` are the 42 entries in `refs.bib`. The build is the check that none is undefined.
