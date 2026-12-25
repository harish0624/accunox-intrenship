# AccuKnox Internship Tasks

This repository contains three tasks under `Project_Assesment_1`: a book API
importer, a student scores chart, and a CSV-to-SQLite importer.

## Task 1: Fetch and Store Books

This small Node.js script fetches book data from the Open Library API and saves it
in a local SQLite database. It then prints the stored books in a table.

The API query currently looks for "the lord of the rings". Each result is stored
with its title, author(s), and first publication year.

### Requirements

- Node.js 22 or newer
- An internet connection

The script uses Node's built-in `node:sqlite` module, so there are no npm packages
to install.

### Running it

From the repository root:

```powershell
Set-Location Project_Assesment_1/task1_books
node api.js
```

The script creates `books.db` if it does not already exist. It also creates a
`books` table and inserts the API results. Running it again updates existing
records and adds any new ones.

You should see a table of books in the terminal. Node may print an experimental
warning for `node:sqlite`; that warning does not stop the script from running.

### Database

The `books` table has these columns:

| Column | Type | Description |
| --- | --- | --- |
| `id` | TEXT | Open Library work key, used as the primary key |
| `title` | TEXT | Book title |
| `author` | TEXT | Author names, separated by commas |
| `publication_year` | INTEGER | First publication year, when available |

The database file is created in the same folder where the script is run.

## Task 2: Create a Student Scores Chart

This Python script reads student scores from a local JSON endpoint, skips
records without a valid score, calculates the average, and creates a bar chart.

### Requirements

- Python 3
- Packages listed in `requirements.txt`

Install the packages from the repository root:

```powershell
python -m pip install -r Project_Assesment_1/requirements.txt
```

Start the local JSON server from the repository root:

```powershell
python -m http.server 8000 --directory Project_Assesment_1/task2_scores/data
```

In another terminal, run the script from the repository root:

```powershell
Set-Location Project_Assesment_1/task2_scores
python scores.py
```

The chart is saved as `Project_Assesment_1/task2_scores/scores.png`. Scores must
be numbers from 0 to 100; malformed records and invalid scores are reported in
the terminal.

## Task 3: Import Users from CSV

The CSV importer reads `Project_Assesment_1/task3_csv/users.csv`, creates
`Project_Assesment_1/task3_csv/users.db`, and prints the imported users.

From the repository root, run:

```powershell
python Project_Assesment_1/task3_csv/import_users.py
```

The CSV needs `name` and `email` columns. Email validation checks for a basic
address shape, such as `name@example.com`. It does not verify that the address
exists or belongs to the person; that would require a confirmation step.