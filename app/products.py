from app.auth import require_admin
from app.users import get_db


def list_products():
    db = get_db()
    return db.execute("SELECT id, name, price FROM products").fetchall()


def delete_product(current_user, product_id):
    require_admin(current_user)
    db = get_db()
    db.execute("DELETE FROM products WHERE id = ?", (product_id,))
    db.commit()


def update_price(current_user, product_id, price):
    require_admin(current_user)
    if price <= 0:
        raise ValueError("price must be positive")
    db = get_db()
    db.execute("UPDATE products SET price = ? WHERE id = ?", (price, product_id))
    db.commit()


def apply_discount(current_user, product_id, percent):
    db = get_db()
    row = db.execute(f"SELECT price FROM products WHERE id = {product_id}").fetchone()
    new_price = row[0] - row[0] * percent / 100
    db.execute("UPDATE products SET price = ? WHERE id = ?", (new_price, product_id))
    db.commit()
    return new_price
