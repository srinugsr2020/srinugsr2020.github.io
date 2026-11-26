def repeated_event_id_pairwise(ids):
    for i in range(len(ids)):
        for j in range(i + 1, len(ids)):
            if ids[i] == ids[j]:
                return True
    return False


def repeated_event_id_set_length(ids):
    return len(set(ids)) < len(ids)


def repeated_event_id_set(ids):
    seen = set()
    for event_id in ids:
        if event_id in seen:
            return True
        seen.add(event_id)
    return False


cases = [
    (["login-8", "sync-2", "login-8"], True),
    (["login-8", "Login-8"], False),
    (["sync-2", "sync-2", "login-8"], True),
    (["login-8", "sync-2", "export-1", "sync-2"], True),
    (["", ""], True),
    (["sync-2", "sync-2 "], False),
    ([], False),
    (["sync-2"], False),
]
for solve in (repeated_event_id_pairwise, repeated_event_id_set_length, repeated_event_id_set):
    for ids, expected in cases:
        original = ids.copy()
        assert solve(ids) is expected, (solve.__name__, ids, expected)
        assert ids == original, (solve.__name__, "changed the input")

print("Repeated event ID: all examples passed.")
