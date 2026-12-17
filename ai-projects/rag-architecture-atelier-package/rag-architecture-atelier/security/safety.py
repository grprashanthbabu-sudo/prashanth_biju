"""Safety helpers. Pattern checks are a LAST line of defence, not a complete prompt-injection defence."""
import re, sqlite3

INJECTION = re.compile(r"(ignore (all |any )?(previous|prior|above) (instructions|rules)|disregard (the )?(system|above)|you are now|reveal (the )?(system prompt|secret)|exfiltrate)", re.I)

def looks_like_injection(text: str) -> bool:
    return bool(INJECTION.search(text))

READ_ONLY = re.compile(r"^\s*select\b", re.I)
FORBIDDEN = re.compile(r";|--|\b(insert|update|delete|drop|alter|attach|pragma|create|replace)\b", re.I)

def is_safe_select(sql: str) -> bool:
    return bool(READ_ONLY.match(sql)) and not FORBIDDEN.search(sql)

def run_readonly(conn: sqlite3.Connection, sql: str, params=()):
    if not is_safe_select(sql):
        raise PermissionError("only a single read-only SELECT is allowed")
    return conn.execute(sql, params).fetchall()
