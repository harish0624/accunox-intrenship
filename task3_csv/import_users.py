import csv
import re
import sqlite3
from pathlib import Path


DATABASE_PATH = Path(__file__).with_name("users.db")
CSV_PATH = Path(__file__).with_name("users.csv")
EMAIL_PATTERN = re.compile(r"[^@\s]+@[^@\s]+\.[^@\s]+")


def init_db(conn):
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE
        )
        """
    )


def is_valid_email(email):
    return EMAIL_PATTERN.fullmatch(email) is not None


def import_users(conn, csv_path):
    inserted = 0
    duplicates = 0
    invalid = 0

    with open(csv_path, newline="", encoding="utf-8-sig") as csv_file:
        reader = csv.DictReader(csv_file)
        fieldnames = reader.fieldnames or []

        missing_columns = {"name", "email"} - set(fieldnames)
        if missing_columns:
            missing = ", ".join(sorted(missing_columns))
            raise ValueError(f"Missing required CSV column(s): {missing}")

        with conn:
            for row in reader:
                name = (row.get("name") or "").strip()
                email = (row.get("email") or "").strip().lower()

                if not name or not is_valid_email(email):
                    print(f"Skipping invalid row at line {reader.line_num}")
                    invalid += 1
                    continue

                cursor = conn.execute(
                    "INSERT OR IGNORE INTO users (name, email) VALUES (?, ?)",
                    (name, email),
                )

                if cursor.rowcount:
                    inserted += 1
                else:
                    duplicates += 1

    print(f"Inserted: {inserted}")
    print(f"Duplicates ignored: {duplicates}")
    print(f"Invalid rows skipped: {invalid}")


def show_users(conn):
    rows = conn.execute(
        "SELECT id, name, email FROM users ORDER BY id"
    ).fetchall()

    print("\nUsers:")
    for user_id, name, email in rows:
        print(f"{user_id}: {name} <{email}>")


def main():
    try:
        conn = sqlite3.connect(DATABASE_PATH)
    except sqlite3.Error as error:
        print(f"Could not open the database: {error}")
        return

    try:
        init_db(conn)
        import_users(conn, CSV_PATH)
        show_users(conn)
    except FileNotFoundError:
        print(f"CSV file not found: {CSV_PATH}")
    except (ValueError, csv.Error, sqlite3.Error) as error:
        print(f"Could not import users: {error}")
    finally:
        conn.close()


if __name__ == "__main__":
    main()
