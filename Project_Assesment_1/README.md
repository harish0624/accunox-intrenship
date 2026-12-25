# Project Assessment 1

This folder contains three tasks: a book API importer, a student scores chart,
and a CSV-to-SQLite importer.

## Task 1: Fetch and Store Books

The Node.js script in `task1_books` fetches book data from the Open Library API
and stores it in `task1_books/books.db`.

Requirements:

- Node.js 22 or newer
- An internet connection

From this folder:

```powershell
Set-Location task1_books
node api.js
```

The script creates or updates the `books` table and prints the stored records.

## Task 2: Create a Student Scores Chart

The Python script in `task2_scores` reads scores from a local JSON endpoint,
calculates the average, and saves a bar chart.

Install the Python packages from this folder:

```powershell
python -m pip install -r requirements.txt
```

Start the local JSON server:

```powershell
python -m http.server 8000 --directory task2_scores/data
```

In another terminal, run:

```powershell
Set-Location task2_scores
python scores.py
```

The chart is saved as `task2_scores/scores.png`.

## Task 3: Import Users from CSV

The importer in `task3_csv` reads `users.csv`, validates the rows, and stores
valid users in `task3_csv/users.db`.

From this folder:

```powershell
python task3_csv/import_users.py
```
