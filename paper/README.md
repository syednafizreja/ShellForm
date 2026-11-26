# paper

The *Structures* preprint is `main.tex`, with `refs.bib` and `main.pdf`. The folder also holds the number ledger and the tables. Editorial Manager files are in `submission/`.

| Path | What it is | Built by |
| --- | --- | --- |
| `main.tex`, `refs.bib`, `main.pdf` | The preprint | Tectonic, from this folder |
| `tables/*.md`, `tables/tables.json` | Tables 1-5 and S1, read from the frozen record | `python scripts/day14_paper_tables.py` |
| `tables/tableS1_all_designs.csv` | All 168 sized designs (Table S1) | `python scripts/day14_paper_tables.py` |
| `tables/latex/*.tex` | The same tables as LaTeX (booktabs) | `python scripts/day18_manuscript_tables.py` |
| `numbers.md` | Every number reported in the paper, with the file, row and ShellBench tag it comes from | by hand, checked against `results/` |

Formwork follows `results/verify_v5_formwork.csv` (84 cells, ShellBench `v0.3.0`). `verdict_safe_for_any_formwork` is false on five cells and true on the other 79. The five are the 10 m corner shells at rise/span 0.15 and Sa 0.1, 0.2, 0.3, 0.4 and 0.5 g. On the 79 cells inside the 5 % carbon band, no positive formwork term can push a difference across 5 %. Those five cells are not safe for every formwork term.

Never edit the tables by hand: rerun the scripts. `tests/test_paper_tables.py` checks them against `results/`.
