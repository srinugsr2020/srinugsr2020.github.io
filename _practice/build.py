"""Render and audit the static practice pages. No site build step is required."""

import argparse
from collections import Counter
from dataclasses import dataclass, field
from html import escape
from io import StringIO
import keyword
from pathlib import Path, PurePosixPath
import re
import subprocess
import tokenize
from urllib.parse import quote

from catalog import (
    ARCHIVE, GUIDE, GUIDE_ENTRIES, PACKAGES, PATTERNS, SOURCE_REV, SOURCE_URL,
    TOPICS, TUTORIALS, TUTORIAL_DEMOS,
)
from dsa_snapshot import import_from, load
from lessons import LESSONS


HERE = Path(__file__).resolve().parent
OUTPUT = HERE.parent / "practice"
DIFFICULTIES = ("Easy", "Medium", "Hard", "Unrated")
THEMES = ("Paper", "Daylight", "Graphite", "Midnight", "Forest", "Espresso")
CHAPTERS = ("Two pointers", "Hash maps & sets", "Linked lists", "Fast & slow pointers",
            "Sliding windows", "Binary search", "Stacks")
GUIDE_SECTIONS = {
    "lists": "Lists Practice", "strings": "Strings Practice", "dictionary": "Dictionaries Practice",
    "sets": "Sets Practice", "tuples": "Tuples Practice",
}
KINDS = {"worked": "Worked lesson", "legacy": "Legacy reference", "unpublished": "Unpublished listing"}


@dataclass
class Exercise:
    id: str
    pattern: str
    title: str
    prompt: str
    files: tuple = ()
    guide: list = field(default_factory=list)
    lesson: dict = None
    review: dict = None
    organized_paths: dict = field(default_factory=dict)
    published_revision: str = None

    @property
    def kind(self):
        if self.lesson:
            return "worked"
        return "legacy" if self.files else "unpublished"

    @property
    def difficulties(self):
        if self.review:
            return [self.review["difficulty"].capitalize()]
        labels = {difficulty(path) for path in self.files or self.guide}
        return [label for label in DIFFICULTIES if label in labels]


def difficulty(path):
    parts = PurePosixPath(path).parts
    label = parts[1] if parts[0].startswith("Chapter") else parts[-1].split("_", 1)[0]
    return label.capitalize() if label.capitalize() in DIFFICULTIES else "Unrated"


def exercises():
    cards = {}
    for ident, pattern, title, prompt, *files in ARCHIVE:
        if ident in cards or not files:
            raise ValueError(f"Duplicate or sourceless archive card: {ident}")
        cards[ident] = Exercise(ident, pattern, title, prompt, tuple(files))
    for path, ident, *metadata in GUIDE_ENTRIES:
        if metadata:
            if ident in cards:
                raise ValueError(f"Duplicate guide card: {ident}")
            cards[ident] = Exercise(ident, *metadata)
        cards[ident].guide.append(path)
    if any(entry.pattern not in PATTERNS for entry in cards.values()):
        raise ValueError("An exercise maps to an unknown pattern.")
    return cards


def equal_inventory(expected, actual, label):
    expected, actual = Counter(expected), Counter(actual)
    if expected != actual:
        raise ValueError(f"{label}: missing {dict(expected - actual)}; extra {dict(actual - expected)}")


