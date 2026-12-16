import requests

class Server():
    def __init__(self, settings):
        self.config_store = settings.config_store
        self.headers = {"Authorization": f"Bearer {self.api_key}"}

    def start_server(self):
        print(f"Starting server with ID of {self.server_id}")

        url = f"{self.config_store.base_url}servers/{self.server_id}/action/start_server"

        response = requests.post(url, headers=self.config_store.headers, verify=False)

    def stop_server(self):
        print(f"Stopping server with ID of {self.server_id}")

        url = f"{self.base_url}servers/{self.server_id}/action/stop_server"

        response = requests.post(url, headers=self.config_store.headers, verify=False)