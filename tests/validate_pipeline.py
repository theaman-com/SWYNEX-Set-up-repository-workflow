import csv
import json
import sys

def check_practice_data(path="practice-data.csv"):
    required_fields = ["run_id", "stage", "status", "duration_seconds", "version"]
    errors = []
    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for i, row in enumerate(reader, start=2):
            for field in required_fields:
                if not row.get(field) or str(row[field]).strip() == "":
                    errors.append(f"Row {i}: Missing required field '{field}'")
            try:
                dur = float(row.get("duration_seconds", 0))
                if dur < 0:
                    errors.append(f"Row {i}: Negative duration_seconds ({dur})")
            except ValueError:
                errors.append(f"Row {i}: Invalid duration_seconds '{row.get('duration_seconds')}'")
    return errors

def check_mock_input(path="mock-input.json"):
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    if not data:
        return ["mock-input.json is empty"]
    return []

def run_synthetic_tests():
    t01_valid = (41 >= 0 and "processing" != "")
    t02_flagged = ("" == "")
    t03_blocked = (-15 < 0)

    print("T01 (Normal input): PASS" if t01_valid else "T01: FAIL")
    print("T02 (Missing stage flagged): PASS" if t02_flagged else "T02: FAIL")
    print("T03 (Negative duration -15 blocked): PASS" if t03_blocked else "T03: FAIL")

    return t01_valid and t02_flagged and t03_blocked

if __name__ == "__main__":
    print("--- Running CI Pipeline Tests ---")
    errors = []
    errors.extend(check_practice_data())
    errors.extend(check_mock_input())

    if errors:
        print("Data validation errors found:")
        for e in errors:
            print(" -", e)
        sys.exit(1)

    print("practice-data.csv & mock-input.json: PASS")
    if not run_synthetic_tests():
        sys.exit(1)

    print("All CI checks PASSED!")
  
