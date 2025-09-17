import json

class PrimeboxParser:
    @staticmethod
    def get_720p_link(json_path: str) -> str | None:
        with open(json_path, "r", encoding="utf-8") as f:
            data = json.load(f)
        return data.get("streams", {}).get("720P")
