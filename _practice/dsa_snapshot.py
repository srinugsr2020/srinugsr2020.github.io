"""Import original DSA lesson content without making the website depend on a second checkout."""

import json
from pathlib import Path, PurePosixPath
import re
import subprocess

from catalog import SOURCE_REV, TUTORIALS


SNAPSHOT = Path(__file__).with_name("dsa_snapshot.json")
REVIEW_FIELDS = ("difficulty", "contract", "correctness", "baseline", "python", "optimized")


def python_path(value, parent):
    if not isinstance(value, str) or "\\" in value:
        raise ValueError(f"Expected a relative Python file path under {parent}: {value!r}")
    path = PurePosixPath(value)
    if (path.parts[:1] != (parent,) or ".." in path.parts or path.suffix != ".py"
            or str(path) != value):
        raise ValueError(f"Expected a relative Python file path under {parent}: {value!r}")
    return path


def validate(snapshot, cards):
    if snapshot["source_revision"] != SOURCE_REV:
        raise ValueError("The DSA snapshot does not match the catalog's pinned archive revision.")
    source_paths = snapshot["source_paths"]
    expected = {path for card in cards.values() for path in card.files}
    if expected != set(source_paths) or len(set(source_paths.values())) != len(expected):
        raise ValueError("The DSA snapshot must map every archived exercise file to a unique destination.")
    for path in source_paths.values():
        python_path(path, "problems")

    revision = snapshot.get("published_revision")
    if revision and not re.fullmatch(r"[a-f0-9]{40}", revision):
        raise ValueError("The published DSA revision must be a full Git commit SHA.")
    tutorials = snapshot.get("tutorial_paths", {})
    if tutorials and (set(tutorials) != set(TUTORIALS) or len(set(tutorials.values())) != len(TUTORIALS)):
        raise ValueError("The DSA snapshot must map every tutorial to a unique destination.")
    for path in tutorials.values():
        python_path(path, "tutorials")

    reviews = snapshot.get("reviews", {})
    if reviews and set(reviews) != {ident for ident, card in cards.items() if card.files}:
        raise ValueError("The DSA reviews must cover every source-backed exercise.")
    for ident, review in reviews.items():
        if (not all(isinstance(review[key], str) and review[key].strip() for key in REVIEW_FIELDS)
                or review["difficulty"].lower() not in ("easy", "medium", "hard", "unrated")):
            raise ValueError(f"Invalid DSA review for {ident}.")

    for ident, lesson in snapshot["lessons"].items():
        if ident not in cards:
            raise ValueError(f"Unknown DSA exercise ID: {ident}")
        if not all(isinstance(lesson[key], str) and lesson[key].strip() for key in ("prompt", "cue", "code")):
            raise ValueError(f"Expected a prompt, hint and Python script for {ident}.")
        for key in ("examples", "explanation"):
            texts = lesson.get(key, [])
            if not isinstance(texts, list) or not all(isinstance(text, str) and text.strip() for text in texts):
                raise ValueError(f"Expected a list of {key} for {ident}.")
            if key == "examples" and not texts:
                raise ValueError(f"At least one worked example is required for {ident}.")
        approaches = lesson["approaches"]
        if (not isinstance(approaches, list) or len(approaches) != 3
                or any(not isinstance(row, list) or len(row) != 5
                       or not all(isinstance(text, str) and text.strip() for text in row) for row in approaches)):
            raise ValueError(f"Expected three labeled approaches with time and extra space for {ident}.")
        if revision:
            python_path(lesson["code_path"], "worked_examples")
        compile(lesson["code"], f"<DSA exercise {ident}>", "exec")
    return snapshot


def load(cards):
    if SNAPSHOT.is_file():
        return validate(json.loads(SNAPSHOT.read_text(encoding="utf-8")), cards)
    return {"source_paths": {}, "lessons": {}, "reviews": {}}


def import_from(repo, cards, revision=None):
    root = repo.resolve()
    if revision and not re.fullmatch(r"[a-f0-9]{40}", revision):
        raise ValueError("The published DSA revision must be a full Git commit SHA.")

    def at_revision(path):
        return subprocess.check_output(
            ["git", "-C", str(root), "show", f"{revision}:{path}"], encoding="utf-8",
        )

    manifest = json.loads(at_revision("practice_manifest.json") if revision else
                          (root / "practice_manifest.json").read_text(encoding="utf-8"))
    snapshot = {
        "source_revision": manifest["source_revision"],
        "source_paths": manifest["source_paths"],
        "tutorial_paths": manifest.get("tutorial_paths", {}),
        "lessons": {},
        "reviews": {
            ident: {key: review[key] for key in REVIEW_FIELDS}
            for ident, review in manifest.get("review_status", {}).items()
        },
    }
    if revision:
        snapshot["published_revision"] = revision

    def read_file(raw_path, parent):
        relative = python_path(raw_path, parent)
        if revision:
            return at_revision(relative)
        path = (root / relative).resolve()
        if root not in path.parents or not path.is_file():
            raise ValueError(f"DSA manifest path is not a file in its checkout: {raw_path}")
        return path.read_text(encoding="utf-8")

    for path in snapshot["source_paths"].values():
        read_file(path, "problems")
    for original, path in snapshot["tutorial_paths"].items():
        tutorial = read_file(path, "tutorials")
        if revision:
            archived = subprocess.check_output(
                ["git", "-C", str(root), "show", f"{SOURCE_REV}:{original}"], encoding="utf-8",
            )
            if archived != tutorial:
                raise ValueError(f"Tutorial changed; review its reference anchors before importing: {path}")
    for ident, lesson in manifest["lessons"].items():
        if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", ident):
            raise ValueError(f"Invalid DSA exercise ID: {ident!r}")
        code = read_file(lesson["code_path"], "worked_examples")
        snapshot["lessons"][ident] = {
            key: lesson[key] for key in ("prompt", "examples", "cue", "explanation", "approaches") if key in lesson
        }
        snapshot["lessons"][ident]["code"] = code
        snapshot["lessons"][ident]["code_path"] = lesson["code_path"]

    validate(snapshot, cards)
    SNAPSHOT.write_text(json.dumps(snapshot, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    return snapshot
