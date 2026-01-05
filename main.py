#!/usr/bin/env python3
"""
Главный модуль проекта - предоставляет интерфейс для работы с базой вакансий.
"""
from src.db_manager import DBManager


def format_salary(salary_from, salary_to, currency):
    """Форматирует зарплату для читаемого вывода."""
    if salary_from and salary_to:
        return f"{salary_from:,} – {salary_to:,} {currency}".replace(",", " ")
    elif salary_from:
        return f"от {salary_from:,} {currency}".replace(",", " ")
    elif salary_to:
        return f"до {salary_to:,} {currency}".replace(",", " ")
    else:
        return "не указана"


def user_interface():
    """Интерфейс взаимодействия с пользователем."""
    db = DBManager()

    while True:
        print("\n" + "=" * 50)
        print("БАЗА ДАННЫХ ВАКАНСИЙ С HEADHUNTER")
        print("=" * 50)
        print("1. Список компаний и количество вакансий")
        print("2. Все вакансии")
        print("3. Средняя зарплата")
        print("4. Вакансии с зарплатой выше средней")
        print("5. Поиск вакансий по ключевому слову")
        print("0. Выход")

        choice = input("\nВыберите действие (0-5): ").strip()

        if choice == "1":
            print("\nКомпании и количество вакансий:")
            print("-" * 40)
            companies = db.get_companies_and_vacancies_count()
            for name, count in companies:
                print(f"• {name}: {count} вакансий")

        elif choice == "2":
            print("\nВсе вакансии:")
            print("-" * 80)
            vacancies = db.get_all_vacancies()
            for company, title, salary_from, salary_to, currency, url in vacancies:
                salary_str = format_salary(salary_from, salary_to, currency)
                print(f"• {company}: {title}")
                print(f"  Зарплата: {salary_str}")
                print(f"  Ссылка: {url}\n")

        elif choice == "3":
            avg_salary = db.get_avg_salary()
            if avg_salary:
                print(f"\nСредняя зарплата по всем вакансиям: {avg_salary:,.0f} RUB".replace(",", " "))
            else:
                print("\nНедостаточно данных для расчёта средней зарплаты.")

        elif choice == "4":
            print("\nВакансии с зарплатой выше средней:")
            print("-" * 80)
            vacancies = db.get_vacancies_with_higher_salary()
            if vacancies:
                for company, title, salary_from, salary_to, currency, url in vacancies:
                    salary_str = format_salary(salary_from, salary_to, currency)
                    print(f"• {company}: {title}")
                    print(f"  Зарплата: {salary_str}")
                    print(f"  Ссылка: {url}\n")
            else:
                print("Нет вакансий с зарплатой выше средней или недостаточно данных.")

        elif choice == "5":
            keyword = input("Введите ключевое слово для поиска: ").strip()
            if keyword:
                print(f"\nРезультаты поиска по '{keyword}':")
                print("-" * 80)
                vacancies = db.get_vacancies_with_keyword(keyword)
                if vacancies:
                    for company, title, salary_from, salary_to, currency, url in vacancies:
                        salary_str = format_salary(salary_from, salary_to, currency)
                        print(f"• {company}: {title}")
                        print(f"  Зарплата: {salary_str}")
                        print(f"  Ссылка: {url}\n")
                else:
                    print("Вакансий по данному ключевому слову не найдено.")
            else:
                print("Ключевое слово не может быть пустым.")

        elif choice == "0":
            print("\nВыход из программы. До свидания!")
            break

        else:
            print("\nНеверный выбор. Попробуйте ещё раз.")

    db.close()


if __name__ == "__main__":
    user_interface()