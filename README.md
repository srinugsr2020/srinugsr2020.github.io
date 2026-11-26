# Learning Hub

A learning hub for **AI/ML, LLM Foundations, RAG & Search, Agentic AI, Data Engineering and DSA**, hosted on GitHub Pages.

**Live site:** https://srinugsr2020.github.io/

## Features

- Curated resource library with track/topic/level/type/cost filters, Free/Freemium/Paid tags, search and saved progress
- Data Engineering grouped by topic: SQL, Python, Spark, Databricks & Delta Lake, Streaming, Orchestration & dbt, Azure & Fabric, Cloud (AWS & GCP), Data Modeling, Projects, Interview Prep, YouTube Channels, Books, Repositories, Blogs & Podcasts
- Every track is grouped by topic (e.g. RAG: vector databases, hybrid search, GraphRAG, Azure AI Search; Agentic AI: MCP, Microsoft Agent Framework, evaluation, safety)
- My YouTube picks: the YouTube channels I'm subscribed to, with avatar, track filter, and one-click Videos / Subscribe buttons (edit `YOUTUBE_PICKS` in index.html — one entry per channel handle)
- Roadmaps: career paths (Data Engineer, ML Engineer, AI/GenAI Engineer, AI Data Engineer), an hours-per-week planner, and per-step skill checklists, starter resources, milestone projects, readiness checks and interview focus
- Daily challenge: 52 interview-style problems across all tracks with Easy/Medium/Hard levels, progressive hints, solutions, complexity, follow-up questions, practice links, solved tracking, streaks and a 30-day activity strip
- Interview quiz: 94 questions (multiple choice, select-all, true/false, code-output) with Practice, Timed mock and Review-mistakes modes, round settings, results with per-topic breakdown and answer review, mastery stats, "learn more" links and keyboard shortcuts
- Find the bug: 36 interactive production scenarios with evidence, click-the-buggy-line, root-cause choice, fix diff, prevention tips and an interview (STAR) story
- Architecture library: 19 designs across all tracks (incl. classic system design) with Mermaid diagrams, requirements, Azure/AWS/open-source component tables, trade-offs, failure modes, cost drivers, interview questions, and a practice mode with notes and a self-check rubric
- DSA patterns: 22 patterns with signals, tested Python templates, complexity, pitfalls, worked examples and 101 tracked LeetCode problems; a 30-problem "Which pattern?" trainer; a decision flowchart; and a complexity + Python-idioms quick reference
- [Coding interview practice](practice/index.html): a sequenced Python study path with standalone topic pages, three-approach worked lessons, a searchable exercise archive, and separate SQL and system design roadmaps
- Projects & portfolio: featured projects (edit FEATURED_PROJECTS in index.html), my repos vs forks with search/filter/sort, GitHub stats with 1-hour caching, a portfolio tracker for the 24 roadmap milestone projects, and an interview-ready README template

- Colour themes: Paper (default, warm light), Daylight, Graphite, Midnight, Forest and Espresso — switch from the nav bar; the choice is saved per browser
- Progress is saved in your browser (localStorage) and validated on load; if storage is blocked (e.g. private mode), the site still works and shows a one-time notice
- Keyboard and screen-reader friendly: labelled controls, focus kept on re-render, shuffled answer options, and a scrollable nav on mobile

## Editing content

Home-page content lives in `index.html`. Add items to the arrays in the `<script>` block:
`RESOURCES`, `YOUTUBE_PICKS`, `ROADMAPS`, `CHALLENGES`, `QUIZ`, `BUGS`, `ARCHITECTURES`, `PATTERNS`.
Resources default to `Free`; add `cost: "Freemium"` or `cost: "Paid"` when needed, and `topic: "..."` to group a resource under a topic.

The **About me** block is the `<header class="about">` near the top of `index.html`. To use a photo instead of the initials, upload `me.jpg` next to `index.html` and replace `SG` inside `<div class="avatar" …>` with `<img src="me.jpg" alt="Srinivasa Rao Gajula" />`.

The practice catalog lives in `_practice/catalog.py`; worked lesson text and runnable examples are in `_practice/lessons.py` and the matching Python files. After edits, run `python3 -B _practice/build.py` and include the regenerated `practice/*.html` files. `python3 -B _practice/build.py --check` checks that those pages are current. Add `--source-repo /path/to/dsa_problems` to audit every tracked Python file and unpublished guide listing at the pinned archive revision. GitHub Pages serves the generated HTML, CSS, and JavaScript directly; Python is only needed to regenerate or audit the pages.

To refresh validated worked editions and category paths from `dsa_problems`, run `python3 -B _practice/build.py --import-dsa /path/to/dsa_problems --dsa-revision FULL_COMMIT_SHA` from the website checkout. Use a published DSA commit. The builder reads its `practice_manifest.json`, snapshots the code in `_practice/dsa_snapshot.json`, and pins the new source links to that commit while keeping links to the original archive. Omit `--dsa-revision` to preview a local DSA worktree without linking to unpublished files. Future renders need only the website checkout.

## Run locally

Open `index.html` in a browser, or run `python3 -m http.server` and visit http://localhost:8000. The practice index is at `/practice/index.html`.
