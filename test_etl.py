import sqlite3

from etl import clean, load


def test_clean_drops_rows_without_id():
    assert clean([{"id": "", "price": "5"}]) == []


def test_clean_converts_price_to_number():
    assert clean([{"id": "A1", "price": "5.50"}]) == [{"id": "A1", "price": 5.5}]


def test_load_inserts_new_deals():
    conn = sqlite3.connect(":memory:")
    load(conn, [{"id": "A1", "price": 10.0}, {"id": "B2", "price": 7.0}])
    rows = conn.execute("SELECT * FROM deals ORDER BY id").fetchall()
    assert rows == [("A1", 10.0), ("B2", 7.0)]


def test_load_updates_without_duplicating():
    conn = sqlite3.connect(":memory:")
    load(conn, [{"id": "A1", "price": 10.0}])
    load(conn, [{"id": "A1", "price": 8.0}])
    assert conn.execute("SELECT * FROM deals").fetchall() == [("A1", 8.0)]
