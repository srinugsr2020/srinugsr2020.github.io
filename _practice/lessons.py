"""Worked lesson text (backticks mark inline code)."""

LESSONS = [
    {
        "id": "repeated-event-id",
        "related": "contains-duplicate",
        "title": "Repeated event ID",
        "difficulty": "Easy",
        "prompt": "A service stores event IDs in arrival order. Given a list of case-sensitive ID strings, return `True` if the same ID occurs at two different positions, otherwise `False`. Leave the input unchanged.",
        "examples": [
            '`["login-8", "sync-2", "login-8"]` returns `True`: `"login-8"` occurs twice.',
            '`["login-8", "Login-8"]` returns `False`: different case means different IDs.',
            '`[]` and `["sync-2"]` both return `False`: neither input has two positions.',
        ],
        "cue": "This is a membership question. You do not need counts or the indices of repeats.",
        "explanation": ["Costs use `n` for the number of IDs and assume bounded-length IDs. Long string comparisons or first-time hashes can be more expensive."],
        "approaches": [
            ("Brute force", "Pairwise comparison",
             "For each index `i`, check only later indices, so each unordered pair is considered once unless a match ends the search.",
             "O(n^2) worst case", "O(1)"),
            ("Python built-in", "Compare list and set lengths",
             "`set(ids)` keeps one copy of each distinct ID. If the set is shorter than the list, at least one ID was repeated. This reads the entire input, but CPython's built-in can be faster than a Python loop when there is no early repeat.",
             "O(n) expected", "O(n) worst case"),
            ("Optimized", "One-pass set with early exit",
             "Before visiting an ID, `seen` contains exactly the distinct IDs at earlier positions. A hit is a repeat, so return without reading the rest of the list.",
             "O(n) expected, with early exit", "O(n) worst case"),
        ],
    },
    {
        "id": "count-target-sum-ranges",
        "related": "subarray-sum",
        "title": "Count target-sum ranges",
        "difficulty": "Medium",
        "prompt": "A ledger records integer balance changes in order. Given `changes` and an integer `target`, count the nonempty contiguous slices whose sum equals `target`. Negative values and zeros are allowed. Count separately by position, even when two slices have the same values. Leave the input unchanged.",
        "examples": [
            "`[4, -2, 0, 2]` with target `2` returns `4`: `changes[0:2]`, `changes[0:3]`, `changes[2:4]`, and `changes[3:4]`.",
            "`[0, 0, 0]` with target `0` returns `6`: three length-one slices, two length-two slices, and one length-three slice. Empty slices do not count.",
            "`[]` with target `0` returns `0`; `[5]` with target `5` returns `1`.",
        ],
        "cue": "Use prefix totals for exact range sums with negatives. A sliding window that shrinks whenever the sum exceeds the target can miss `[3, -2]` for target `1`: dropping `3` too soon loses the match.",
        "explanation": [
            "Costs use `n` for the number of changes and assume constant-cost integer arithmetic.",
            "Let `prefix[end]` be the sum of the first `end` items, starting with `prefix[0] = 0`. A nonempty match has `start < end` and `prefix[end] - prefix[start] == target`. For each end, count earlier totals equal to `prefix[end] - target`.",
            "Seed the map with `{0: 1}` so slices starting at index zero can match. Look up the required total before recording the current total, so a zero target does not count an empty slice. In the first example, the totals are `[0, 4, 2, 2, 4]`. At the last end, the running total is `4` and the required earlier total `2` has occurred twice, giving two matches ending there.",
        ],
        "approaches": [
            ("Brute force", "Enumerate and re-sum",
             "Visit each possible start and later end, adding every element of that slice from scratch without copying it.",
             "O(n^3)", "O(1)"),
            ("Standard library", "`itertools.accumulate()` and pair scan",
             "Build all prefix totals once, then check every `start < end` pair with one subtraction. This demonstrates prefix queries; if you only need one pass over the pairs, a running total for each start also takes quadratic time without storing prefixes.",
             "O(n^2)", "O(n) for the prefix list"),
            ("Optimized", "One-pass prefix frequencies",
             "Before processing each end, the map counts only earlier prefix totals. Each occurrence of the required total is a different valid start.",
             "O(n) expected", "O(n) worst case"),
        ],
    },
]
