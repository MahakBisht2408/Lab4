"""Q2_FPL20: Pandas Filtering and Sorting.

Reads n student records (name, marks, attendance) into a Pandas DataFrame,
filters eligible students (marks >= 60 and attendance >= 75), sorts by marks
descending and name ascending, and displays eligible records and total count.
"""

import sys
import pandas as pd


def _parse_score(token: str, field_name: str) -> float:
    """Parse a numeric score in [0, 100], preserving int when integral."""
    try:
        val = int(token) if token.lstrip("+-").isdigit() else float(token)
    except ValueError as exc:
        raise ValueError(f"Invalid {field_name} value: {token!r}") from exc

    if not (0 <= val <= 100):
        raise ValueError(f"{field_name} must be between 0 and 100, got {val}.")
    return val


def parse_input(lines: list[str]) -> pd.DataFrame:
    """Parse and validate student records into a Pandas DataFrame."""
    non_empty = [line.strip() for line in lines if line.strip()]
    if not non_empty:
        raise ValueError("Expected integer n on the first line.")

    try:
        n = int(non_empty[0])
    except ValueError as exc:
        raise ValueError(f"First line must be an integer, got: {non_empty[0]!r}") from exc

    if n < 0:
        raise ValueError(f"n must be non-negative, got {n}.")

    record_lines = non_empty[1:]
    if len(record_lines) != n:
        raise ValueError(f"Expected {n} student record lines, got {len(record_lines)}.")

    records = []
    for line in record_lines:
        parts = line.split()
        if len(parts) != 3:
            raise ValueError(
                f"Each student record must have 3 fields (name marks attendance), got: {line!r}"
            )
        name, marks_str, attendance_str = parts
        marks = _parse_score(marks_str, "marks")
        attendance = _parse_score(attendance_str, "attendance")
        records.append({"name": name, "marks": marks, "attendance": attendance})

    return pd.DataFrame(records, columns=["name", "marks", "attendance"])


def filter_and_sort_students(df: pd.DataFrame) -> pd.DataFrame:
    """Filter marks >= 60 and attendance >= 75; sort marks desc, name asc."""
    if df.empty:
        return df.copy()

    eligible = df[(df["marks"] >= 60) & (df["attendance"] >= 75)].copy()
    if eligible.empty:
        return eligible

    eligible["_name_sort"] = eligible["name"].str.casefold()
    eligible = (
        eligible.sort_values(
            by=["marks", "_name_sort", "name"],
            ascending=[False, True, True],
            kind="mergesort",
        )
        .drop(columns=["_name_sort"])
        .reset_index(drop=True)
    )
    return eligible


def main() -> None:
    """Entry point for Pandas Filtering and Sorting."""
    raw_lines = sys.stdin.read().splitlines()
    try:
        df = parse_input(raw_lines)
    except ValueError as err:
        print(f"Error: {err}", file=sys.stderr)
        sys.exit(1)

    eligible_df = filter_and_sort_students(df)
    if eligible_df.empty:
        print("No Eligible Students")
        return

    print(f"Total Eligible Students: {len(eligible_df)}")
    print(eligible_df.to_string(index=False))


if __name__ == "__main__":
    main()
