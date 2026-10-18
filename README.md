# Srini's Learning Hub

A single-page learning hub for **AI/ML, LLMs, Data Engineering and DSA**, hosted on GitHub Pages.

**Live site:** https://srinugsr2020.github.io/learning-hub/

## Features

- Curated resource library with track/level/type filters, search and saved progress
- Roadmaps for each track
- Daily challenge (SQL, PySpark, Python, ML, LLM, DSA) with solutions
- Interview quiz with explanations
- "Find the bug" troubleshooting scenarios
- Architecture library (batch, streaming, lakehouse, ML platform, RAG, agents)
- DSA pattern cheat sheet
- Live list of my GitHub repositories

## Editing content

Everything lives in `index.html`. Add items to the arrays in the `<script>` block:
`RESOURCES`, `ROADMAPS`, `CHALLENGES`, `QUIZ`, `BUGS`, `ARCHITECTURES`, `PATTERNS`.

## Run locally

Open `index.html` in a browser, or run `python -m http.server` and visit http://localhost:8000.
