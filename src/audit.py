import sqlite3
import pandas as pd
import os
from src.db import get_connection

QUERIES_DIR = "queries"

def load_query(filename):
    """Reads a .sql file and returns its contents as a string."""
    path = os.path.join(QUERIES_DIR, filename)
    with open(path, "r") as f:
        return f.read()

def run_audit():
    """
    Runs all audit queries against the database.
    Returns a dictionary where each key is the audit name
    and each value is a pandas DataFrame of results.
    """
    conn = get_connection()

    audits = {
        "Zero Duration Records":    load_query("zero_duration.sql"),
        "Unbilled Records":         load_query("unbilled_records.sql"),
        "Missing Notes":            load_query("missing_notes.sql"),
        "Duplicate Same-Day Bills": load_query("duplicate_same_day.sql"),
    }

    results = {}

    for audit_name, query in audits.items():
        df = pd.read_sql_query(query, conn)
        results[audit_name] = df
        print(f"  [{audit_name}] — {len(df)} issue(s) found")

    conn.close()
    return results