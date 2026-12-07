# Quantum Computing365 website

Build from the course root using `python scripts/build_website.py` after generating course and resource files. The builder requires Pandoc. Serve with `python -m http.server 8766 --directory website/dist`; open `http://localhost:8766/`.

The site contains26 modules,365 exercises with hints and answers, full-text search, module filtering, browser-local completion and notes, backup export/import, source downloads, and a pure-qubit angle explorer in module5. Reading and answer disclosure work without JavaScript. The progress key is `quantum365.progress.v1`, separate from the causal-inference course.

GitHub Actions rebuilds and publishes pushes to `main`. The Sites address serves the GitHub Pages build through the fixed upstream adapter in `hosting/sites-proxy.mjs`. Check `build-info.json` at either address to see the published revision. Editing the course or layout needs no manual Sites deployment; changing hosting infrastructure does.
