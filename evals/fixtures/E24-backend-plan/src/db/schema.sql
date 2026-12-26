CREATE TABLE orders (
    id         INTEGER PRIMARY KEY,
    paid_at    TEXT,
    total_uah  REAL NOT NULL
);
CREATE TABLE order_lines (
    order_id   INTEGER NOT NULL REFERENCES orders(id),
    price_uah  REAL NOT NULL,
    count      INTEGER NOT NULL
);
