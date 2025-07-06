# HeadHunter Vacancies Analysis Project
## Описание проекта
Этот проект предназначен для сбора и анализа данных о вакансиях с платформы HeadHunter (hh.ru). Он позволяет:

Получать информацию о компаниях-работодателях

Собирать данные о вакансиях этих компаний

Сохранять данные в PostgreSQL базу данных

Анализировать вакансии по различным критериям

Установка и настройка
Убедитесь, что у вас установлен Python 3.8 или выше

Установите необходимые зависимости:

text
pip install -r requirements.txt
Создайте файл .env в корне проекта и добавьте в него пароль от PostgreSQL:

text
PASWORD=ваш_пароль
Убедитесь, что у вас установлен и запущен PostgreSQL сервер

Структура проекта
config.py - содержит конфигурационные параметры (URL API, заголовки, список работодателей)

create_database.py - создает базу данных и таблицы, заполняет их данными

dbmanager.py - предоставляет методы для работы с базой данных

head_hunter_api.py - базовый класс для работы с API HeadHunter

hh_api_employer.py - класс для получения данных о работодателях

hh_api_vacancy.py - класс для получения данных о вакансиях

Использование
Сначала создайте и заполните базу данных:

python
from create_database import CreateDatabase
from config import DATA_BASE

creator = CreateDatabase(DATA_BASE)
creator.create_database()
creator.create_datatable()
## Заполнение данными происходит автоматически при создании
Для работы с данными используйте класс DBManager:

python
from dbmanager import DBManager

db = DBManager("hh_vacancies")

## Получить список компаний и количество вакансий
companies = db.get_companies_and_vacancies_count()

## Получить все вакансии
vacancies = db.get_all_vacancies()

## Получить среднюю зарплату
avg_salary = db.get_avg_salary()

## Получить вакансии с зарплатой выше средней
high_salary_vacancies = db.get_vacancies_with_higher_salary()

## Поиск вакансий по ключевому слову
keyword_vacancies = db.get_vacancies_with_keyword("python")
Примеры запросов
Получение списка компаний с количеством вакансий:

python
companies = db.get_companies_and_vacancies_count()
for company in companies:
    print(f"{company['name']}: {company['count']} вакансий")
Поиск вакансий по ключевому слову:

python
vacancies = db.get_vacancies_with_keyword("аналитик")
for vacancy in vacancies:
    print(f"{vacancy['name_vacancy']} в {vacancy['name']} - {vacancy['salary']} руб.")
Требования
Python 3.8+

Библиотеки: psycopg2, python-dotenv, requests

PostgreSQL сервер

Лицензия
Этот проект распространяется под лицензией MIT.