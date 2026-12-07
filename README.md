# Quantum Computing: 365 exercises

[Study online](https://quantum-computing-365-course.ovalparrot4.chatgpt.site/) · [GitHub Pages mirror](https://orbitfold.github.io/quantumcomputingcourse/) · [Publication status](https://github.com/orbitfold/quantumcomputingcourse/actions/workflows/publish.yml)

A progressive course with **365 original exercises**: 26 modules of fourteen exercises plus an audited final project. Begin with complex numbers and linear algebra, then learn states, measurements, circuits, quantum algorithms, noise, error correction, and selected modern methods.

**Start with [the study guide](START_HERE.md), then [module 1](course/01.md).**

- [Course map](COURSE_MAP.md): sequence and exercise ranges.
- [Reading and video guide](RESOURCES.md): free texts, YouTube lectures, research papers, and optional paid books.
- [Notation](NOTATION.md): basis order, gates, measurement, and noise conventions.
- [Python setup](SETUP.md): reproducible local simulations using NumPy.
- [Learning design](PEDAGOGY.md): retrieval, feedback, spaced practice, and evidence limits.
- [Validation](VALIDATION.md): checks performed and their scope.

M exercises require mathematical reasoning; P exercises require Python; E exercises can be solved by hand or in Python. A proof remains a proof task even if code checks examples. No quantum hardware account or paid resource is required. Completion builds broad competence and a basis for specialist study; it cannot guarantee exhaustive research mastery.

## Updating the website

Every push or merge to `main` checks the course, builds the HTML, and publishes GitHub Pages. The original Sites address serves that published build automatically. Allow a few minutes after the workflow succeeds and refresh your page. Failed checks leave the last successful release online. Pull requests run checks without publishing.

Edit `content/foundations.json` (modules 1–9), `content/algorithms.json` (10–18), `content/advanced.json` (19–26), and `content/capstone.json` for exercises, hints, answers, and teaching notes. Edit the matching resource JSON files for resource links. Edit root Markdown guides directly, except generated `COURSE_MAP.md` and `RESOURCES.md`; the resource-guide introduction is maintained in `scripts/build_resources.py`. The `course/`, numbered `solutions/`, and `data/exercises.json` files are generated; edits there are overwritten during publication.

Edit `website/assets/` for styles and browser interactions and `scripts/build_website.py` for page layout. The adapter in `hosting/sites-proxy.mjs` has a fixed Pages address; changing that adapter or renaming the repository requires a separate Sites deployment. Ordinary course and website changes do not.

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python scripts/build_resources.py
python scripts/build_course.py
python scripts/check_course.py
python -m unittest discover -s tests
python -m solutions.capstone_reference
python scripts/build_website.py
python scripts/check_website.py
python -m http.server 8766 --directory website/dist
```

Install Pandoc separately as explained in the setup guide. The publishing workflow executes additional numerical audits in `content/*_checks.py`.

Personal `progress.csv`, work files, virtual environments, and browser notes are not committed. The generator creates a blank tracker when none exists and never overwrites an existing tracker. Website downloads use a fresh blank tracker. Browser backups include a course identifier to prevent accidentally importing causal-inference progress into this course.

Original exercises and teaching notes are included here; linked third-party books, videos, and papers retain their authors' rights and are not redistributed. Publication uses GitHub's built-in workflow token, with no personal credential committed. The website's `build-info.json` records its deployed revision.
