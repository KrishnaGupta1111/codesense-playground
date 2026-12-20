def require_admin(user):
    return user.get("is_admin", False)
