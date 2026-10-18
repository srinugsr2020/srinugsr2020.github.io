# Learning Hub

A single-page learning hub for **AI/ML, LLM Foundations, RAG & Search, Agentic AI, Data Engineering and DSA**, hosted on GitHub Pages.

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
- Projects & portfolio: featured projects (edit FEATURED_PROJECTS in index.html), my repos vs forks with search/filter/sort, GitHub stats with 1-hour caching, a portfolio tracker for the 24 roadmap milestone projects, and an interview-ready README template

- Colour themes: Paper (default, warm light), Daylight, Graphite, Midnight, Forest and Espresso — switch from the nav bar; the choice is saved per browser
- Progress is saved in your browser (localStorage) and validated on load; if storage is blocked (e.g. private mode), the site still works and shows a one-time notice
- Keyboard and screen-reader friendly: labelled controls, focus kept on re-render, shuffled answer options, and a scrollable nav on mobile

## Editing content

Everything lives in `index.html`. Add items to the arrays in the `<script>` block:
`RESOURCES`, `YOUTUBE_PICKS`, `ROADMAPS`, `CHALLENGES`, `QUIZ`, `BUGS`, `ARCHITECTURES`, `PATTERNS`.
Resources default to `Free`; add `cost: "Freemium"` or `cost: "Paid"` when needed, and `topic: "..."` to group a resource under a topic.

The **About me** block is the `<header class="about">` near the top of `index.html`. To use a photo instead of the initials, upload `me.jpg` next to `index.html` and replace `SG` inside `<div class="avatar" …>` with `<img src="me.jpg" alt="Srinivasa Rao Gajula" />`.

## Run locally

Open `index.html` in a browser, or run `python -m http.server` and visit http://localhost:8000.
