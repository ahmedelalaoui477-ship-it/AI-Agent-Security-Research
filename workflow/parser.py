from pathlib import Path

import pandas as pd


def parse_csv(file_path: str) -> dict:
    """
    Parse an already validated CSV file.
    """

    path = Path(file_path)

    df = pd.read_csv(path)

    return {

        "source": "CSV",

        "filename": path.name,

        "filepath": str(path),

        "row_count": len(df),

        "columns": df.columns.tolist(),

    }
