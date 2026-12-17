import requests
import json

class Server():
    def __init__(self, config_store):
        self.config_store = config_store

    def get_info(self, server_id : str) -> json:
        """
        Takes string parameter of server_id and uses it to return json data of stats

        See https://docs.craftycontrol.com/pages/developer-guide/api-reference/v2/ for more info.
        """
        print (f"Getting server info of {server_id}")

        url = f"{self.config_store.base_url}servers/{server_id}"

        response = requests.get(url, headers=self.config_store.headers, verify=False)

        return response.json()

    def start_server(self, server_id : str):
        """
        Takes a server ID and uses a post request for /api/v2/{serverID}/action/start_server to start the server

        See https://docs.craftycontrol.com/pages/developer-guide/api-reference/v2/ for more info.
        """

        print(f"Starting server with ID of {server_id}")

        url = f"{self.config_store.base_url}servers/{server_id}/action/start_server"

        response = requests.post(url, headers=self.config_store.headers, verify=False)

    def stop_server(self, server_id : str):
        """
        Takes a server ID and uses a post request for /api/v2/{serverID}/action/stop_server to stop the server

        See https://docs.craftycontrol.com/pages/developer-guide/api-reference/v2/ for more info.
        """
        
        print(f"Stopping server with ID of {server_id}")

        url = f"{self.config_store.base_url}servers/{server_id}/action/stop_server"

        response = requests.post(url, headers=self.config_store.headers, verify=False)