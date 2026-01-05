from dataclasses import dataclass
from typing import Optional

@dataclass
class Employer:
    """Класс, представляющий работодателя."""
    employer_id: int
    name: str
    alternate_url: Optional[str] = None
    logo_url: Optional[str] = None
    description: Optional[str] = None

@dataclass
class Vacancy:
    """Класс, представляющий вакансию."""
    vacancy_id: int
    employer_id: int
    title: str
    salary_from: Optional[int] = None
    salary_to: Optional[int] = None
    currency: Optional[str] = None
    gross: Optional[bool] = None
    alternate_url: Optional[str] = None
    published_at: Optional[str] = None
    requirement: Optional[str] = None
    responsibility: Optional[str] = None