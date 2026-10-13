def make_multipliers():
    """Return functions that multiply by 0, 1 and 2."""
    return [lambda x: x * i for i in range(3)]


def chunks(items, size):
    return [items[i:i + size] for i in range(0, len(items), size)]