import os
from datetime import datetime

REPORTS_DIR = "reports"

def generate_report(results):
    """
    Takes the audit results dictionary from run_audit()
    and generates a clean HTML report in the reports/ folder.
    """
    timestamp   = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    report_name = f"audit_report_{timestamp}.html"
    report_path = os.path.join(REPORTS_DIR, report_name)

    total_issues = sum(len(df) for df in results.values())

    sections_html = ""
    for audit_name, df in results.items():
        count      = len(df)
        status     = "clean" if count == 0 else "issues"
        table_html = df.to_html(index=False, border=0, classes="data-table") \
                     if count > 0 else "<p class='none'>No issues found.</p>"

        sections_html += f"""
        <div class="section">
            <div class="section-header {status}">
                <span class="section-title">{audit_name}</span>
                <span class="badge">{count} issue(s)</span>
            </div>
            <div class="section-body">
                {table_html}
            </div>
        </div>
        """

    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8"/>
<title>Billing Audit Report</title>
<style>
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  body {{ font-family: 'Segoe UI', sans-serif; background: #f0f2f5; color: #1a1a2e; padding: 2rem; }}
  .header {{ background: #1a1a2e; color: white; padding: 2rem; border-radius: 10px; margin-bottom: 2rem; }}
  .header h1 {{ font-size: 24px; margin-bottom: 0.25rem; }}
  .header p  {{ font-size: 13px; opacity: 0.6; }}
  .summary {{
    display: grid; grid-template-columns: repeat(auto-fit, minmax(160px, 1fr));
    gap: 1rem; margin-bottom: 2rem;
  }}
  .summary-card {{
    background: white; border-radius: 8px; padding: 1.25rem;
    box-shadow: 0 1px 4px rgba(0,0,0,0.08); text-align: center;
  }}
  .summary-card .number {{ font-size: 32px; font-weight: 700; color: #e53e3e; }}
  .summary-card .number.clean {{ color: #38a169; }}
  .summary-card .label  {{ font-size: 12px; color: #718096; margin-top: 4px; }}
  .section {{ background: white; border-radius: 8px; margin-bottom: 1.5rem; overflow: hidden; box-shadow: 0 1px 4px rgba(0,0,0,0.08); }}
  .section-header {{ display: flex; justify-content: space-between; align-items: center; padding: 1rem 1.5rem; }}
  .section-header.issues {{ background: #fff5f5; border-left: 4px solid #e53e3e; }}
  .section-header.clean  {{ background: #f0fff4; border-left: 4px solid #38a169; }}
  .section-title {{ font-weight: 600; font-size: 15px; }}
  .badge {{
    font-size: 12px; padding: 3px 10px; border-radius: 12px;
    background: #e53e3e; color: white; font-weight: 500;
  }}
  .section-header.clean .badge {{ background: #38a169; }}
  .section-body {{ padding: 1.25rem 1.5rem; overflow-x: auto; }}
  .data-table {{ width: 100%; border-collapse: collapse; font-size: 13px; }}
  .data-table th {{ background: #f7fafc; padding: 8px 12px; text-align: left; font-weight: 600; border-bottom: 2px solid #e2e8f0; }}
  .data-table td {{ padding: 8px 12px; border-bottom: 1px solid #e2e8f0; }}
  .data-table tr:last-child td {{ border-bottom: none; }}
  .data-table tr:hover td {{ background: #f7fafc; }}
  .none {{ color: #718096; font-size: 14px; }}
  .footer {{ text-align: center; font-size: 12px; color: #a0aec0; margin-top: 2rem; }}
</style>
</head>
<body>
  <div class="header">
    <h1>Billing Audit Report</h1>
    <p>Generated: {datetime.now().strftime("%B %d, %Y at %I:%M %p")} &nbsp;·&nbsp; Total Issues Found: {total_issues}</p>
  </div>

  <div class="summary">
    {"".join(f'''
    <div class="summary-card">
      <div class="number {'clean' if len(df) == 0 else ''}">{len(df)}</div>
      <div class="label">{name}</div>
    </div>''' for name, df in results.items())}
  </div>

  {sections_html}

  <div class="footer">Billing Audit Tool &nbsp;·&nbsp; Shickare Gray</div>
</body>
</html>"""

    with open(report_path, "w") as f:
        f.write(html)

    print(f"  Report saved: {report_path}")
    return report_path