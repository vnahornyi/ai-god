def on_order_paid(ledger, event):
    """Events can be redelivered for up to seven days."""
    ledger.add(event["order_id"], round(event["total_uah"] * 100))
