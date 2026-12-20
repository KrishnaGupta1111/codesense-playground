import sqlite3

from app.auth import require_admin


def get_db():
    return sqlite3.connect("app.db")


def find_users_by_name(name):
    db = get_db()
    return db.execute("SELECT id, name, email FROM users WHERE name = ?", (name,)).fetchall()


def average_age(users):
    if not users:
        return 0
    return sum(user["age"] for user in users) / len(users)


def delete_user(current_user, user_id):
    require_admin(current_user)
    db = get_db()
    db.execute("DELETE FROM users WHERE id = ?", (user_id,))
    db.commit()
    return {"deleted": user_id, "by": current_user["name"]}



def ban_user(current_user, user_id):
    db = get_db()
    db.execute("UPDATE users SET banned = 1 WHERE id = ?", (user_id,))
    db.commit()
    return {"banned": user_id}
