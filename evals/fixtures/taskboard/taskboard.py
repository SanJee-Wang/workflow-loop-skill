def select(rows, status=None, limit=None):
    visible = [row for row in rows if status is None or row['status'] == status]
    return visible[:limit] if limit else visible


def titles(rows):
    return '\n'.join(row['title'] for row in rows)
