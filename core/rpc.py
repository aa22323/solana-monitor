import requests


class SolanaRPC:
    def __init__(self, rpc_url):
        self.rpc_url = rpc_url

    def call(self, method, params=None):
        if params is None:
            params = []

        payload = {
            "jsonrpc": "2.0",
            "id": 1,
            "method": method,
            "params": params
        }

        response = requests.post(
            self.rpc_url,
            json=payload,
            timeout=10
        )

        response.raise_for_status()

        return response.json()

    def get_slot(self):
        result = self.call("getSlot")
        return result["result"]