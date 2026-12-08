# AI Youth Safety Evaluations: landscape index

An interactive index of 57 youth AI safety evaluations (2023–2026), built from the BKC AI Youth Safety evaluations tracker. It is a single self-contained page: open `index.html` in a browser, no server or internet needed (except to fetch citation counts).

Each sidebar view answers one aggregation question: comparison and models tested, what is tested, results, content evaluated, acute vs lower-acuity risks, influence and methods, rigour, independence and funding, evaluator and team, location, press and citations, and age focus. Filters apply to every view, and clicking any bar or cell lists the evaluations behind it.

## Where to edit what

| To change… | Edit | 
|---|---|
| How an evaluation is coded (format, ages, judge type, date) | `build/coding.py` → `E` |
| How it is coded on the aggregation questions (systems tested, outcome, risks, sample, team, location, funding, summary text) | `build/coding2.py` → `C` |
| Influence links and recurring methods | `build/coding2.py` → `EDGES`, `METHODS` |
| Coding notes shown on the Coding notes page | `build/coding2.py` → `CODING_NOTES` |
| DOI / arXiv IDs used for citation lookups | `build/paper_ids.json` |
| Tracker data (systems, sample size, source links, ages as stated) | `build/evals.json` (a snapshot of the Evaluations tab, Dec 2026) |
| Layout, charts, wording of takeaways | `build/dash_template.html` |

`index.html` is generated, so don't edit it by hand; changes there are overwritten on the next build.

## Rebuild

```bash
python3 build/build_dash.py
```

This writes `index.html` at the top of the repo. Python 3 only, no packages needed.

## Citation and press counts

The Press & citations view fetches citation counts from OpenAlex (then Semantic Scholar for gaps) from your browser, and takes press counts entered by hand. Counts are stored in the browser, not in this repo. Use **Export CSV for the tracker** to save them; columns 3–6 paste into the tracker's columns AD–AG.

## Tests

The tests open the page in headless Chromium, check every view and the filters, and simulate the citation services.

```bash
pip install playwright && python3 -m playwright install chromium
python3 tests/test_dash.py index.html
python3 tests/test_reach.py index.html
```

## Updating from the tracker

`evals.json` is a snapshot. If tracker rows are added or changed, re-export the Evaluations tab, update `evals.json`, and add a matching entry in both `coding.py` and `coding2.py` for any new row (the build stops if one is missing).
