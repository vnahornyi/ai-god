def get_order(db, order_id):
    """Answers the mobile app and the web shop; old app versions stay installed for months."""
    row = db.execute("SELECT id, total_uah FROM orders WHERE id = ?", (order_id,)).fetchone()
    return {"id": row[0], "total_uah": row[1]}
