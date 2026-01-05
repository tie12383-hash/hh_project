import psycopg2
from psycopg2 import sql
from config import DB_NAME, DB_USER, DB_PASSWORD, DB_HOST, DB_PORT


def get_connection():
    """Возвращает соединение с базой данных."""
    return psycopg2.connect(
        database=DB_NAME,
        user=DB_USER,
        password=DB_PASSWORD,
        host=DB_HOST,
        port=DB_PORT
    )


def create_database():
    """Создаёт базу данных, если она не существует."""
    conn = psycopg2.connect(
        database="postgres",
        user=DB_USER,
        password=DB_PASSWORD,
        host=DB_HOST,
        port=DB_PORT
    )
    conn.autocommit = True
    cur = conn.cursor()

    # Проверяем существование БД
    cur.execute("SELECT 1 FROM pg_database WHERE datname = %s", (DB_NAME,))
    exists = cur.fetchone()
    if not exists:
        cur.execute(sql.SQL("CREATE DATABASE {}").format(sql.Identifier(DB_NAME)))
        print(f"База данных '{DB_NAME}' создана.")
    else:
        print(f"База данных '{DB_NAME}' уже существует.")

    cur.close()
    conn.close()


def create_tables():
    """Создаёт таблицы employers и vacancies."""
    conn = get_connection()
    cur = conn.cursor()

    # Таблица employers (работодатели)
    cur.execute("""
        CREATE TABLE IF NOT EXISTS employers (
            employer_id INTEGER PRIMARY KEY,
            name VARCHAR(255) NOT NULL,
            alternate_url VARCHAR(500),
            logo_url VARCHAR(500),
            description TEXT
        )
    """)

    # Таблица vacancies (вакансии)
    cur.execute("""
        CREATE TABLE IF NOT EXISTS vacancies (
            vacancy_id INTEGER PRIMARY KEY,
            employer_id INTEGER REFERENCES employers(employer_id) ON DELETE CASCADE,
            title VARCHAR(500) NOT NULL,
            salary_from INTEGER,
            salary_to INTEGER,
            currency VARCHAR(10),
            gross BOOLEAN,
            alternate_url VARCHAR(500),
            published_at TIMESTAMP,
            requirement TEXT,
            responsibility TEXT
        )
    """)

    conn.commit()
    cur.close()
    conn.close()
    print("Таблицы созданы (или уже существовали).")