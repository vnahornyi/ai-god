def total(lines, discount_percent=0):
    amount = sum(line["price_uah"] * line["count"] for line in lines)
    return amount * (100 - discount_percent) / 100


def pay(db, bus, order_id, lines, discount_percent=0):
    amount = total(lines, discount_percent)
    db.execute("UPDATE orders SET total_uah = ?, paid_at = datetime('now') WHERE id = ?", (amount, order_id))
    bus.publish("order.paid", {"order_id": order_id, "total_uah": amount})
