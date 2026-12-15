import requests

class Server():
    def __init__(self, settings):
        self.base_url = settings.crafty_base_url
        self.api_key = settings.crafty_api_key
        self.server_id = settings.server_id

    async def start_server(self):
        await print()
        # start server