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
        print (f"Getting server {server_id}")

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
        
        print(f"Stopping server {server_id}")

        url = f"{self.config_store.base_url}servers/{server_id}/action/stop_server"

        response = requests.post(url, headers=self.config_store.headers, verify=False)

    def restart_server(self, server_id : str):
        """
        Takes a server ID and uses a post request for /api/v2/{serverID}/action/restart_server to restart the server
        
        See https://docs.craftycontrol.com/pages/developer-guide/api-reference/v2/ for more info.
        """

        print(f"Restarting server f{"server_id"}")

        url = f"{self.config_store.base_url}servers/{server_id}/action/restart_server"

        response = requests.post(url, headers=self.config_store.headers, verify=False)
    
    def kill_server(self, server_id : str):
        """
        Takes a server ID and uses a post request for /api/v2/{serverID}/action/kill_server to kill the server process

        See https://docs.craftycontrol.com/pages/developer-guide/api-reference/v2/ for more info.
        """

        print (f"Killing server f{server_id}")

        url = f"{self.config_store.base_url}servers/{server_id}/action/restart_server"

        response = requests.post(url, headers=self.config_store.headers, verify=False)

    def backup_server(self, server_id : str):
        """
        Takes a server ID and uses a post request for /api/v2/{serverID}/action/backup_server to backup the server

        See https://docs.craftycontrol.com/pages/developer-guide/api-reference/v2/ for more info.
        """

        print (f"Backing up {server_id}")

        url = f"{self.config_store.base_url}servers/{server_id}/action/restart_server"

        response = requests.post(url, headers=self.config_store.headers, verify=False)

    def update_executable(self, server_id : str):
        """
        Takes a server ID and uses a post request for /api/v2/{serverID}/action/update_executable to update the server's executable
        
        See https://docs.craftycontrol.com/pages/developer-guide/api-reference/v2/ for more info.
        """

        print(f"Updating {server_id}'s executable")

        url = f"{self.config_store.base_url}servers/{server_id}/action/update_executable"

        response = requests.post(url, headers=self.config_store.headers, verify=False)
