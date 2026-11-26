"""Clean up a client's monthly ledger for the client-ledger-cleanup skill.

What it does:
1. Reads the CSV file you name. It never changes that file.
2. Removes rows that are exact duplicates.
3. Converts every date in the "Date" column to the format 2026-10-30.
4. Adds a "Flag" column for rows with a missing or unknown category,
   an unreadable date, or an amount that isn't a number.
5. Saves the result beside the original, ending in -cleaned.csv.
6. Prints a summary: rows read, duplicates removed, dates changed, items flagged.

It never changes an amount, and it doesn't use the internet.

Usage:
    python clean_ledger.py october-ledger.csv --categories ../references/categories.md
"""
import csv
import sys
from datetime import datetime
from pathlib import Path

DATE_FORMATS = ["%Y-%m-%d", "%m/%d/%Y", "%m/%d/%y", "%b %d, %Y", "%B %d, %Y", "%d %b %Y"]
REQUIRED = ["Date", "Description", "Amount", "Category"]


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


def read_categories(path):
    if not path.exists():
        stop(f"can't find the categories file {path}")
    lines = path.read_text(encoding="utf-8").splitlines()
    return {line[2:].strip() for line in lines if line.startswith("- ")}


def main():
    args = sys.argv[1:]
    if not args:
        stop("give the name of the ledger file, such as october-ledger.csv")
    source = Path(args[0])
    if not source.exists():
        stop(f"can't find the file {source}")
    categories = None
    if "--categories" in args:
        try:
            categories = read_categories(Path(args[args.index("--categories") + 1]))
        except IndexError:
            stop("after --categories, give the path to the categories file")

    with source.open(newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        if not reader.fieldnames:
            stop(f"{source} is empty")
        headers = [h.strip() for h in reader.fieldnames]
        rows = [{k.strip(): (v or "") for k, v in row.items()} for row in reader]
    missing = [c for c in REQUIRED if c not in headers]
    if missing:
        stop(f'missing column "{missing[0]}". Columns found: {", ".join(headers)}')
    if not rows:
        stop(f"{source} has a header row but no transactions")

    seen, cleaned = set(), []
    duplicates = dates_changed = flagged = 0
    for row in rows:
        key = tuple(row[h] for h in headers)
        if key in seen:
            duplicates += 1
            continue
        seen.add(key)
        reasons = []
        parsed = parse_date(row["Date"])
        if parsed is None:
            reasons.append("unreadable date")
        elif parsed.isoformat() != row["Date"].strip():
            row["Date"] = parsed.isoformat()
            dates_changed += 1
        try:
            float(row["Amount"].replace(",", ""))
        except ValueError:
            reasons.append("amount isn't a number")
        category = row["Category"].strip()
        if not category:
            reasons.append("no category")
        elif categories is not None and category not in categories:
            reasons.append(f'unknown category "{category}"')
        row["Flag"] = "; ".join(reasons)
        flagged += bool(reasons)
        cleaned.append(row)

    target = source.with_name(source.stem + "-cleaned.csv")
    with target.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=headers + ["Flag"])
        writer.writeheader()
        writer.writerows(cleaned)
    print(f"Saved {target}")
    print(f"Rows read: {len(rows)}")
    print(f"Duplicates removed: {duplicates}")
    print(f"Dates changed: {dates_changed}")
    print(f"Items flagged: {flagged}")


if __name__ == "__main__":
    main()
