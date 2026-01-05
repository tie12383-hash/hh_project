#!/usr/bin/env python3
"""
Скрипт для заполнения базы данных данными о работодателях и вакансиях.
"""
import sys
import os

# Добавляем корневую директорию проекта в путь Python
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.api_client import get_employer_data, get_vacancies_by_employer
from src.utils import parse_employer_data, parse_vacancy_data
from src.database import get_connection

# Список ID известных IT-компаний на HH (можно изменить)
EMPLOYER_IDS = [
    15478,  # VK
    1740,  # Яндекс
    1122462,  # Сбер
    78638,  # Тинькофф
    80,  # Авито
    2324020,  # Ozon
    3776,  # МТС
    4181,  # Beeline
    3125,  # Kaspersky
    1057  # Лаборатория Касперского
]


def insert_employer(conn, employer):
    """Вставляет или обновляет данные работодателя в БД."""
    with conn.cursor() as cur:
        cur.execute("""
            INSERT INTO employers (employer_id, name, alternate_url, logo_url, description)
            VALUES (%s, %s, %s, %s, %s)
            ON CONFLICT (employer_id) DO UPDATE SET
                name = EXCLUDED.name,
                alternate_url = EXCLUDED.alternate_url,
                logo_url = EXCLUDED.logo_url,
                description = EXCLUDED.description
        """, (employer.employer_id, employer.name, employer.alternate_url,
              employer.logo_url, employer.description))
    conn.commit()


def insert_vacancy(conn, vacancy):
    """Вставляет или обновляет данные вакансии в БД."""
    with conn.cursor() as cur:
        cur.execute("""
            INSERT INTO vacancies 
                (vacancy_id, employer_id, title, salary_from, salary_to, 
                 currency, gross, alternate_url, published_at, requirement, responsibility)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
            ON CONFLICT (vacancy_id) DO UPDATE SET
                employer_id = EXCLUDED.employer_id,
                title = EXCLUDED.title,
                salary_from = EXCLUDED.salary_from,
                salary_to = EXCLUDED.salary_to,
                currency = EXCLUDED.currency,
                gross = EXCLUDED.gross,
                alternate_url = EXCLUDED.alternate_url,
                published_at = EXCLUDED.published_at,
                requirement = EXCLUDED.requirement,
                responsibility = EXCLUDED.responsibility
        """, (vacancy.vacancy_id, vacancy.employer_id, vacancy.title,
              vacancy.salary_from, vacancy.salary_to, vacancy.currency,
              vacancy.gross, vacancy.alternate_url, vacancy.published_at,
              vacancy.requirement, vacancy.responsibility))
    conn.commit()


def main():
    """Основная функция заполнения базы данных."""
    conn = get_connection()

    for emp_id in EMPLOYER_IDS:
        print(f"Обработка работодателя ID {emp_id}...")

        # Получаем данные работодателя
        emp_data = get_employer_data(emp_id)
        if not emp_data:
            print(f"  Не удалось получить данные работодателя {emp_id}")
            continue

        employer = parse_employer_data(emp_data)
        insert_employer(conn, employer)
        print(f"  Добавлен работодатель: {employer.name}")

        # Получаем вакансии работодателя
        vacancies_data = get_vacancies_by_employer(emp_id)
        vacancies_count = 0

        for vac_data in vacancies_data:
            vacancy = parse_vacancy_data(vac_data)
            insert_vacancy(conn, vacancy)
            vacancies_count += 1

        print(f"  Добавлено вакансий: {vacancies_count}")

    conn.close()
    print("\nЗаполнение базы данных завершено!")


if __name__ == "__main__":
    main()