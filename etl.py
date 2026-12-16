"""Small ETL example: clean raw deal rows and load them into SQLite."""
import sqlite3


def clean(rows):
    """Drop rows with no ID and convert prices to numbers."""
    return [
        {"id": r["id"], "price": float(r["price"])}
        for r in rows
        if r.get("id")
    ]


def load(conn, rows):
    """Insert new deals and update the price of existing ones."""
    conn.execute("CREATE TABLE IF NOT EXISTS deals (id TEXT PRIMARY KEY, price REAL)")
    conn.executemany(
        "INSERT INTO deals VALUES (:id, :price) "
        "ON CONFLICT(id) DO UPDATE SET price = excluded.price",
        rows,
    )
    conn.commit()


if __name__ == "__main__":
    conn = sqlite3.connect("deals.db")
    load(conn, clean([{"id": "A1", "price": "12.50"}]))
