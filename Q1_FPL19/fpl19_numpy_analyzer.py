"""Q1_FPL19: NumPy Array Analyzer.

Reads an integer n (2 <= n <= 100) and n space-separated integers from stdin,
then prints summary statistics, odd-indexed elements, and a vectorized offset.
"""

import sys
import numpy as np


def parse_input(lines: list[str]) -> np.ndarray:
    """Parse and validate input lines into a 1D integer NumPy array."""
    non_empty = [line.strip() for line in lines if line.strip()]
    if len(non_empty) < 2:
        raise ValueError("Expected two non-empty lines: integer n and n space-separated integers.")

    try:
        n = int(non_empty[0])
    except ValueError as exc:
        raise ValueError(f"First line must be an integer, got: {non_empty[0]!r}") from exc

    if not (2 <= n <= 100):
        raise ValueError(f"n must satisfy 2 <= n <= 100, got {n}.")

    tokens = non_empty[1].split()
    if len(tokens) != n:
        raise ValueError(f"Expected {n} integers on the second line, got {len(tokens)}.")

    try:
        values = [int(tok) for tok in tokens]
    except ValueError as exc:
        raise ValueError("All array elements must be valid integers.") from exc

    return np.array(values, dtype=int)


def analyze_array(arr: np.ndarray) -> dict[str, object]:
    """Compute max, min, mean, odd-indexed slice, and arr + 5."""
    mean_val = float(np.mean(arr))
    # Avoid displaying -0.00 due to floating-point sign edge cases.
    if abs(mean_val) < 1e-12:
        mean_val = 0.0

    return {
        "max": int(np.max(arr)),
        "min": int(np.min(arr)),
        "mean": mean_val,
        "odd_indices": arr[1::2],
        "plus_five": arr + 5,
    }


def main() -> None:
    """Entry point for the NumPy Array Analyzer."""
    np.set_printoptions(threshold=sys.maxsize, linewidth=sys.maxsize)
    raw_lines = sys.stdin.read().splitlines()
    try:
        arr = parse_input(raw_lines)
    except ValueError as err:
        print(f"Error: {err}", file=sys.stderr)
        sys.exit(1)

    results = analyze_array(arr)
    print(f"Maximum: {results['max']}")
    print(f"Minimum: {results['min']}")
    print(f"Mean: {results['mean']:.2f}")
    print(f"Odd-Indexed Elements: {results['odd_indices']}")
    print(f"Array + 5: {results['plus_five']}")


if __name__ == "__main__":
    main()
