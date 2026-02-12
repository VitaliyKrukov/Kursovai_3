import time

from src.config import DATA_BASE, EMPLOYERS_LIST
from src.create_database import CreateDatabase
from src.dbmanager import DBManager
from src.hh_api_employer import HHAPIEmployer
from src.hh_api_vacancy import HHAPIVacancy


def display_menu():
    """Отображает главное меню программы"""
    print("\n" + "=" * 50)
    print("МЕНЮ УПРАВЛЕНИЯ БАЗОЙ ДАННЫХ HH VACANCIES".center(50))
    print("=" * 50)
    print("1. Показать компании и количество вакансий")
    print("2. Показать все вакансии")
    print("3. Показать среднюю зарплату по вакансиям")
    print("4. Показать вакансии с зарплатой выше средней")
    print("5. Поиск вакансий по ключевому слову")
    print("6. Выход")
    print("=" * 50)


def main():
    try:
        cr_database = CreateDatabase(DATA_BASE)
        cr_database.create_database()
        cr_database.create_datatable()
        hh_api_emp = HHAPIEmployer()
        hh_api_vac = HHAPIVacancy()
        list_emploer = []
        list_vacancies = []
        for emp in EMPLOYERS_LIST:
            list_emploer.append(hh_api_emp.load_employers(emp))
            list_vacancies.extend(hh_api_vac.load_vacancies(emp))
        cr_database.insert_data(list_vacancies, list_emploer)
        # Инициализация менеджера базы данных
        db = DBManager(database_name=DATA_BASE)

        while True:
            display_menu()
            choice = input("Выберите действие (1-6): ")

            if choice == "1":
                # Получение списка компаний и количества вакансий
                print("\nКомпании и количество вакансий:")
                companies = db.get_companies_and_vacancies_count()
                for idx, company in enumerate(companies, 1):
                    print(f"{idx}. {company['name']}: {company['count']} вакансий")
                input("\nНажмите Enter для продолжения...")

            elif choice == "2":
                # Получение всех вакансий
                print("\nВсе вакансии:")
                vacancies = db.get_all_vacancies()
                for idx, vacancy in enumerate(vacancies, 1):
                    print(f"\n{idx}. {vacancy['name']} - {vacancy['name_vacancy']}")
                    print(f"   Зарплата: {vacancy['salary']}")
                    print(f"   Ссылка: {vacancy['url']}")
                print(f"\nВсего найдено: {len(vacancies)} вакансий")
                input("\nНажмите Enter для продолжения...")

            elif choice == "3":
                # Получение средней зарплаты
                avg_salary = db.get_avg_salary()
                print(f"\nСредняя зарплата по вакансиям: {avg_salary:.2f}")
                input("\nНажмите Enter для продолжения...")

            elif choice == "4":
                # Вакансии с зарплатой выше средней
                print("\nВакансии с зарплатой выше средней:")
                high_salary_vacancies = db.get_vacancies_with_higher_salary()
                for idx, vacancy in enumerate(high_salary_vacancies, 1):
                    print(f"\n{idx}. {vacancy['name']} - {vacancy['name_vacancy']}")
                    print(f"   Зарплата: {vacancy['salary']}")
                    print(f"   Ссылка: {vacancy['url']}")
                print(f"\nВсего найдено: {len(high_salary_vacancies)} вакансий")
                input("\nНажмите Enter для продолжения...")

            elif choice == "5":
                # Поиск по ключевому слову
                keyword = input("\nВведите ключевое слово для поиска: ").strip()
                if not keyword:
                    print("Ошибка: не введено ключевое слово")
                    time.sleep(1)
                    continue

                print(f"\nРезультаты поиска по слову '{keyword}':")
                keyword_vacancies = db.get_vacancies_with_keyword(keyword)
                for idx, vacancy in enumerate(keyword_vacancies, 1):
                    print(f"\n{idx}. {vacancy['name']} - {vacancy['name_vacancy']}")
                    print(f"   Зарплата: {vacancy['salary']}")
                    print(f"   Ссылка: {vacancy['url']}")
                print(f"\nВсего найдено: {len(keyword_vacancies)} вакансий")
                input("\nНажмите Enter для продолжения...")

            elif choice == "6":
                print("\nВыход из программы...")
                break

            else:
                print("Неверный ввод. Пожалуйста, выберите от 1 до 6.")
                time.sleep(1)

    except Exception as e:
        print(f"\nПроизошла ошибка: {e}")
        input("\nНажмите Enter для выхода...")


if __name__ == "__main__":
    main()
