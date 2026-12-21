# Campus Computer Lab Help Desk

CS-117 Introduction to ICT, Open-Ended Lab (Class 2K26-CS16).
All data in this repository is **fictional**.

## What is in this repository

| File | Purpose |
|---|---|
| `index.html`, `style.css`, `logo.svg` | One-page help desk website (Task 1) |
| `devices_raw.csv` | Original messy device records |
| `clean_data.py` | Script that cleans the raw CSV and prints each decision |
| `devices_clean.csv` | Cleaned device records |
| `build_db.py`, `devices.db` | Imports the clean CSV into a SQLite database |
| `queries.sql` | Three SQL queries for lab staff |
| `backup_estimator.py` | Backup size and time estimator (Task 3) |
| `report.md` | Lab report |

## How to run

**Website**

```
python -m http.server 8000
```

Open http://localhost:8000 in a browser. Press F12 and open the Network tab to see the requests.
To see the deliberate 404, click "Check my ticket status" or open http://localhost:8000/ticket-status.html.

**Data and SQL**

```
python clean_data.py      # raw CSV -> devices_clean.csv
python build_db.py        # devices_clean.csv -> devices.db
```

Then open `devices.db` in DB Browser for SQLite and run the queries from `queries.sql`.

**Backup estimator**

```
python backup_estimator.py
```

Requires Python 3 only (no extra packages).
