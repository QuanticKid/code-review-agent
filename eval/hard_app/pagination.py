def paginate(items, page, page_size):
    """Return items for a 1-based page number."""
    start = page * page_size
    return items[start:start + page_size]


def total_pages(count, page_size):
    return (count + page_size - 1) // page_size