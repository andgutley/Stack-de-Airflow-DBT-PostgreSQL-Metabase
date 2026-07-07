import os
import random
import requests
import psycopg2


API_URL = "https://openlibrary.org/search.json"

TOPICS = [
    "data engineering",
    "machine learning",
    "big data",
    "python",
    "artificial intelligence",
    "docker",
    "postgresql",
    "apache airflow",
	"cocina",
    "data science"
]


def conectar_postgres():
    return psycopg2.connect(
        host=os.getenv("POSTGRES_HOST"),
        database=os.getenv("POSTGRES_DB"),
        user=os.getenv("POSTGRES_USER"),
        password=os.getenv("POSTGRES_PASSWORD"),
        port=os.getenv("POSTGRES_PORT")
    )


def obtener_libros(topic):
    params = {
        "q": topic,
        "limit": 50
    }

    try:
        response = requests.get(API_URL, params=params, timeout=30)

        if response.status_code != 200:
            print(f"Error API Open Library. Status code: {response.status_code}")
            print("No se insertan libros en esta ejecución.")
            return []

        return response.json().get("docs", [])

    except requests.exceptions.RequestException as e:
        print(f"Error conectando con Open Library: {e}")
        print("No se insertan libros en esta ejecución.")
        return []


def insertar_libros(cursor, books):
    insertados = 0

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

        if cursor.rowcount == 1:
            insertados += 1

    return insertados


def main():
    topic = random.choice(TOPICS)

    print(f"Buscando libros sobre: {topic}")

    books = obtener_libros(topic)

    conn = conectar_postgres()
    cursor = conn.cursor()

    nuevos = insertar_libros(cursor, books)

    conn.commit()
    cursor.close()
    conn.close()

    print(f"Carga continuada finalizada. Libros nuevos insertados: {nuevos}")


if __name__ == "__main__":
    main()
