"""Convert the historical breast cancer dataset to a labeled, readable CSV.

The source data is stored in ``data/breast-cancer.data``. Question marks in
the source mark missing values; this script converts them to empty CSV cells
without removing any records.

To rebuild the cleaned file, run
```bash
uv run python scripts/prepare_breast_cancer_data.py
```
"""

import csv
from pathlib import Path


COLUMN_NAMES: tuple[str, ...] = (
    "class",
    "age",
    "menopause",
    "tumor_size",
    "inv_nodes",
    "node_caps",
    "deg_malig",
    "breast",
    "breast_quad",
    "irradiat",
)


def clean_breast_cancer_data(source_path: Path, output_path: Path) -> int:
    """Write named CSV columns and blank missing cells, returning row count.

    The source contains comma-separated records without a header. Values
    marked ``?`` are missing; every source record is preserved in the output.
    """
    output_path.parent.mkdir(parents=True, exist_ok=True)
    row_count: int = 0

    with source_path.open("r", newline="", encoding="utf-8") as source_file:
        with output_path.open("w", newline="", encoding="utf-8") as output_file:
            reader = csv.reader(source_file)
            writer = csv.writer(output_file)
            writer.writerow(COLUMN_NAMES)

            for row in reader:
                if len(row) != len(COLUMN_NAMES):
                    raise ValueError(
                        f"Expected {len(COLUMN_NAMES)} fields, found {len(row)}"
                    )
                writer.writerow(["" if value == "?" else value for value in row])
                row_count += 1

    return row_count


if __name__ == "__main__":
    project_directory: Path = Path(__file__).resolve().parent.parent
    source_file: Path = project_directory / "data" / "breast-cancer.data"
    output_file: Path = project_directory / "data" / "breast_cancer.csv"
    cleaned_row_count: int = clean_breast_cancer_data(source_file, output_file)
    print(f"Saved {cleaned_row_count} records to {output_file}")
