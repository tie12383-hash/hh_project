import requests
import time
from typing import Dict, List, Optional


def get_employer_data(employer_id: int) -> Optional[Dict]:
    """
    Получает данные о работодателе по его ID.

    Args:
        employer_id (int): ID работодателя на HH.

    Returns:
        Optional[Dict]: Словарь с данными работодателя или None в случае ошибки.
    """
    url = f"https://api.hh.ru/employers/{employer_id}"
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        time.sleep(0.1)  # Задержка, чтобы не перегружать API
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"Ошибка при запросе данных работодателя {employer_id}: {e}")
        return None


def get_vacancies_by_employer(employer_id: int, per_page: int = 100) -> List[Dict]:
    """
    Получает все вакансии указанного работодателя.

    Args:
        employer_id (int): ID работодателя.
        per_page (int): Количество вакансий на странице (максимум 100).

    Returns:
        List[Dict]: Список вакансий.
    """
    url = "https://api.hh.ru/vacancies"
    vacancies = []
    page = 0

    while True:
        params = {
            "employer_id": employer_id,
            "per_page": per_page,
            "page": page
        }
        try:
            response = requests.get(url, params=params, timeout=10)
            response.raise_for_status()
            data = response.json()
            vacancies.extend(data.get("items", []))

            # Проверяем, есть ли ещё страницы
            pages = data.get("pages", 1)
            if page >= pages - 1:
                break
            page += 1
            time.sleep(0.1)
        except requests.exceptions.RequestException as e:
            print(f"Ошибка при запросе вакансий работодателя {employer_id}: {e}")
            break

    return vacancies