def verify_source(repo, cards):
    def git(*args):
        return subprocess.check_output(["git", "-C", str(repo), *args], text=True, encoding="utf-8")

    paths = git("ls-tree", "-r", "--name-only", "-z", SOURCE_REV).strip("\0").split("\0")
    scripts = [path for path in paths if path.endswith(".py")]
    mapped_files = [path for card in cards.values() for path in card.files]
    equal_inventory(scripts, [*mapped_files, *PACKAGES, *TUTORIALS], "Tracked Python paths")

    guide = git("show", f"{SOURCE_REV}:{GUIDE}")
    headings = re.findall(r"^### (.+)$", guide, re.M)
    rows = re.findall(r"^\| \[[^]]+\.py\]\(practice/([^)]+)\) \|([^\n]*)", guide, re.M)
    listed = [path for path, _ in rows]
    equal_inventory(listed, [path for card in cards.values() for path in card.guide], "Guide listing paths")
    for path, rest in rows:
        if f"data structures/practice/{path}" in paths:
            raise ValueError(f"Guide entry is no longer unpublished: {path}")
        label = rest.split("|", 1)[0].strip()
        if difficulty(path) != (label if label in DIFFICULTIES else "Unrated"):
            raise ValueError(f"Guide difficulty does not match the catalog: {path}")
        if GUIDE_SECTIONS[path.split("/", 1)[0]] not in headings:
            raise ValueError(f"Guide section not found for: {path}")
    print(f"Accounted for {len(scripts)} Python files: {len(mapped_files)} exercise sources, "
          f"{len(TUTORIALS)} tutorials, {len(PACKAGES)} package markers; {len(rows)} unpublished guide paths.")


def inline(text):
    return "".join(f"<code>{escape(part)}</code>" if i % 2 else escape(part)
                   for i, part in enumerate(text.split("`")))


def link(href, label, attrs=""):
    return f'<a href="{escape(href)}"{attrs}>{escape(label)}</a>'


def source_link(path, label, anchor="", revision=None):
    base = SOURCE_URL if not revision else SOURCE_URL.replace(SOURCE_REV, revision)
    return link(f"{base}{quote(str(path))}{anchor}", label)


def badges(difficulties, kind):
    labels = [f'<span class="badge {diff.lower()}">{diff}</span>' for diff in difficulties]
    labels.append(f'<span class="badge {kind}">{KINDS[kind]}</span>')
    return f'<div class="badges">{"".join(labels)}</div>'


def page(title, description, body, index=False):
    options = "".join(f'<option value="{name.lower()}">{name}</option>' for name in THEMES)
    current = ' aria-current="page"' if index else ""
    return f"""<!doctype html>
<!-- Generated by _practice/build.py. Edit the catalog or renderer instead. -->
<html lang="en" data-theme="paper">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="description" content="{escape(description)}">
  <title>{escape(title)} | Learning Hub</title>
  <link rel="stylesheet" href="../assets/hub-theme.css">
  <link rel="stylesheet" href="practice.css">
  <script src="practice.js"></script>
</head>
<body>
  <a class="skip" href="#main">Skip to content</a>
  <header class="site-header">
    <div class="wrap topbar">
      <a class="brand" href="../index.html">Learning <span>Hub</span></a>
      <nav class="site-nav" aria-label="Learning Hub">
        <a href="index.html"{current}>Coding practice</a>
        <a href="../index.html#dsa">DSA patterns</a>
      </nav>
      <label id="theme-control" class="theme" hidden>Theme <select id="theme">{options}</select></label>
    </div>
  </header>
{body}
  <footer class="site-footer"><div class="wrap"><a href="../index.html">Learning Hub</a> <span aria-hidden="true">&middot;</span> <a href="index.html">Practice index</a></div></footer>
</body>
</html>
"""


def lesson_topic(lesson, cards):
    return PATTERNS[cards[lesson["related"]].pattern][0]


def topic_kind(cards, lessons):
    if lessons or any(card.kind == "worked" for card in cards):
        return "Worked lessons", "worked"
    if any(card.files for card in cards):
        return "Legacy practice", "legacy"
    if cards:
        return "Roadmap + unpublished listings", "unpublished"
    return "Roadmap only", "unpublished"


