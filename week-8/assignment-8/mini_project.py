import csv

path = "../data/messy_data.csv"

clean_rows = []
skipped = []
attempted = 0

try:
    with open(path, newline="") as f:
        reader = csv.DictReader(f)
        for row_number, row in enumerate(reader, start=1):
            attempted += 1
            try:
                if None in row:
                    skipped.append(f"Row {row_number}: extra column detected — skipped")
                    continue
                amount = float(row["amount"])
                clean_rows.append({
                    "name": row["name"],
                    "category": row["category"],
                    "amount": amount,
                })
            except ValueError:
                skipped.append(
                    f"Row {row_number}: ValueError — could not convert {row['amount']!r} to float"
                )
            except KeyError as e:
                skipped.append(f"Row {row_number}: KeyError — missing column {e}")
            except TypeError:
                skipped.append(f"Row {row_number}: missing amount — skipped")
except FileNotFoundError:
    print(f"Error: {path} not found.")
else:
    print("=== CSV Report ===")
    print(f"Rows attempted:  {attempted}")
    print(f"Rows parsed:     {len(clean_rows)}")
    print(f"Rows skipped:    {len(skipped)}")
    print("\nSkipped rows:")
    for message in skipped:
        print(f"  {message}")
    print("\nClean data:")
    for r in clean_rows:
        print(f"  {r['name']} | {r['category']} | ${r['amount']:.2f}")
