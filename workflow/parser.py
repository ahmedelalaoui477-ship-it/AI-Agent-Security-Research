## this one take user inputrs and dtata and file and parses 
## them to pandas before sending them to llm and workflow
"""
workflow/parser.py

Purpose:
    Read a CSV file and convert it into a structured Python dictionary.

Security Responsibility:
    - Treat every value as untrusted.
    - Never execute or interpret file contents.
"""

from pathlib import Path
import pandas as pd


def parse_csv(file_path: str) -> dict:
    """
    Parse a CSV file into structured data.
    """

    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")

    df = pd.read_csv(path)

    return {
        "file_name": path.name,
        "row_count": len(df),
        "column_count": len(df.columns),
        "columns": df.columns.tolist(),
        "rows": df.to_dict(orient="records"),
    }

