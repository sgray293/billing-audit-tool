import sqlite3
import random
from datetime import date, timedelta

DB_PATH = "data/billing.db"

def get_connection():
    """Returns a connection to the SQLite database."""
    return sqlite3.connect(DB_PATH)

def create_tables(conn):
    """Creates the three core tables if they don't already exist."""
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS clients (
            client_id   INTEGER PRIMARY KEY,
            name        TEXT NOT NULL,
            program     TEXT NOT NULL,
            admit_date  TEXT NOT NULL
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS staff (
            staff_id    INTEGER PRIMARY KEY,
            name        TEXT NOT NULL,
            role        TEXT NOT NULL
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS billing_records (
            record_id       INTEGER PRIMARY KEY AUTOINCREMENT,
            client_id       INTEGER NOT NULL,
            staff_id        INTEGER NOT NULL,
            service_date    TEXT NOT NULL,
            service_code    TEXT NOT NULL,
            duration_mins   INTEGER,
            billed          INTEGER DEFAULT 0,
            notes           TEXT,
            FOREIGN KEY (client_id) REFERENCES clients(client_id),
            FOREIGN KEY (staff_id)  REFERENCES staff(staff_id)
        )
    """)

    conn.commit()

def seed_data(conn):
    """Populates the tables with realistic fake data including intentional errors."""
    cursor = conn.cursor()

    # Only seed if empty
    cursor.execute("SELECT COUNT(*) FROM clients")
    if cursor.fetchone()[0] > 0:
        return

    programs = ["Outpatient", "Residential", "TCM", "Day Program", "SHF 082"]
    roles    = ["Case Manager", "Clinician", "Supervisor", "Peer Support"]
    codes    = ["H0004", "H0006", "H2015", "T1017", "90837"]

    clients = [
        (i, f"Client {i:03}", random.choice(programs),
         str(date(2024, 1, 1) + timedelta(days=random.randint(0, 365))))
        for i in range(1, 51)
    ]

    staff = [
        (1, "Marcus Rivera",   "Clinician"),
        (2, "Diana Thompson",  "Case Manager"),
        (3, "James Okafor",    "Peer Support"),
        (4, "Sandra Lee",      "Supervisor"),
        (5, "Kevin Brown",     "Clinician"),
    ]

    cursor.executemany(
        "INSERT INTO clients VALUES (?, ?, ?, ?)", clients)
    cursor.executemany(
        "INSERT INTO staff VALUES (?, ?, ?)", staff)

    records = []
    for _ in range(300):
        client_id    = random.randint(1, 50)
        staff_id     = random.randint(1, 5)
        service_date = str(date(2024, 1, 1) + timedelta(days=random.randint(0, 364)))
        service_code = random.choice(codes)
        # Intentional errors: ~15% chance of zero duration, ~10% chance unbilled
        duration     = 0 if random.random() < 0.15 else random.randint(15, 120)
        billed       = 0 if random.random() < 0.10 else 1
        notes        = None if random.random() < 0.20 else f"Session note for record"

        records.append((client_id, staff_id, service_date,
                        service_code, duration, billed, notes))

    cursor.executemany("""
        INSERT INTO billing_records
            (client_id, staff_id, service_date, service_code,
             duration_mins, billed, notes)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, records)

    conn.commit()
    print(f"Database seeded: {len(clients)} clients, {len(staff)} staff, {len(records)} billing records.")

def initialize_db():
    """Main entry point — creates and seeds the database."""
    conn = get_connection()
    create_tables(conn)
    seed_data(conn)
    conn.close()