def topic_card(number, cards, lessons):
    slug, title, lead, _ = TOPICS[number - 1]
    status, style = topic_kind(cards, lessons)
    tally = Counter(card.kind for card in cards)
    tally["worked"] += len(lessons)
    counts = [f"{tally[kind]} {label}" for kind, label in
              (("worked", "worked"), ("legacy", "legacy"), ("unpublished", "unpublished")) if tally[kind]]
    track = f"Python {number:02}" if number <= 8 else ("SQL track" if number == 9 else "Supplement")
    count_markup = f'<span class="topic-count">{" &middot; ".join(counts)}</span>' if counts else ""
    return f"""      <li><a class="topic-card" href="{slug}.html">
        <span class="topic-number">{track}</span>
        <h3>{escape(title)} <span class="arrow" aria-hidden="true">&rarr;</span></h3>
        <p>{escape(lead)}</p>
        <span class="topic-meta"><span class="badge {style}">{status}</span>{count_markup}</span>
      </a></li>"""


def index_page(by_topic, cards, lessons_by_topic):
    featured = "\n".join(f'''        <li><a href="{TOPICS[lesson_topic(lesson, cards) - 1][0]}.html#{lesson['id']}"><span class="badge {lesson['difficulty'].lower()}">{lesson['difficulty']}</span> {escape(lesson['title'])} <span aria-hidden="true">&rarr;</span></a></li>'''
                         for lesson in LESSONS)
    python_topics = "\n".join(topic_card(i, by_topic[i], lessons_by_topic[i]) for i in range(1, 9))
    other_topics = "\n".join(topic_card(i, by_topic[i], lessons_by_topic[i]) for i in range(9, len(TOPICS) + 1))
    tally = Counter(card.kind for card in cards.values())
    body = f"""  <main id="main" tabindex="-1">
    <div class="wrap">
      <div class="hero landing">
        <div>
          <p class="eyebrow">Learning Hub / Interview prep</p>
          <h1>Coding interview<br>practice</h1>
          <p class="lead">Study one pattern at a time. Try a prompt first, then compare approaches, read the code, or explore the original practice archive.</p>
          <a class="action" href="#python-topics">Browse Python topics <span aria-hidden="true">&darr;</span></a>
        </div>
        <div class="start">
          <p class="eyebrow">Start here</p>
          <h2>Start with these Python drills</h2>
          <p>Each goes from brute force to a Python library approach to an optimized solution.</p>
          <ul class="start-links">
{featured}
          </ul>
        </div>
      </div>
      <div class="inventory" aria-label="Library inventory">
        <span><strong>{len(LESSONS) + tally['worked']}</strong> worked lessons</span>
        <span><strong>{tally['legacy']}</strong> source-only exercises</span>
        <span><strong>{tally['unpublished']}</strong> guide-only prompts</span>
      </div>
      <section id="python-topics">
        <p class="eyebrow">Study path</p>
        <h2>Python topics</h2>
        <p class="muted">Follow the order to build on earlier techniques, or jump straight to the pattern you want to practice.</p>
        <ol class="topic-grid">
{python_topics}
        </ol>
      </section>
      <section>
        <p class="eyebrow">Separate tracks</p>
        <h2>Beyond Python problems</h2>
        <ul class="topic-grid">
{other_topics}
        </ul>
      </section>
      <section class="panel source-key">
        <h2>How to read the labels</h2>
        <dl>
          <div><dt>Worked lesson</dt><dd>A guided prompt, an optional hint, and runnable solutions with time and extra-space costs. When Python has no direct built-in, the middle approach shows a standard-library or idiomatic Python technique.</dd></div>
          <div><dt>Legacy reference</dt><dd>A prompt summary and archived source links, not a worked answer. When reviewed, a card shows its study difficulty and keeps original variant levels in the source paths.</dd></div>
          <div><dt>Unpublished listing</dt><dd>A prompt named in the archive guide with no published exercise file. Related listings are grouped with their matching exercises. Links go to the guide, not to missing files.</dd></div>
        </dl>
      </section>
    </div>
  </main>"""
    return page("Coding interview practice", "Browse Python interview exercises and the SQL and system design roadmaps.", body, index=True)


