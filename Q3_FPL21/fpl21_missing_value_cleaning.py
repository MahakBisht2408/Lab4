"""Q3_FPL21: Missing-Value Cleaning and Group Summary.

Reads n category-value records into a Pandas DataFrame (with 'NA' parsed as NaN),
imputes missing values using the mean of each record's own category, prints the
missing-value count and category-wise averages (alphabetical, 2 decimal places),
and saves the cleaned DataFrame without index to cleaned_data.csv.
"""

import io
import sys
from pathlib import Path
import pandas as pd


def parse_input(lines: list[str]) -> pd.DataFrame:
    """Parse and validate category-value records into a Pandas DataFrame."""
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
        raise ValueError(f"Expected {n} record lines, got {len(record_lines)}.")

    if n == 0:
        return pd.DataFrame(columns=["category", "value"])

    for line in record_lines:
        parts = line.split()
        if len(parts) != 2:
            raise ValueError(
                f"Each record must have 2 fields (category value), got: {line!r}"
            )

    csv_buffer = io.StringIO("\n".join(record_lines))
    df = pd.read_csv(
        csv_buffer,
        sep=r"\s+",
        names=["category", "value"],
        dtype={"category": str, "value": str},
        na_values={"value": ["NA"]},
        keep_default_na=False,
    )

    try:
        df["value"] = pd.to_numeric(df["value"], errors="raise")
    except ValueError as exc:
        raise ValueError("All non-NA values must be valid numbers.") from exc

    return df


def clean_and_summarize(df: pd.DataFrame) -> tuple[pd.DataFrame, int, pd.Series]:
    """Impute missing values by category mean and compute alphabetical summary."""
    cleaned = df.copy()
    missing_count = int(cleaned["value"].isna().sum())

    if cleaned.empty:
        return cleaned, missing_count, pd.Series(dtype=float)

    category_means = cleaned.groupby("category")["value"].transform("mean")
    cleaned["value"] = cleaned["value"].fillna(category_means)

    if cleaned["value"].isna().any():
        bad_cats = sorted(cleaned.loc[cleaned["value"].isna(), "category"].unique().tolist())
        raise ValueError(
            f"Category/categories have no non-missing values: {', '.join(bad_cats)}"
        )

    summary = (
        cleaned.groupby("category")["value"]
        .mean()
        .sort_index(key=lambda idx: idx.str.casefold())
    )
    return cleaned, missing_count, summary


def main() -> None:
    """Entry point for Missing-Value Cleaning and Group Summary."""
    raw_lines = sys.stdin.read().splitlines()
    try:
        df = parse_input(raw_lines)
        cleaned_df, missing_count, summary = clean_and_summarize(df)
    except ValueError as err:
        print(f"Error: {err}", file=sys.stderr)
        sys.exit(1)

    output_csv = Path(__file__).resolve().parent / "cleaned_data.csv"
    cleaned_df.to_csv(output_csv, index=False)

    print(f"Missing Values Filled: {missing_count}")
    print("Category Averages:")
    if summary.empty:
        print("(none)")
    else:
        for category, avg in summary.items():
            print(f"{category}: {avg:.2f}")


if __name__ == "__main__":
    main()
