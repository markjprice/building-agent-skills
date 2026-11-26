"""Clean up a task tracker export for the weekly-status-update skill.

What it does:
1. Reads the CSV file you name. It never changes that file.
2. Removes rows that are exact duplicates.
3. Converts every date in the "Due date" column to the format 2026-10-30.
4. Adds a column called days_late. It's 0 if the task isn't late or is finished.
5. Saves the result as cleaned-tasks.csv in the same folder as the original.

It doesn't use the internet.

Usage:
    python clean_tasks.py tracker-export.csv
    python clean_tasks.py tracker-export.csv --today 2026-11-06
"""
import csv
import sys
from datetime import date, datetime
from pathlib import Path

DATE_FORMATS = ["%Y-%m-%d", "%m/%d/%Y", "%b %d, %Y", "%B %d, %Y", "%d %b %Y"]
FINISHED = {"done", "complete", "completed", "closed"}


def stop(message):
    print("Error: " + message)
    sys.exit(1)


def parse_date(text):
    for fmt in DATE_FORMATS:
        try:
            return datetime.strptime(text.strip(), fmt).date()
        except ValueError:
            pass
    return None


def find_column(headers, name):
    for header in headers:
        if header.strip().lower() == name.lower():
            return header
    stop(f'missing column "{name}". Columns found: {", ".join(headers)}')


def main():
    args = sys.argv[1:]
    if not args:
        stop("give the name of the tracker export, such as tracker-export.csv")
    source = Path(args[0])
    today = date.today()
    if "--today" in args:
        try:
            today = datetime.strptime(args[args.index("--today") + 1], "%Y-%m-%d").date()
        except (IndexError, ValueError):
            stop("after --today, give a date in the format 2026-11-06")
    if not source.exists():
        stop(f"can't find the file {source}")

    with source.open(newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        if not reader.fieldnames:
            stop(f"{source} is empty")
        headers = reader.fieldnames
        rows = list(reader)
    if not rows:
        stop(f"{source} has a header row but no tasks")

    due_col = find_column(headers, "Due date")
    status_col = find_column(headers, "Status")

    seen, cleaned, duplicates = set(), [], 0
    for row in rows:
        key = tuple(row[h] for h in headers)
        if key in seen:
            duplicates += 1
            continue
        seen.add(key)
        due = parse_date(row[due_col] or "")
        if due is None:
            print(f'Warning: no valid due date for "{", ".join(key)}". days_late left blank.')
            row[due_col], row["days_late"] = row[due_col] or "", ""
        else:
            row[due_col] = due.isoformat()
            finished = row[status_col].strip().lower() in FINISHED
            row["days_late"] = 0 if finished else max(0, (today - due).days)
        cleaned.append(row)

    target = source.with_name("cleaned-tasks.csv")
    if target.resolve() == source.resolve():
        stop("the input file is already called cleaned-tasks.csv. Rename it first.")
    with target.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=headers + ["days_late"])
        writer.writeheader()
        writer.writerows(cleaned)
    late = sum(1 for row in cleaned if row["days_late"] not in ("", 0))
    print(f"Saved {target}")
    print(f"Rows read: {len(rows)}")
    print(f"Duplicates removed: {duplicates}")
    print(f"Late tasks: {late}")


if __name__ == "__main__":
    main()
