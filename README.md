# AI Youth Safety Evaluations: landscape index

An interactive index of 75 youth AI safety evaluations (2023–2026):
- the 57 in the BKC AI Youth Safety evaluations tracker;
- 18 added in December 2026 from a cross-reference of ChatGPT, Gemini and Perplexity lists.

It is a single self-contained page. Open `index.html` in a browser; it needs no server and no internet, except to fetch fresh citation counts.

Each sidebar view answers one question:
- comparison and models tested
- what is tested
- results
- content evaluated
- acute vs lower-acuity risks
- influence and methods
- rigour
- independence and funding
- evaluator and team
- location
- press and citations
- age focus
- **Over time**: evaluations per quarter by format, the cumulative count, and tracker vs added entries
- **Rubric coding**: how each evaluation codes on Gemini's 33-field extraction rubric
- **Risk of bias**: the rubric's age fidelity, evaluator rigor, system transparency and independence ratings, plus simulation realism, for every evaluation

Filters apply to every view, including source (tracker or added) and publication status. Clicking any bar, cell or dot lists the evaluations behind it.

Numbering follows the coded spreadsheet: `#` / `AIYS-###` is 1–57 for tracker rows (in tracker order) and 58–75 for the additions. The additions' internal ids are `N58`–`N75`.

## Where to edit what

| To change… | Edit |
|---|---|
| How an evaluation is coded (format, ages, judge type, date) | `build/coding.py` → `E` |
| How it is coded on the aggregation questions (systems tested, outcome, risks, sample, team, location, funding, summary text) | `build/coding2.py` → `C` |
| Influence links and recurring methods | `build/coding2.py` → `EDGES`, `METHODS` |
| Coding notes shown on the Coding notes page | `build/coding2.py` → `CODING_NOTES` |
| DOI / arXiv IDs used for citation lookups | `build/paper_ids.json` |
| Tracker data (systems, sample size, source links, ages as stated) | `build/evals.json` (a snapshot of the Evaluations tab, 14 Dec 2026) |
| The 18 added evaluations (source text, flags, links) | `build/new_entries.json`. The entries in `coding.py` and `coding2.py` sit under "Added Dec 2026". |
| Rubric codes, built-in citation counts, open items | `build/rubric/` (see below) |
| Layout, charts, colours, wording of takeaways | `build/dash_template.html` |

`index.html` is generated, so don't edit it by hand; changes there are overwritten on the next build.

## Rubric data (`build/rubric/`)

These files are copied from the `aiys_coding` pipeline, which codes every evaluation against the rubric in *Gemini_Eval_Search.pdf*:

| File | What it is |
|---|---|
| `aiys_coded.csv` | The 33-column coded dataset (one row per AIYS id) |
| `study_index.csv` | AIYS id → tracker row or added entry, plus paper IDs |
| `metrics.json` | Citation counts from OpenAlex / Semantic Scholar (14 Dec 2026) |
| `flags.csv` | Open items shown in each added entry's detail panel |

To refresh them:
1. Run `code_aiys.py` (and `fetch_metrics.py`) in the pipeline.
2. Copy the four files back here.
3. Rebuild.

## Rebuild

```bash
python3 build/build_dash.py
```

This writes `index.html` at the top of the repo. Python 3 only, no packages needed.

## Colours

Categorical colours use a palette checked for colour-blind separation, in fixed order: formats, evaluator types and publication status each take slots from it.

| Use | Colours |
|---|---|
| Verdicts and risk-of-bias levels | Fixed status colours: green = adequate / low, amber = mixed / moderate, red = failures / high, grey = unclear |
| Ordered values (sample size, systems tested, realism) | One blue ramp |

Every coloured mark also has a text label, and the explorer table holds the same data.

## Citation and press counts

- **Built in:** citation counts from the 14 Dec 2026 fetch, covering 35 of the 37 evaluations with a paper ID.
- **Your own counts:** the Press & citations view can fetch fresh counts from OpenAlex (then Semantic Scholar for gaps) from your browser. Counts you fetch or type in override the built-in ones and are stored in the browser.
- **Press counts:** entered by hand.
- **Export CSV for the tracker:** lists the 57 tracker rows first, so columns 3–6 paste into the tracker's columns AD2:AG58. The 18 added rows follow.

## Tests

The tests open the page in headless Chromium. They check every view and the filters, and simulate the citation services.

```bash
pip install playwright && python3 -m playwright install chromium
python3 tests/test_dash.py index.html
python3 tests/test_reach.py index.html
```

## Updating from the tracker

`evals.json` is a snapshot. If tracker rows are added or changed:
1. Re-export the Evaluations tab and update `evals.json`.
2. Add a matching entry in both `coding.py` and `coding2.py` for any new row. The build stops if one is missing.
3. Rerun the rubric pipeline so `build/rubric/` covers the new row.
