import logging
import sqlite3

from etl import clean, load

logger = logging.getLogger()
logger.setLevel(logging.INFO)


def lambda_handler(event, context):
    rows = clean(event.get("rows", []))
    conn = sqlite3.connect("/tmp/deals.db")
    load(conn, rows)
    conn.close()
    logger.info("Loaded %d rows", len(rows))
    return {"loaded": len(rows)}
