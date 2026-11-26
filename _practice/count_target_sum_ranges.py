from itertools import accumulate


def count_target_ranges_resum(changes, target):
    count = 0
    n = len(changes)
    for start in range(n):
        for end in range(start + 1, n + 1):
            total = 0
            for i in range(start, end):
                total += changes[i]
            if total == target:
                count += 1
    return count


def count_target_ranges_prefix_pairs(changes, target):
    prefix = [0]
    prefix.extend(accumulate(changes))
    count = 0
    for end in range(1, len(prefix)):
        for start in range(end):
            if prefix[end] - prefix[start] == target:
                count += 1
    return count


def count_target_ranges_prefix_frequency(changes, target):
    frequency = {0: 1}
    total = count = 0
    for change in changes:
        total += change
        count += frequency.get(total - target, 0)
        frequency[total] = frequency.get(total, 0) + 1
    return count


cases = [
    ([4, -2, 0, 2], 2, 4),
    ([0, 0, 0], 0, 6),
    ([3, -2], 1, 1),
    ([-3, 1, -1], -3, 2),
    ([-2, -2, -2], -4, 2),
    ([], 0, 0),
    ([0], 0, 1),
    ([5], 5, 1),
    ([5], 0, 0),
]
for solve in (
    count_target_ranges_resum,
    count_target_ranges_prefix_pairs,
    count_target_ranges_prefix_frequency,
):
    for changes, target, expected in cases:
        original = changes.copy()
        assert solve(changes, target) == expected, (solve.__name__, changes, target, expected)
        assert changes == original, (solve.__name__, "changed the input")

print("Count target-sum ranges: all examples passed.")
