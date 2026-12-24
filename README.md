# Book API to SQLite

This small Node.js script fetches book data from the Open Library API and saves it
in a local SQLite database. It then prints the stored books in a table.

The API query currently looks for "the lord of the rings". Each result is stored
with its title, author(s), and first publication year.

## Requirements

- Node.js 22 or newer
- An internet connection

The script uses Node's built-in `node:sqlite` module, so there are no npm packages
to install.

## Running it

From the project folder:

```powershell
node api.js
```

The script creates `books.db` if it does not already exist. It also creates a
`books` table and inserts the API results. Running it again updates existing
records and adds any new ones.

You should see a table of books in the terminal. Node may print an experimental
warning for `node:sqlite`; that warning does not stop the script from running.

## Database

The `books` table has these columns:

| Column | Type | Description |
| --- | --- | --- |
| `id` | TEXT | Open Library work key, used as the primary key |
| `title` | TEXT | Book title |
| `author` | TEXT | Author names, separated by commas |
| `publication_year` | INTEGER | First publication year, when available |

The database file is created in the same folder where the script is run.

## Import users from CSV

The CSV importer reads `task3_csv/users.csv`, creates `task3_csv/users.db`, and
prints the imported users.

From the project folder, run:

```powershell
python task3_csv/import_users.py
```

The CSV needs `name` and `email` columns. Email validation checks for a basic
address shape, such as `name@example.com`. It does not verify that the address
exists or belongs to the person; that would require a confirmation step.