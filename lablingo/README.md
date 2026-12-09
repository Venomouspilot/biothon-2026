# LabLingo: Medical Report Analyzer (RAG, research only)

**Biothon 2026, Build with AI Buildathon (AI Wing Lab, IIMT University). Problem 01.**

LabLingo takes a sample lab report and explains each test in plain language. Every sentence is cited to
MedlinePlus (U.S. National Library of Medicine). It explains terms only: it never diagnoses and never
recommends treatment.

## Open the demo (no installation needed)

Double-click **`LabLingo.html`**. It runs fully offline in any browser. Nothing is uploaded anywhere.

## What it does

| Tab | What you can do |
|---|---|
| My report | Add a report first (choose a .txt file, drop it in, or type/paste it), or try one of 4 synthetic examples. Big numbered steps show where you are. Tap any test to see what it is, why it's tested, where the value sits against the printed range, what results outside the range can generally mean, questions to ask a doctor, and numbered sources |
| Ask a question | Ask a question in your own words. Answers come only from the trusted library, with sources. Unknown topics get "not in the library"; diagnosis and treatment questions are refused |
| How it works | The RAG pipeline, live test results, the source list and limitations |

## How it works (RAG without hallucination)

1. **Read.** Each report line is split into test name, result, unit and reference range. Names are matched
   against 274 known spellings (for example SGPT = ALT, HbA1c = A1C).
2. **Retrieve.** A BM25 search engine ranks 143 short passages written from 33 MedlinePlus pages.
3. **Compose.** The explanation is assembled only from retrieved passages, each keeping its citation.
   The one computed sentence compares the value with the range printed on the report.
4. **Guard.** Diagnosis and treatment questions are refused. If the library has no good match, LabLingo
   says so instead of guessing.

Generation is extractive (it reuses retrieved passages rather than writing new sentences). That is a
deliberate choice: it guarantees every sentence is traceable to a trusted source.

## Test results (run live in the page)

| Check | Result |
|---|---|
| Sample report lines read correctly | 34 / 34 |
| Correct passage ranked first (BM25 hit@1) | 34 / 34 |
| Term questions answered from the right term | 30 / 30 |
| Out-of-library questions abstained | 8 / 8 |
| Diagnosis and treatment questions refused | 11 / 11 |

Honesty note: 31 questions were written before building. 18 more were written afterwards as fresh
questions; LabLingo got 16 of 18 before two safety-wording fixes, and all 49 pass now.

## Rebuild (optional)

Needs Python 3.10+. No packages required.

```bash
python src/kb.py      # writes web/kb.json (knowledge base, samples, test questions)
python src/build.py   # writes LabLingo.html
```

## Project structure

```
LabLingo.html        the finished app (open this)
src/kb.py            knowledge base: sources, terms, passages, sample reports, test questions
src/build.py         builds the single-file app
web/template.html    app source (HTML, CSS, JavaScript: parser, BM25, composer, guardrails, tests)
web/kb.json          generated knowledge base
tests/               automated browser test (Playwright)
```

## Easy to use

Built with older users in mind: large text and buttons, short labels, three numbered steps that highlight as you go, a "Larger text" button, and plain words like "Higher than range".

## Limitations

- Covers 44 common terms; anything else gets "not in the library".
- Extractive explanations read a little formally, but nothing is invented.
- One test per line; scanned PDFs and photos are not supported.
- Reference ranges come from the report; labs differ.
- English only. Sample and synthetic reports only.

## Sources

All passages are paraphrased from MedlinePlus pages (public U.S. government health information). The full
list with links is in the app's "How it works and testing" tab and in `src/kb.py`.
