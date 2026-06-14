import json
from datetime import datetime
from pathlib import Path

from jinja2 import Template

from src.core.config import settings


TEMPLATE = """
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <title>Automation Report</title>
  <style>
    body { font-family: Arial, sans-serif; margin: 32px; color: #222; }
    h1 { margin-bottom: 4px; }
    .meta { color: #555; margin-bottom: 24px; }
    .summary { display: flex; gap: 16px; margin-bottom: 24px; }
    .tile { border: 1px solid #ddd; border-radius: 6px; padding: 12px 16px; min-width: 110px; }
    .passed { color: #127333; }
    .failed { color: #b00020; }
    table { border-collapse: collapse; width: 100%; }
    th, td { border-bottom: 1px solid #ddd; padding: 10px; text-align: left; }
    th { background: #f6f6f6; }
  </style>
</head>
<body>
  <h1>Automation Report</h1>
  <div class="meta">Generated {{ generated_at }} | Environment: {{ app_env }}</div>
  <div class="summary">
    <div class="tile">Scenarios<br><strong>{{ total }}</strong></div>
    <div class="tile passed">Passed<br><strong>{{ passed }}</strong></div>
    <div class="tile failed">Failed<br><strong>{{ failed }}</strong></div>
  </div>
  <table>
    <thead>
      <tr><th>Feature</th><th>Scenario</th><th>Status</th></tr>
    </thead>
    <tbody>
      {% for row in rows %}
      <tr>
        <td>{{ row.feature }}</td>
        <td>{{ row.scenario }}</td>
        <td class="{{ row.status }}">{{ row.status }}</td>
      </tr>
      {% endfor %}
    </tbody>
  </table>
</body>
</html>
"""


def generate_html_report(json_report_path=None, output_path=None):
    json_report_path = Path(json_report_path or settings.reports_dir / "behave.json")
    output_path = Path(output_path or settings.html_report_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    if not json_report_path.exists():
        raise FileNotFoundError(f"Behave JSON report not found: {json_report_path}")

    data = json.loads(json_report_path.read_text(encoding="utf-8"))
    rows = []
    for feature in data:
        for element in feature.get("elements", []):
            if element.get("type") != "scenario":
                continue
            steps = element.get("steps", [])
            failed = any(step.get("result", {}).get("status") == "failed" for step in steps)
            rows.append(
                {
                    "feature": feature.get("name", ""),
                    "scenario": element.get("name", ""),
                    "status": "failed" if failed else "passed",
                }
            )

    html = Template(TEMPLATE).render(
        generated_at=datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        app_env=settings.app_env,
        rows=rows,
        total=len(rows),
        passed=sum(1 for row in rows if row["status"] == "passed"),
        failed=sum(1 for row in rows if row["status"] == "failed"),
    )
    output_path.write_text(html, encoding="utf-8")
    return output_path


if __name__ == "__main__":
    print(generate_html_report())
