import csv

filename = input("File name (without .csv): ").strip() + ".csv"
columns = [c.strip() for c in input("Column names (comma separated): ").split(",") if c.strip()]
if not columns:
    raise SystemExit("At least one column is required.")

with open(filename, "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(columns)
    count = 0
    while True:
        print(f"\nRecord {count + 1}")
        writer.writerow([input(f"{c}: ").strip() for c in columns])
        count += 1
        if input("Add another? (y/n): ").strip().lower() != "y":
            break

print(f"\n{count} record(s) saved to {filename}\n")
with open(filename, encoding="utf-8") as f:
    print(f.read())