def related_sources(card):
    files = []
    for path in card.files:
        parts = PurePosixPath(path).parts
        location = CHAPTERS[int(parts[0][-1]) - 1] if parts[0].startswith("Chapter") else "String exercises"
        label = f"{difficulty(path)} / {location} / {parts[-1]}"
        if path in card.organized_paths:
            destination = card.organized_paths[path]
            relocated = (source_link(destination, destination, revision=card.published_revision)
                         if card.published_revision else f'<code>{escape(destination)}</code>')
            files.append(f'{relocated} &middot; {source_link(path, f"Archived copy of {parts[-1]}")}')
        else:
            files.append(source_link(path, label))
    guide = []
    for path in card.guide:
        family, filename = path.split("/")[0], PurePosixPath(path).name
        section = GUIDE_SECTIONS[family]
        anchor = "#" + section.lower().replace(" ", "-")
        guide.append(source_link(GUIDE, f"{section} / {filename}", anchor))
    return files, guide


def source_details(card):
    files, guide = related_sources(card)
    status = "Archived Python" if files else "Original guide listing (no file at the archived revision)"
    summary = f'<p class="source-heading">{status}</p>'
    summary += f'<ul class="source-links">{"".join(f"<li>{item}</li>" for item in (files or guide))}</ul>'
    if files and guide:
        items = "".join(f"<li>{item}</li>" for item in guide)
        summary += f'<p class="source-heading">Related unpublished guide listings</p><ul class="source-links">{items}</ul>'
    if card.organized_paths and not card.published_revision:
        summary += '<p class="muted">Categories show the reorganized repository paths. Links open the original, pinned archive.</p>'
    return f"""            <details>
              <summary>{'Show archive links' if files else 'Show guide links'}</summary>
              <div class="disclosure">{summary}</div>
            </details>"""


def archive_card(card):
    diffs = card.difficulties
    return f"""          <article class="exercise" id="{card.id}" data-exercise data-kind="{card.kind}" data-difficulty="{' '.join(diffs)}">
            {badges(diffs, card.kind)}
            <h4>{escape(card.title)} <a class="permalink" href="#{card.id}" aria-label="{escape(card.title)} permalink">#</a></h4>
            <p>{inline(card.review['contract'] if card.review else card.prompt)}</p>
{review_details(card)}
{source_details(card)}
          </article>"""


def review_details(card):
    if not card.review:
        return ""
    notes = "".join(f"<div><dt>{label}</dt><dd>{inline(card.review[key])}</dd></div>"
                    for key, label in (("baseline", "Brute-force starting point"),
                                       ("python", "Python helper or idiomatic variant"),
                                       ("optimized", "Optimized direction")))
    return f"""            <details>
              <summary>Show approach notes (no runnable lesson)</summary>
              <div class="disclosure">
                <dl class="review-notes">{notes}</dl>
                <p class="muted"><strong>Archive review:</strong> {inline(card.review['correctness'])}</p>
              </div>
            </details>"""


def highlight_python(source):
    starts = [0]
    for line in source.splitlines(keepends=True):
        starts.append(starts[-1] + len(line))
    styles = {tokenize.COMMENT: "comment", tokenize.STRING: "string", tokenize.NUMBER: "number"}
    spans = []
    last = 0
    for token in tokenize.generate_tokens(StringIO(source).readline):
        style = styles.get(token.type)
        if token.type == tokenize.NAME and keyword.iskeyword(token.string):
            style = "keyword"
        if style:
            start = starts[token.start[0] - 1] + token.start[1]
            end = starts[token.end[0] - 1] + token.end[1]
            spans.append(escape(source[last:start]))
            spans.append(f'<span class="py-{style}">{escape(source[start:end])}</span>')
            last = end
    return "".join(spans) + escape(source[last:])


