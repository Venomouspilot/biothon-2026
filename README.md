# LabLingo: lab reports in plain language

**Biothon 2026, Build with AI Buildathon (AI Wing Lab, IIMT University). Problem 01: Medical Report Analyzer using RAG.**

LabLingo takes a sample lab report and explains each test in plain language. Every sentence is cited to
MedlinePlus (U.S. National Library of Medicine). It explains terms only: it never diagnoses and never
recommends treatment.

## Try it

- **Online:** if GitHub Pages is turned on for this repository, open `https://<your-username>.github.io/biothon-2026/`.
- **Offline:** download this repository and double-click `lablingo/LabLingo.html`. No installation and no internet needed.
- **Test report:** click "Choose a file" and pick `lablingo/sample/LabLingo_test_report.txt` (a made-up report).

## Highlights

- Add your own report first (choose a .txt file, drop it in, or type it), or try one of 4 sample reports
- Built for older users: big numbered steps, large text and buttons, and a "Larger text" button
- 44 lab terms and 143 short passages written from 33 MedlinePlus pages, searched with BM25 (the "R" in RAG)
- Every sentence shown is a retrieved passage with a numbered source, so nothing is invented
- Reads common Indian report spellings (Haemoglobin, SGPT, S. Creatinine, HDL-C)
- Refuses diagnosis and treatment questions; says "not in the library" instead of guessing
- Live test set: 49 of 49 questions handled correctly, 34 of 34 sample report lines read correctly

Full details, how it works, limitations and sources are in [`lablingo/README.md`](lablingo/README.md).

## Rebuild from source (optional)

```bash
cd lablingo
python src/kb.py && python src/build.py
```

No packages are needed. Python 3.10 or newer.

## Important

For learning and research only. LabLingo does not diagnose and gives no personal health advice.
Use sample or made-up reports, never real patient records.
