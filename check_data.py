import csv
import re
import sys


def check_data(filename):
    errors = []

    with open(filename, encoding="utf-8", newline="") as file:
        rows = list(csv.DictReader(file))

    print(f"File: {filename}")
    print(f"Data rows: {len(rows)}")

    # 1. Row count
    if len(rows) != 20:
        errors.append(f"Row count: expected 20, got {len(rows)}")

    seen_emails = set()

    for row_number, row in enumerate(rows, start=2):
        email = row["email"].strip()

        # 2. Duplicate email
        if email in seen_emails:
            errors.append(f"Row {row_number}: Duplicate email {email}")

        seen_emails.add(email)

        # 3. Email format
        if not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email):
            errors.append(f"Row {row_number}: Invalid email {email}")

        # 4. Age validation
        try:
            age = int(row["age"])

            if not 0 < age < 120:
                errors.append(f"Row {row_number}: Invalid age {age}")

        except ValueError:
            errors.append(f"Row {row_number}: Age is not an integer")

        # 5. Empty fields
        for field, value in row.items():
            if not value or not value.strip():
                errors.append(f"Row {row_number}: Empty field {field}")

    for error in errors:
        print(error)

    print(f"Total errors: {len(errors)}")

    if errors:
        print("RESULT: FAIL")
        return 1

    print("RESULT: PASS")
    return 0


if __name__ == "__main__":
    sys.exit(check_data(sys.argv[1]))