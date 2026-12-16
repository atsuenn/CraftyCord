import requests

class Server():
    def __init__(self, config_store):
        self.config_store = config_store
        #self.headers = {"Authorization": f"Bearer {self.api_key}"}

    def start_server(self, server_id : str):
        print(f"Starting server with ID of {server_id}")

        url = f"{self.config_store.base_url}servers/{server_id}/action/start_server"

        response = requests.post(url, headers=self.config_store.headers, verify=False)

    def stop_server(self, server_id : str):
        print(f"Stopping server with ID of {server_id}")

        url = f"{self.config_store.base_url}servers/{server_id}/action/stop_server"

        response = requests.post(url, headers=self.config_store.headers, verify=False)