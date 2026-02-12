import requests

from src.config import HEADERS_VAC, PARAMS_VAC, URL_VAC


class HeadHunterAPI:
    """
    Класс для работы с API HeadHunter
    Класс Parser является родительским классом, который вам необходимо реализовать
    """

    def __init__(self):
        self._url = URL_VAC
        self._headers = HEADERS_VAC
        self._params = PARAMS_VAC
        self._vacancies = []

    def load_vacancies(self, keyword):
        self._params["text"] = keyword
        while self._params.get("page") != 20:
            response = self.get_request()
            if not response:
                return []
            vacancies = response.json()["items"]
            self._vacancies.extend(vacancies)
            self._params["page"] += 1
        self._params["page"] = 0
        return self._vacancies

    def get_request(self):
        try:
            response = requests.get(self._url, headers=self._headers, params=self._params)
        except requests.exceptions.RequestException:
            return None
        else:
            if response.status_code != 200:
                return None
            return response
