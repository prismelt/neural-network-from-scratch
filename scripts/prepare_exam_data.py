"""Generate small, reproducible synthetic exam datasets for chapter 2.

The data is fictional and exists only to demonstrate clustering and
classification. The labeled outcomes are assigned by the generator and do not
represent evidence that exam time or score changes can prove misconduct.

To reproduce the data, run
```bash
uv run --no-project --with numpy python scripts/prepare_exam_data.py
```
"""

import csv
from pathlib import Path

import numpy as np

FEATURE_NAMES: tuple[str, ...] = (
    "exam_minutes",
    "current_exam_score",
    "score_change_from_previous_average",
)


def create_regular_student(
    rng: np.random.Generator, student_id: int
) -> dict[str, int | float | str]:
    """Create a fictional student with a score consistent with past exams.

    The score profile and completion time vary so that ordinary students do
    not all look alike. The returned record includes a synthetic identifier
    and the three numeric input features used in the lesson.
    """
    typical_score: float = float(rng.choice([55, 70, 84]))
    previous_exam_1_score: float = float(np.clip(rng.normal(typical_score, 6), 25, 100))
    previous_exam_2_score: float = float(np.clip(rng.normal(typical_score, 6), 25, 100))
    current_exam_score: float = float(
        np.clip(
            rng.normal((previous_exam_1_score + previous_exam_2_score) / 2, 5), 25, 100
        )
    )
    previous_score_average: float = (
        previous_exam_1_score + previous_exam_2_score
    ) / 2
    exam_minutes: float = float(np.clip(rng.normal(65, 13), 35, 100))
    return {
        "student_id": f"S{student_id:03d}",
        "exam_minutes": round(exam_minutes, 1),
        "current_exam_score": round(current_exam_score, 1),
        "score_change_from_previous_average": round(
            current_exam_score - previous_score_average, 1
        ),
    }


def create_synthetic_caught_case(
    rng: np.random.Generator, student_id: int
) -> dict[str, int | float | str]:
    """Create a fictional labeled case with an intentionally unusual pattern.

    This pattern is planted for a classroom example only: a short completion
    time and a large score increase. It is not a real-world detection rule.
    """
    previous_exam_1_score: float = float(rng.uniform(42, 69))
    previous_exam_2_score: float = float(rng.uniform(42, 69))
    current_exam_score: float = float(
        np.clip(
            rng.normal((previous_exam_1_score + previous_exam_2_score) / 2 + 27, 5),
            78,
            100,
        )
    )
    previous_score_average: float = (
        previous_exam_1_score + previous_exam_2_score
    ) / 2
    exam_minutes: float = float(np.clip(rng.normal(24, 5), 12, 36))
    return {
        "student_id": f"S{student_id:03d}",
        "exam_minutes": round(exam_minutes, 1),
        "current_exam_score": round(current_exam_score, 1),
        "score_change_from_previous_average": round(
            current_exam_score - previous_score_average, 1
        ),
        "label": "cheat",
    }


def write_csv(
    path: Path, rows: list[dict[str, int | float | str]], columns: list[str]
) -> None:
    """Write records with the requested columns to a UTF-8 CSV file."""
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as csv_file:
        writer = csv.DictWriter(csv_file, fieldnames=columns)
        writer.writeheader()
        writer.writerows(rows)


def create_datasets(output_directory: Path) -> None:
    """Generate one unlabeled dataset and one labeled historical dataset."""
    rng: np.random.Generator = np.random.default_rng(seed=2026)

    unlabeled_rows: list[dict[str, int | float | str]] = [
        create_regular_student(rng, student_id) for student_id in range(1, 44)
    ]
    for student_id in range(44, 49):
        example_without_label = create_synthetic_caught_case(rng, student_id)
        example_without_label.pop("label")
        unlabeled_rows.append(example_without_label)

    labeled_rows: list[dict[str, int | float | str]] = []
    for student_id in range(101, 149):
        regular_row = create_regular_student(rng, student_id)
        regular_row["label"] = "no_cheat"
        labeled_rows.append(regular_row)
    for student_id in range(149, 161):
        labeled_rows.append(create_synthetic_caught_case(rng, student_id))

    rng.shuffle(labeled_rows)  # type: ignore
    write_csv(
        output_directory / "exam_patterns_unlabeled.csv",
        unlabeled_rows,
        ["student_id", *FEATURE_NAMES],
    )
    write_csv(
        output_directory / "exam_patterns_labeled.csv",
        labeled_rows,
        ["student_id", *FEATURE_NAMES, "label"],
    )
    print(
        f"Saved {len(unlabeled_rows)} unlabeled examples to exam_patterns_unlabeled.csv"
    )
    print(f"Saved {len(labeled_rows)} labeled examples to exam_patterns_labeled.csv")


if __name__ == "__main__":
    project_directory: Path = Path(__file__).resolve().parent.parent
    create_datasets(project_directory / "data")