def worked_card(lesson, cards, card=None):
    ident = lesson["id"]
    title = lesson["title"]
    diffs = card.difficulties if card else [lesson["difficulty"]]
    examples = "".join(f"<li>{inline(example)}</li>" for example in lesson["examples"])
    explanation = "".join(f"                <p>{inline(text)}</p>\n" for text in lesson.get("explanation", ()))
    approaches = "\n".join(f"""                  <li>
                    <span class="eyebrow">{escape(level)}</span>
                    <h5>{inline(label)}</h5>
                    <p>{inline(why)}</p>
                    <div class="badges complexity"><span class="badge"><strong>Time</strong> {escape(time)}</span><span class="badge"><strong>Extra space</strong> {escape(space)}</span></div>
                  </li>""" for level, label, why, time, space in lesson["approaches"])
    source = lesson["code"] if card else (HERE / f"{ident.replace('-', '_')}.py").read_text(encoding="utf-8")
    code = highlight_python(source)
    if card:
        references = source_details(card)
        if card.published_revision:
            worked_source = source_link(lesson["code_path"], "View the worked Python file on GitHub",
                                        revision=card.published_revision)
            references = f'<p class="related">{worked_source}</p>\n{references}'
    else:
        related = cards[lesson["related"]]
        references = f'<p class="related">Related <a href="#{related.id}">{escape(related.title)}</a> archive exercise.</p>'
    return f"""          <article class="exercise worked-card" id="{ident}" data-exercise data-kind="worked" data-difficulty="{' '.join(diffs)}">
            {badges(diffs, "worked")}
            <h4>{escape(title)} <a class="permalink" href="#{ident}" aria-label="{escape(title)} permalink">#</a></h4>
            <p>{inline(lesson['prompt'])}</p>
            <div class="examples"><strong>Examples</strong><ul>{examples}</ul></div>
            <details>
              <summary>Show a hint</summary>
              <div class="disclosure"><p>{inline(lesson['cue'])}</p></div>
            </details>
            <details>
              <summary>Compare three approaches &amp; reveal Python code</summary>
              <div class="disclosure">
{explanation}                <ol class="approaches">
{approaches}
                </ol>
                <div class="code-shell">
                  <div class="code-bar"><span>Python 3 &middot; complete runnable script</span><button type="button" class="copy" data-copy="{ident}-code" aria-label="Copy Python for {escape(title)}" hidden>Copy code</button></div>
                  <pre tabindex="0" aria-label="{escape(title)} Python code"><code id="{ident}-code">{code}</code></pre>
                </div>
                <p class="muted">Paste the complete script into Python 3 to run the assertions.</p>
                <p class="copy-status" role="status"></p>
              </div>
            </details>
            {references}
          </article>"""


def navigator(number):
    nav = []
    for i, (slug, title, _, _) in enumerate(TOPICS, 1):
        label = f"{i:02}" if i <= 8 else ("SQL" if i == 9 else "SD")
        current = ' aria-current="page"' if number == i else ""
        nav.append(f'<li><a href="{slug}.html"{current}><span aria-hidden="true">{label}</span>{escape(title)}</a></li>')
    return f'<nav class="topic-nav" aria-label="Study topics"><p class="eyebrow">Study topics</p><ol>{"".join(nav)}</ol></nav>'


def exercise_filters(count, groups):
    options = "".join(f'<option value="{diff}">{diff}</option>' for diff in DIFFICULTIES)
    patterns = "".join(f'<option value="{key}">{escape(label)}</option>' for key, label in groups)
    return f"""        <div class="filters" id="exercise-filters" hidden>
          <label>Search exercises <input id="exercise-search" type="search" placeholder="Title, prompt, or pattern"></label>
          <label>Pattern <select id="exercise-pattern"><option value="">All patterns</option>{patterns}</select></label>
          <label>Difficulty <select id="exercise-difficulty"><option value="">All levels</option>{options}</select></label>
          <label>Availability <select id="exercise-kind"><option value="">All types</option><option value="worked">Worked lesson</option><option value="legacy">Legacy reference</option><option value="unpublished">Unpublished listing</option></select></label>
          <p id="result-count" class="muted" role="status">{count} exercises</p>
        </div>"""


