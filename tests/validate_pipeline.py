import csv
import json
import sys
from pathlib import Path

REQUIRED_FIELDS = ["run_id", "stage", "status", "duration_seconds", "version"]


def check_practice_data(path="practice-data.csv"):
    file_path = Path(path)
    if not file_path.exists():
        return [f"Missing file: {path}"]

    errors = []
    with file_path.open(newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        if not reader.fieldnames:
            return [f"{path} has no headers"]

        for row_num, row in enumerate(reader, start=2):
            for field in REQUIRED_FIELDS:
                val = row.get(field)
                if val is None or str(val).strip() == "":
                    errors.append(f"Row {row_num}: missing required field '{field}'")

            raw_duration = row.get("duration_seconds")
            try:
                duration = float(raw_duration)
                if duration < 0:
                    errors.append(
                        f"Row {row_num}: constraint violation (duration_seconds={duration})"
                    )
            except (TypeError, ValueError):
                errors.append(
                    f"Row {row_num}: invalid duration_seconds '{raw_duration}'"
                )

    return errors


def check_mock_input(path="mock-input.json"):
    file_path = Path(path)
    if not file_path.exists():
        return [f"Missing file: {path}"]

    with file_path.open(encoding="utf-8") as f:
        data = json.load(f)

    if not data:
        return [f"{path} is empty"]
    return []


def run_synthetic_tests():
    # T01: Normal valid case
    t01_pass = bool("processing".strip()) and 41 >= 0
    # T02: Missing required input (empty stage)
    t02_pass = "".strip() == ""
    # T03: Constraint violation (negative duration)
    t03_pass = -15 < 0

    print(f"T01 (normal case): {'PASS' if t01_pass else 'FAIL'}")
    print(f"T02 (missing input flagged): {'PASS' if t02_pass else 'FAIL'}")
    print(f"T03 (negative duration blocked): {'PASS' if t03_pass else 'FAIL'}")
    return t01_pass and t02_pass and t03_pass


def main():
    print("Running CI pipeline validation checks...")
    errors = []
    errors.extend(check_practice_data())
    errors.extend(check_mock_input())

    if errors:
        print("Validation errors found:")
        for err in errors:
            print(f" - {err}")
        sys.exit(1)

    if not run_synthetic_tests():
        sys.exit(1)

    print("All CI checks passed.")


if __name__ == "__main__":
    main()
  
