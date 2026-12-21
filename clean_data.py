"""Clean devices_raw.csv and save devices_clean.csv.

Every decision is printed so it can be copied into report.md.
"""
import csv

with open("devices_raw.csv", newline="") as f:
    rows = list(csv.DictReader(f))

cleaned = []
for row in rows:
    # Decision 1: remove extra spaces from every value.
    row = {k: v.strip() for k, v in row.items()}
    # Decision 2: one capitalisation style (Title Case) for type and status.
    row["device_type"] = row["device_type"].title()
    row["status"] = row["status"].title()
    cleaned.append(row)

# Decision 3: a repeated device_id is the same physical device.
# Keep the row that has a status; drop the row with the missing status.
best = {}
for row in cleaned:
    did = row["device_id"]
    if did not in best:
        best[did] = row
    elif best[did]["status"] == "" and row["status"] != "":
        print(f"Replaced duplicate {did}: kept the row that has a status")
        best[did] = row
    else:
        print(f"Dropped duplicate {did}: kept the first row")

final = list(best.values())

# Decision 4: any device that still has no status is marked Unknown
# (instead of guessing), so it is visible and can be checked by staff.
for row in final:
    if row["status"] == "":
        row["status"] = "Unknown"
        print(f"{row['device_id']}: missing status set to Unknown")

with open("devices_clean.csv", "w", newline="") as f:
    writer = csv.DictWriter(
        f, fieldnames=["device_id", "device_type", "status", "assigned_to"]
    )
    writer.writeheader()
    writer.writerows(final)

print(f"Raw rows: {len(rows)}  Clean rows: {len(final)}")
