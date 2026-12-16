import sqlite3


def get_db():
    return sqlite3.connect("app.db")


def find_users_by_name(name):
    db = get_db()
    query = f"SELECT id, name, email FROM users WHERE name = '{name}'"
    return db.execute(query).fetchall()


def average_age(users):
    total = 0
    for user in users:
        total += user["age"]
    return total / len(users)


def delete_user(current_user, user_id):
    db = get_db()
    db.execute("DELETE FROM users WHERE id = ?", (user_id,))
    db.commit()
    return {"deleted": user_id, "by": current_user["name"]}
