from src.db import initialize_db
from src.audit import run_audit
from src.report import generate_report
import os

if __name__ == "__main__":
    print("Initializing database...")
    initialize_db()

    print("\nRunning audit checks...")
    results = run_audit()

    print("\nGenerating report...")
    report_path = generate_report(results)

    print("\nAudit complete.")
    print(f"Opening report...")
    os.startfile(report_path)