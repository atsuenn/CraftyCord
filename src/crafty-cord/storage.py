import json
from pathlib import Path
from typing import Any

CONFIG_PATH = Path("data/config.json")

class ConfigStore:
    def __init__(self, path: Path = CONFIG_PATH):
        self.path = path
        self.base_url: str
        self.api_key: str
        self.headers: str
        self.server_ids: list[str]
    
    def load_config(self):
        if not self.path.exists():
            raise FileNotFoundError(f"Config file not found at {self.path}")

        with open(self.path, "r") as f:
            data = json.load(f)

        self.base_url = data.get("base_url")
        self.api_key = data.get("api_key")
        self.headers = {"Authorization": f"Bearer {self.api_key}"}
        self.server_ids = data.get("server_ids", [])

    def save_config(self):
        data = {
            "base_url": self.base_url,
            "api_key": self.api_key,
            "server_ids": self.server_ids
        }

        with open(self.path, "w") as f:
            json.dump(data, f, indent=4)