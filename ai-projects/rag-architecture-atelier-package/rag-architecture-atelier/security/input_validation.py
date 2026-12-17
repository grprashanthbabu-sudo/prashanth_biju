MAX_QUERY_CHARS = 1000

class InvalidQuery(ValueError):
    pass

def validate_query(q) -> str:
    if not isinstance(q, str) or not q.strip():
        raise InvalidQuery("query must be a non-empty string")
    if len(q) > MAX_QUERY_CHARS:
        raise InvalidQuery(f"query longer than {MAX_QUERY_CHARS} characters")
    return q.strip()
