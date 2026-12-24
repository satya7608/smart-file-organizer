"""Save a JSON report of an organization run."""

import json
from datetime import datetime
from pathlib import Path


def save_report(result, source: Path):
    report_dir = source / ".organizer_reports"
    report_dir.mkdir(exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    report_path = report_dir / f"report_{timestamp}.json"

    with report_path.open("w", encoding="utf-8") as file:
        json.dump(result, file, indent=4)

    return report_path
