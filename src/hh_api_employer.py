from src.config import URL_EMP, HEADERS_EMP, PARAMS_EMP
from src.head_hunter_api import HeadHunterAPI


class HHAPIEmployer(HeadHunterAPI):

    def __init__(self):
        super().__init__()
        self._url = URL_EMP
        self._headers = HEADERS_EMP
        self._params = PARAMS_EMP
        self._employers = {}

    def load_employers(self, employers_id: str) -> dict:
        self._url = f"{URL_EMP}/{employers_id}"
        response = self.get_request()
        if not response:
            return {}
        employers = response.json()
        self._employers = employers
        return self._employers


if __name__ == "__main__":
    hh_api = HHAPIEmployer()
    employers = hh_api.load_employers("1689259")
    print(employers)
