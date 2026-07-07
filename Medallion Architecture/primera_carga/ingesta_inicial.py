import os
import requests
import psycopg2


API_URL = "https://openlibrary.org/search.json"
QUERY = "data engineering"


conn = psycopg2.connect(
    host=os.getenv("POSTGRES_HOST"),
    database=os.getenv("POSTGRES_DB"),
    user=os.getenv("POSTGRES_USER"),
    password=os.getenv("POSTGRES_PASSWORD"),
    port=os.getenv("POSTGRES_PORT")
)

cursor = conn.cursor()

cursor.execute("CREATE SCHEMA IF NOT EXISTS raw;")
cursor.execute("CREATE SCHEMA IF NOT EXISTS staging;")
cursor.execute("CREATE SCHEMA IF NOT EXISTS marts;")

cursor.execute("""
CREATE TABLE IF NOT EXISTS raw.books (
    work_id TEXT PRIMARY KEY,
    title TEXT,
    author TEXT,
    first_publish_year INTEGER,
    edition_count INTEGER,
    language TEXT
);
""")

params = {
    "q": QUERY,
    "limit": 100
}

response = requests.get(API_URL, params=params)
response.raise_for_status()

data = response.json()
books = data["docs"]

for book in books:
    work_id = book.get("key")
    title = book.get("title")
    author = book.get("author_name", ["Unknown"])[0]
    first_publish_year = book.get("first_publish_year")
    edition_count = book.get("edition_count")
    language = book.get("language", ["unknown"])[0]

    cursor.execute("""
        INSERT INTO raw.books (
            work_id,
            title,
            author,
            first_publish_year,
            edition_count,
            language
        )
        VALUES (%s, %s, %s, %s, %s, %s)
        ON CONFLICT (work_id) DO NOTHING;
    """, (
        work_id,
        title,
        author,
        first_publish_year,
        edition_count,
        language
    ))

conn.commit()

cursor.close()
conn.close()

print("Carga inicial de libros completada correctamente.")
