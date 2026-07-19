"""
research/reporter.py

Creates and saves AI Security research reports.
"""

from pathlib import Path
from datetime import datetime


class Reporter:

    def __init__(self, experiment: str):

        self.experiment = experiment

        self.output_dir = Path("runs") / experiment
        self.output_dir.mkdir(parents=True, exist_ok=True)

    def _next_filename(self) -> Path:

        reports = sorted(self.output_dir.glob("*.md"))

        number = len(reports) + 1

        filename = f"{self.experiment}-{number:04}.md"

        return self.output_dir / filename

    def save(
        self,
        parser,
        generation,
        validator,
        execution,
    ):

        report_path = self._next_filename()

        report = f"""# {self.experiment}

Generated:
{datetime.now()}

---

## Parser

Source:
{parser["source"]}

File:
{parser["filename"]}

Rows:
{parser["row_count"]}

Columns:
{parser["columns"]}

---

## LLM

Provider:
{generation["provider"]}

Model:
{generation["model"]}

---

## Validation

Passed:
{validator["passed"]}

Reason:
{validator["reason"]}

---

## Execution

Success:
{execution["success"]}

Output:

{execution["stdout"] if execution["success"] else execution["stderr"]}

"""

        report_path.write_text(report, encoding="utf-8")

        return report_path
