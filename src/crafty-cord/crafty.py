import requests

class Server():
    def __init__(self, settings):
        self.base_url = settings.crafty_base_url
        self.api_key = settings.crafty_api_key
        self.server_id = settings.server_id
        self.headers = {"Authorization": f"Bearer {self.api_key}"}

    def start_server(self):
        print(f"Starting server with ID of {self.server_id}")

        url = f"{self.base_url}servers/{self.server_id}/action/start_server"

        response = requests.post(url, headers=self.headers, verify=False)

    def stop_server(self):
        print(f"Stopping server with ID of {self.server_id}")

        url = f"{self.base_url}servers/{self.server_id}/action/stop_server"

        response = requests.post(url, headers=self.headers, verify=False)