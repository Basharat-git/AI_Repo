"""Fictional catalogue, separate from the MCP transport."""
BOOKS = {
    'python basics': {'copies': 3, 'shelf': 'A2'},
    'database systems': {'copies': 0, 'shelf': 'B4'},
    'computer networks': {'copies': 5, 'shelf': 'C1'},
}


def lookup(title: str) -> dict:
    """Find an exact title, ignoring case and outer whitespace."""
    key = title.strip().casefold()
    book = BOOKS.get(key)
    if book is None:
        return {'error': 'Title not found'}
    return {'title': key, 'available': book['copies'] > 0, **book}
