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