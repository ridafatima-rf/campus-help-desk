"""Import devices_clean.csv into a new SQLite database (devices.db)."""
import csv
import os
import sqlite3

if os.path.exists("devices.db"):
    os.remove("devices.db")

conn = sqlite3.connect("devices.db")
conn.execute(
    """CREATE TABLE devices (
           device_id   TEXT PRIMARY KEY,
           device_type TEXT NOT NULL,
           status      TEXT NOT NULL,
           assigned_to TEXT NOT NULL
       )"""
)

with open("devices_clean.csv", newline="") as f:
    rows = [
        (r["device_id"], r["device_type"], r["status"], r["assigned_to"])
        for r in csv.DictReader(f)
    ]

conn.executemany("INSERT INTO devices VALUES (?, ?, ?, ?)", rows)
conn.commit()
print(f"Imported {len(rows)} rows into devices.db")
conn.close()
