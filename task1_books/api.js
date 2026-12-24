const { DatabaseSync } = require("node:sqlite");

const API_URL = "https://openlibrary.org/search.json";
const DATABASE_FILE = "books.db";

function createDatabase() {
    const database = new DatabaseSync(DATABASE_FILE);

    database.exec(`
        CREATE TABLE IF NOT EXISTS books (
            id TEXT PRIMARY KEY,
            title TEXT NOT NULL,
            author TEXT NOT NULL,
            publication_year INTEGER
        )
    `);

    return database;
}

async function fetchBooks() {
    const url = new URL(API_URL);
    url.searchParams.set("q", "the lord of the rings");
    url.searchParams.set("fields", "key,title,author_name,first_publish_year");
    url.searchParams.set("limit", "20");

    const response = await fetch(url);

    if (!response.ok) {
        throw new Error(`API request failed with status ${response.status}`);
    }

    const data = await response.json();

    if (!Array.isArray(data.docs)) {
        throw new Error("API response did not contain a docs array");
    }

    return data.docs;
}

function saveBooks(database, books) {
    const insertBook = database.prepare(`
        INSERT OR REPLACE INTO books (id, title, author, publication_year)
        VALUES (?, ?, ?, ?)
    `);

    database.exec("BEGIN");

    try {
        for (const book of books) {
            if (!book.key || !book.title) {
                continue;
            }

            insertBook.run(
                book.key,
                book.title,
                Array.isArray(book.author_name)
                    ? book.author_name.join(", ")
                    : "Unknown",
                Number.isInteger(book.first_publish_year)
                    ? book.first_publish_year
                    : null
            );
        }

        database.exec("COMMIT");
    } catch (error) {
        database.exec("ROLLBACK");
        throw error;
    }
}

function displayBooks(database) {
    const books = database.prepare(`
        SELECT title, author, publication_year
        FROM books
        ORDER BY title, publication_year
    `).all();

    console.log(`Stored ${books.length} books:`);
    console.table(books);
}

async function main() {
    const database = createDatabase();

    try {
        const books = await fetchBooks();
        saveBooks(database, books);
        displayBooks(database);
    } finally {
        database.close();
    }
}

main().catch((error) => {
    console.error("Failed to retrieve and store books:", error.message);
    process.exitCode = 1;
});