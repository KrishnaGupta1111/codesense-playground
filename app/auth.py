def require_admin(user):
    if not user.get("is_admin"):
        raise PermissionError("admin only")
