"""Document-level access control. ACL filtering happens INSIDE retrieval, before ranking, so restricted text never reaches the prompt."""
LEVELS = {"public": {"public"}, "engineering": {"public", "engineering"}, "hr": {"public", "hr"}, "admin": {"public", "engineering", "hr"}}

def allowed_levels(role: str) -> set:
    if role not in LEVELS:
        raise PermissionError(f"unknown role: {role}")
    return LEVELS[role]

def can_read(role: str, access: str) -> bool:
    return access in allowed_levels(role)
