"""Cut charters into batches (one reader each) and parts (one reading each)."""

BATCH, PART = 240_000, 48_000          # characters of input
LETTERS = "abcdefghijklmnop"


def grouped(items, limit, size):
    groups = []
    used = 0
    for item in items:
        if not groups or used + size(item) > limit:
            groups.append([])
            used = 0
        groups[-1].append(item)
        used += size(item)
    return groups


def split(todo, size):
    """[(number, charters in the batch, [(letter, part), ...]), ...]; size(item) is its input length."""
    return [(number, batch, list(zip(LETTERS, grouped(batch, PART, size))))
            for number, batch in enumerate(grouped(todo, BATCH, size), 1)]
