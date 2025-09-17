import requests
import json
from config import PRIMEBOX_URL, HEADERS

class PrimeboxFetcher:
    def __init__(self, params: dict, referer: str):
        self.params = params
        self.headers = dict(HEADERS)
        self.headers["Referer"] = referer

    def fetch(self, output_path="data/primebox_response.json") -> str:
        response = requests.get(PRIMEBOX_URL, params=self.params, headers=self.headers)
        response.raise_for_status()
        data = response.json()
        with open(output_path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=4)
        return output_path
