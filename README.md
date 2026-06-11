# Billing Audit Tool

A Python + SQL command-line tool that scans a billing database for common
data quality issues and generates a timestamped HTML audit report.

Built to demonstrate practical database querying, Python automation, and
report generation using real-world billing system patterns.

---

## What It Does

Connects to a local SQLite database and runs four audit checks:

- **Zero Duration Records** — services logged with no time recorded
- **Unbilled Records** — completed services never marked as billed
- **Missing Notes** — billing entries with no clinical documentation
- **Duplicate Same-Day Bills** — same client billed for the same service twice in one day

Results are exported to a clean, color-coded HTML report saved in the `reports/` folder.

---

## Tech Stack

- Python 3.11
- SQLite (via Python's built-in `sqlite3`)
- pandas
- tabulate

---

## Project Structure
billing-audit-tool/
├── data/               # SQLite database file (auto-generated)
├── queries/            # SQL audit queries — one file per check
│   ├── zero_duration.sql
│   ├── unbilled_records.sql
│   ├── missing_notes.sql
│   └── duplicate_same_day.sql
├── reports/            # Generated HTML reports (timestamped)
├── src/
│   ├── db.py           # Database connection, schema, and seed data
│   ├── audit.py        # Loads and runs SQL queries, returns DataFrames
│   └── report.py       # Generates HTML report from audit results
├── main.py             # Entry point — run this
├── requirements.txt    # Python dependencies
└── README.md

---

## How To Run

**1. Clone the repo**
```bash
git clone https://github.com/sgray293/billing-audit-tool.git
cd billing-audit-tool
```

**2. Create and activate a virtual environment**
```bash
python -m venv venv

# Windows
venv\Scripts\activate.bat

# Mac/Linux
source venv/bin/activate
```

**3. Install dependencies**
```bash
pip install -r requirements.txt
```

**4. Run the tool**
```bash
python main.py
```

The database will be created and seeded automatically on first run.
The HTML report will open in your browser when complete.

---

## Sample Output

| Audit Check | Issues Found |
|---|---|
| Zero Duration Records | 55 |
| Unbilled Records | 13 |
| Missing Notes | 56 |
| Duplicate Same-Day Bills | 0 |

---

## Author

**Shickare Gray**
M.S. Computer Science — Mercy University
[LinkedIn](https://www.linkedin.com/in/shickaregray/) · [GitHub](https://github.com/sgray293)