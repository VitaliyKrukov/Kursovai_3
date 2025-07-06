import os

import psycopg2
from dotenv import load_dotenv

from src.config import EMPLOYERS_LIST
from src.hh_api_employer import HHAPIEmployer
from src.hh_api_vacancy import HHAPIVacancy


class CreateDatabase:

    def __init__(
        self,
        database_name,
    ):
        self.database_name = database_name

    def create_database(self):
        load_dotenv()
        pasword = os.getenv("PASWORD")
        conn = psycopg2.connect(dbname="postgres", user="postgres", password=pasword, host="localhost")
        conn.autocommit = True  # CREATE DATABASE нельзя внутри транзакции
        cur = conn.cursor()

        cur.execute("SELECT 1 FROM pg_database WHERE datname = %s", (self.database_name,))
        exists = cur.fetchone()

        if not exists:
            cur.execute(f"CREATE DATABASE {self.database_name}")

        cur.close()
        conn.close()

    def create_datatable(self):
        load_dotenv()
        pasword = os.getenv("PASWORD")
        conn = psycopg2.connect(dbname=self.database_name, user="postgres", password=pasword, host="localhost")
        cur = conn.cursor()

        cur.execute(
            """
CREATE TABLE IF NOT EXISTS employers (
    id VARCHAR(32) PRIMARY KEY,
    name VARCHAR(256) NOT NULL,
    url TEXT,
    description TEXT,
  open_vacancies INT
);

CREATE TABLE IF NOT EXISTS vacancies (
    id  VARCHAR(32) PRIMARY KEY,
    name VARCHAR(256) NOT NULL,
    url TEXT,
    salary_from INTEGER,
    salary_to INTEGER,
    snippet_requirement TEXT,
    snippet_responsibility TEXT,
    employer_id VARCHAR(32) REFERENCES employers(id) ON DELETE CASCADE
);"""
        )
        conn.commit()
        cur.close()
        conn.close()

    def insert_data(self, vacancys, employers):
        load_dotenv()
        pasword = os.getenv("PASWORD")
        conn = psycopg2.connect(dbname=self.database_name, user="postgres", password=pasword, host="localhost")
        cur = conn.cursor()
        for emp in employers:
            id = emp.get("id")
            name = emp.get("name")
            if id and name:
                cur.execute("SELECT 1 FROM employers WHERE id = %s", (id,))
                if cur.fetchone():
                    continue
                cur.execute(
                    "INSERT INTO employers VALUES (%s, %s, %s, %s, %s)",
                    (
                        id,
                        name,
                        emp.get("description", ""),
                        emp.get("alternate_url", ""),
                        emp.get("open_vacancies", 0),
                    ),
                )
        conn.commit()
        for vac in vacancys:
            id = vac.get("id")
            name = vac.get("name")
            url = vac.get("url", "")
            salary_from = (vac_salary if (vac_salary := vac.get("salary")) is not None else {}).get("from", 0)
            salary_to = (vac_salary if (vac_salary := vac.get("salary")) is not None else {}).get("to", 0)
            requirement = (vac_requirement if (vac_requirement := vac.get("snippet")) is not None else {}).get(
                "requirement", ""
            )
            responsibility = (
                vac_responsibility if (vac_responsibility := vac.get("snippet")) is not None else {}
            ).get("responsibility", "")
            employers_id = (vac_emploer if (vac_emploer := vac.get("employer")) is not None else {}).get("id", "")
            if id and name:
                cur.execute("SELECT 1 FROM vacancies WHERE id = %s", (id,))
                if cur.fetchone():
                    continue
                cur.execute("SELECT 1 FROM employers WHERE id = %s", (employers_id,))
                if not cur.fetchone():
                    continue
                cur.execute(
                    "INSERT INTO vacancies VALUES (%s, %s, %s, %s, %s, %s, %s, %s)",
                    (id, name, url, salary_from, salary_to, requirement, responsibility, employers_id),
                )
        conn.commit()
        cur.close()
        conn.close()


if __name__ == "__main__":
    bdname = "test1"
    create = CreateDatabase(bdname)
    create.create_database()
    create.create_datatable()
    hh_api_emp = HHAPIEmployer()
    hh_api_vac = HHAPIVacancy()
    list_emploer = []
    list_vacancies = []
    for emp in EMPLOYERS_LIST:
        list_emploer.append(hh_api_emp.load_employers(emp))
        list_vacancies.extend(hh_api_vac.load_vacancies(emp))
    create.insert_data(list_vacancies, list_emploer)
