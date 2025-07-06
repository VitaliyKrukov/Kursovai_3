from src.config import EMPLOYERS_LIST
from src.head_hunter_api import HeadHunterAPI


class HHAPIVacancy(HeadHunterAPI):
    def __init__(self):
        super().__init__()

    def load_vacancies(self, employers_id: str) -> list:
        self._params["employer_id"] = employers_id
        while self._params.get("page") != 20:
            response = self.get_request()
            if not response:
                return []
            vacancies = response.json()["items"]
            if len(vacancies) == 0:
                break
            self._vacancies.extend(vacancies)
            self._params["page"] += 1
        self._params["page"] = 0
        return self._vacancies


if __name__ == "__main__":
    api = HHAPIVacancy()
    vacancy = api.load_vacancies("121789964")
    print(vacancy)
