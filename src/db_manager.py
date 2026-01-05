import psycopg2
from typing import List, Tuple, Optional
from config import DB_NAME, DB_USER, DB_PASSWORD, DB_HOST, DB_PORT


class DBManager:
    """Класс для управления данными в базе данных PostgreSQL."""

    def __init__(self) -> None:
        """Инициализирует соединение с базой данных."""
        self.conn = psycopg2.connect(
            database=DB_NAME,
            user=DB_USER,
            password=DB_PASSWORD,
            host=DB_HOST,
            port=DB_PORT
        )
        self.conn.autocommit = False

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        self.conn.close()

    def get_companies_and_vacancies_count(self) -> List[Tuple]:
        """
        Получает список всех компаний и количество вакансий у каждой компании.

        Returns:
            List[Tuple]: Список кортежей (название компании, количество вакансий).
        """
        with self.conn.cursor() as cur:
            cur.execute("""
                SELECT e.name, COUNT(v.vacancy_id) 
                FROM employers e 
                LEFT JOIN vacancies v ON e.employer_id = v.employer_id 
                GROUP BY e.employer_id, e.name 
                ORDER BY COUNT(v.vacancy_id) DESC
            """)
            return cur.fetchall()

    def get_all_vacancies(self) -> List[Tuple]:
        """
        Получает список всех вакансий с указанием названия компании,
        названия вакансии, зарплаты и ссылки на вакансию.

        Returns:
            List[Tuple]: Список кортежей (компания, должность, мин. зарплата,
                          макс. зарплата, валюта, ссылка).
        """
        with self.conn.cursor() as cur:
            cur.execute("""
                SELECT e.name, v.title, v.salary_from, v.salary_to, 
                       v.currency, v.alternate_url 
                FROM vacancies v 
                JOIN employers e ON v.employer_id = e.employer_id 
                ORDER BY e.name, v.salary_from DESC NULLS LAST
            """)
            return cur.fetchall()

    def get_avg_salary(self) -> Optional[float]:
        """
        Получает среднюю зарплату по вакансиям.

        Returns:
            Optional[float]: Средняя зарплата или None, если данных нет.
        """
        with self.conn.cursor() as cur:
            cur.execute("""
                SELECT AVG((COALESCE(salary_from, 0) + COALESCE(salary_to, 0)) / 2.0)
                FROM vacancies 
                WHERE salary_from IS NOT NULL OR salary_to IS NOT NULL
            """)
            result = cur.fetchone()[0]
            return float(result) if result else None

    def get_vacancies_with_higher_salary(self) -> List[Tuple]:
        """
        Получает список всех вакансий, у которых зарплата выше средней по всем вакансиям.

        Returns:
            List[Tuple]: Список вакансий с зарплатой выше средней.
        """
        avg_salary = self.get_avg_salary()
        if avg_salary is None:
            return []

        with self.conn.cursor() as cur:
            cur.execute("""
                SELECT e.name, v.title, v.salary_from, v.salary_to, 
                       v.currency, v.alternate_url 
                FROM vacancies v 
                JOIN employers e ON v.employer_id = e.employer_id 
                WHERE (COALESCE(v.salary_from, 0) + COALESCE(v.salary_to, 0)) / 2.0 > %s
                ORDER BY (COALESCE(v.salary_from, 0) + COALESCE(v.salary_to, 0)) / 2.0 DESC
            """, (avg_salary,))
            return cur.fetchall()

    def get_vacancies_with_keyword(self, keyword: str) -> List[Tuple]:
        """
        Получает список всех вакансий, в названии которых содержатся переданные слова.

        Args:
            keyword (str): Ключевое слово для поиска.

        Returns:
            List[Tuple]: Список найденных вакансий.
        """
        with self.conn.cursor() as cur:
            cur.execute("""
                SELECT e.name, v.title, v.salary_from, v.salary_to, 
                       v.currency, v.alternate_url 
                FROM vacancies v 
                JOIN employers e ON v.employer_id = e.employer_id 
                WHERE v.title ILIKE %s 
                ORDER BY e.name, v.title
            """, (f"%{keyword}%",))
            return cur.fetchall()

    def close(self) -> None:
        """Закрывает соединение с базой данных."""
        self.conn.close()