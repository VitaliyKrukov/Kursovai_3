import os
from typing import Optional

import psycopg2
from dotenv import load_dotenv


class DBManager:

    def __init__(self, database_name: str) -> None:
        self.database_name = database_name

    def get_companies_and_vacancies_count(self) -> list:
        query_text = """SELECT employers.name, COUNT(vacancies.name) 
FROM employers INNER JOIN vacancies
ON employers.id = vacancies.employer_id
GROUP BY employers.name"""
        result = []
        rows = self.__get_query(query_text)
        for row in rows:
            result.append({"name": row[0], "count": row[1]})
        return result

    def get_all_vacancies(self) -> list:
        query_text = """SELECT employers.name, vacancies.name, 
COALESCE(CASE WHEN salary_from = 0 THEN salary_to ELSE salary_from END,0),
vacancies.url
FROM employers INNER JOIN vacancies
ON employers.id = vacancies.employer_id"""
        result = []
        rows = self.__get_query(query_text)
        for row in rows:
            result.append({"name": row[0], "name_vacancy": row[1], "salary": row[2], "url": row[3]})
        return result

    def get_avg_salary(self) -> float:
        query_text = """SELECT AVG( 
COALESCE(CASE WHEN salary_from = 0 THEN salary_to ELSE salary_from END,0))
FROM vacancies"""
        rows = self.__get_query(query_text)
        return rows[0][0]

    def get_vacancies_with_higher_salary(self) -> list:
        query_text = """SELECT employers.name, vacancies.name, 
COALESCE(CASE WHEN salary_from = 0 THEN salary_to ELSE salary_from END,0),
vacancies.url
FROM employers INNER JOIN vacancies
ON employers.id = vacancies.employer_id
WHERE
COALESCE(CASE WHEN salary_from = 0 THEN salary_to ELSE salary_from END,0) >
(SELECT AVG( 
COALESCE(CASE WHEN salary_from = 0 THEN salary_to ELSE salary_from END,0))
FROM vacancies)"""
        result = []
        rows = self.__get_query(query_text)
        for row in rows:
            result.append({"name": row[0], "name_vacancy": row[1], "salary": row[2], "url": row[3]})
        return result


    def get_vacancies_with_keyword(self, keyword: str) -> list:
        query_text = """SELECT employers.name, vacancies.name, 
COALESCE(CASE WHEN salary_from = 0 THEN salary_to ELSE salary_from END,0),
vacancies.url
FROM employers INNER JOIN vacancies
ON employers.id = vacancies.employer_id
WHERE vacancies.name ILIKE %s """
        vars = (f"%{keyword}%",)
        result = []
        rows = self.__get_query(query_text, vars)
        for row in rows:
            result.append({"name": row[0], "name_vacancy": row[1], "salary": row[2], "url": row[3]})
        return result


    def __get_query(self, query_text: str, vars: Optional[tuple] = None) -> list:
        load_dotenv()
        pasword = os.getenv("PASWORD")
        conn = psycopg2.connect(dbname=self.database_name, user="postgres", password=pasword, host="localhost")
        cur = conn.cursor()
        cur.execute(query_text, vars)
        rows = cur.fetchall()
        cur.close()
        conn.close()
        return rows
