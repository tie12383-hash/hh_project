from typing import Dict
from .models import Employer, Vacancy


def parse_employer_data(data: Dict) -> Employer:
    """
    Преобразует сырые данные API в объект Employer.

    Args:
        data (Dict): Данные от API HH.

    Returns:
        Employer: Объект работодателя.
    """
    return Employer(
        employer_id=data.get("id"),
        name=data.get("name"),
        alternate_url=data.get("alternate_url"),
        logo_url=data.get("logo_urls", {}).get("original") if data.get("logo_urls") else None,
        description=data.get("description")
    )


def parse_vacancy_data(data: Dict) -> Vacancy:
    """
    Преобразует сырые данные API в объект Vacancy.

    Args:
        data (Dict): Данные вакансии от API HH.

    Returns:
        Vacancy: Объект вакансии.
    """
    salary = data.get("salary")
    return Vacancy(
        vacancy_id=data.get("id"),
        employer_id=data.get("employer", {}).get("id"),
        title=data.get("name"),
        salary_from=salary.get("from") if salary else None,
        salary_to=salary.get("to") if salary else None,
        currency=salary.get("currency") if salary else None,
        gross=salary.get("gross") if salary else None,
        alternate_url=data.get("alternate_url"),
        published_at=data.get("published_at"),
        requirement=data.get("snippet", {}).get("requirement"),
        responsibility=data.get("snippet", {}).get("responsibility")
    )