def exercise_sections(entries, cards, lessons):
    if not entries and not lessons:
        return """      <section id="exercises" class="panel">
        <p class="eyebrow">Roadmap only</p>
        <h2>Exercises</h2>
        <p>No archived exercise files or worked lessons are available for this topic yet.</p>
      </section>"""

    grouped = []
    filters = []
    if lessons:
        markup = "\n".join(worked_card(lesson, cards) for lesson in lessons)
        grouped.append(f"""        <section class="exercise-group" data-group="foundations">
          <h3>Worked lessons</h3>
          <p class="muted">Extra space means peak working space, not counting the input or output. Expected bounds for hash tables are not guaranteed under heavy collisions.</p>
{markup}
        </section>""")
        filters.append(("foundations", "Introductory lessons"))
    for pattern, (_, name) in PATTERNS.items():
        relevant = [entry for entry in entries if entry.pattern == pattern]
        if not relevant:
            continue
        ordered = sorted(relevant, key=lambda x: (DIFFICULTIES.index(x.difficulties[0]), x.title.casefold()))
        markup = "\n".join(worked_card(dict(card.lesson, id=card.id, title=card.title), cards, card)
                           if card.lesson else archive_card(card) for card in ordered)
        grouped.append(f"""        <section class="exercise-group" data-group="{pattern}">
          <h3>{escape(name)}</h3>
{markup}
        </section>""")
        filters.append((pattern, name))
    count = len(entries) + len(lessons)
    intro = ("Try the worked prompts before revealing an answer. Legacy references have no worked solution on this site."
             if lessons or any(card.lesson for card in entries) else ("Try a prompt before opening its archive links. Legacy references are not newly validated solutions."
                             if any(card.files for card in entries) else
                             "The guide lists these prompts, but no exercise files or worked lessons are published for this topic."))
    return f"""      <section id="exercises">
        <p class="eyebrow">Practice by pattern</p>
        <h2>Exercises</h2>
        <p class="muted">{intro} Unpublished listings link to the guide only.</p>
{exercise_filters(count, filters)}
{chr(10).join(grouped)}
      </section>"""


