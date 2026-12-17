import json
from pathlib import Path
from typing import Any


CONFIG_PATH = Path("data/config.json")

DEFAULT_CONFIG = {
    "base_url": "",
    "api_key": "",
    "server_ids": [],
}

class ConfigStore:
    def __init__(self, path: Path = CONFIG_PATH):
        self.path = path
        self.path.parent.mkdir(parents=True, exist_ok=True)

        if not self.path.exists():
            self.path.write_text(
                json.dumps(DEFAULT_CONFIG, indent=4),
                encoding="utf-8",
            )

        self.base_url = ""
        self.api_key = ""
        self.headers = {}
        self.server_ids: list[dict[str, str]] = []
    
    def load_config(self):


        if not self.path.exists():
            raise FileNotFoundError(f"Config file not found at {self.path}")

        with open(self.path, "r") as f:
            data = json.load(f)

        self.base_url = data.get("crafty_base_url")
        self.api_key = data.get("crafty_api_key")
        self.headers = {"Authorization": f"Bearer {self.api_key}"}

        raw_ids = data.get("server_ids", [])
        self.server_ids = [
            {"id": item, "name": item} if isinstance(item, str) else item
            for item in raw_ids
        ]


    def save_config(self):
        data = {
            "crafty_base_url": self.base_url,
            "crafty_api_key": self.api_key,
            "server_ids": self.server_ids
        }

        with open(self.path, "w") as f:
            json.dump(data, f, indent=4)