def topic_page(number, entries, cards, lessons, snapshot):
    _, title, lead, basics = TOPICS[number - 1]
    track = f"Python study path / {number:02} of 08" if number <= 8 else ("Separate track / SQL" if number == 9 else "Supplement / Design")
    status, style = topic_kind(entries, lessons)
    cues = "".join(f"<div><dt>{escape(label)}</dt><dd>{inline(body)}</dd></div>" for label, body in basics)
    def tutorial_link(path, label, anchor=""):
        revision = snapshot.get("published_revision")
        destination = snapshot.get("tutorial_paths", {}).get(path) if revision else None
        return source_link(destination or path, label, anchor, revision if destination else None)

    tutorials = [tutorial_link(path, label) for path, (topic, label) in TUTORIALS.items() if topic == number]
    demos = [tutorial_link(path, label, anchor) for path, label, anchor in TUTORIAL_DEMOS.get(number, ())]
    reading = (f'<details class="reading"><summary>Related tutorial references (not exercises)</summary>'
               f'<ul class="source-links">{"".join(f"<li>{item}</li>" for item in tutorials + demos)}</ul></details>'
               if tutorials or demos else "")
    extras = {9: ("../index.html#challenge", "Learning Hub daily challenges"),
              10: ("../index.html#architecture", "Learning Hub architecture library")}
    if number in extras:
        href, label = extras[number]
        reading += f'<p class="related">Further reading: {link(href, label)}.</p>'
    if reading:
        reading = f"          {reading}\n"
    direction = []
    for offset, prefix, rel in [(-1, "Previous", "prev"), (1, "Next", "next")]:
        i = number - 1 + offset
        if 0 <= i < len(TOPICS):
            other, label, _, _ = TOPICS[i]
            direction.append(link(f"{other}.html", f"{prefix}: {label}", f' rel="{rel}"'))
    body = f"""  <main id="main" tabindex="-1" class="wrap">
    <div class="hero topic-hero">
      <p class="crumb"><a href="index.html">Practice index</a> <span aria-hidden="true">/</span> {escape(track)}</p>
      <h1>{escape(title)}</h1>
      <p class="lead">{escape(lead)}</p>
      <span class="badge {style}">{status}</span>
    </div>
    <div class="topic-layout">
      {navigator(number)}
      <div class="topic-body">
        <nav class="jump-links" aria-label="On this page"><a href="#basics">Topic basics</a><a href="#exercises">Exercises</a></nav>
        <section class="panel basics" id="basics">
          <p class="eyebrow">Pattern recognition</p>
          <h2>Topic basics</h2>
          <dl>{cues}</dl>
{reading}        </section>
{exercise_sections(entries, cards, lessons)}
        <nav class="pager" aria-label="Adjacent topics">{"".join(direction)}</nav>
      </div>
    </div>
  </main>"""
    return page(title, lead, body)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Check that the committed HTML matches the sources.")
    parser.add_argument("--source-repo", type=Path, help="Audit against a clone of the pinned DSA archive.")
    parser.add_argument("--import-dsa", type=Path, help="Snapshot the reorganized DSA catalog and its validated worked examples.")
    parser.add_argument("--dsa-revision", help="Import a published DSA commit and link to it by full SHA.")
    args = parser.parse_args()
    if args.check and args.import_dsa:
        parser.error("--check cannot be combined with --import-dsa.")
    if args.dsa_revision and not args.import_dsa:
        parser.error("--dsa-revision requires --import-dsa.")
    cards = exercises()
    if args.source_repo:
        verify_source(args.source_repo, cards)
    snapshot = import_from(args.import_dsa, cards, args.dsa_revision) if args.import_dsa else load(cards)
    for card in cards.values():
        card.lesson = snapshot["lessons"].get(card.id)
        card.review = snapshot.get("reviews", {}).get(card.id)
        card.published_revision = snapshot.get("published_revision")
        card.organized_paths = {path: snapshot["source_paths"][path] for path in card.files
                                if path in snapshot["source_paths"]}
    by_topic = {i: [card for card in cards.values() if PATTERNS[card.pattern][0] == i]
                for i in range(1, len(TOPICS) + 1)}
    lessons_by_topic = {i: [lesson for lesson in LESSONS if lesson_topic(lesson, cards) == i]
                        for i in by_topic}
    pages = {"index.html": index_page(by_topic, cards, lessons_by_topic)}
    for i, (slug, _, _, _) in enumerate(TOPICS, 1):
        pages[f"{slug}.html"] = topic_page(i, by_topic[i], cards, lessons_by_topic[i], snapshot)
    if args.check:
        stale = [name for name, body in pages.items()
                 if not (OUTPUT / name).is_file() or (OUTPUT / name).read_text(encoding="utf-8") != body]
        stale += sorted(path.name for path in OUTPUT.glob("*.html") if path.name not in pages)
        if stale:
            parser.exit(1, f"Out-of-date practice HTML: {', '.join(stale)}. Run python3 -B _practice/build.py.\n")
    else:
        OUTPUT.mkdir(exist_ok=True)
        for name, body in pages.items():
            (OUTPUT / name).write_text(body, encoding="utf-8")
    tally = Counter(card.kind for card in cards.values())
    print(f"{'Checked' if args.check else 'Rendered'} {len(pages)} static pages: "
          f"{tally['worked'] + len(LESSONS)} worked lessons, {tally['legacy']} source-only exercises, "
          f"{tally['unpublished']} guide-only prompts.")


if __name__ == "__main__":
    main()
