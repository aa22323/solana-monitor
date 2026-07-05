import json
import threading
import websocket

from core.logger import info, success, error


class SolanaWebSocket:

    def __init__(self, url):

        self.url = url

        self.ws = None

    def on_open(self, ws):

        success("WebSocket Connected")

        subscribe = {
            "jsonrpc": "2.0",
            "id": 1,
            "method": "slotSubscribe"
        }

        ws.send(json.dumps(subscribe))

    def on_message(self, ws, message):

        data = json.loads(message)

        info(data)

    def on_error(self, ws, err):

        error(err)

    def on_close(self, ws, close_status_code, close_msg):

        error("WebSocket Closed")

    def start(self):

        self.ws = websocket.WebSocketApp(
            self.url,
            on_open=self.on_open,
            on_message=self.on_message,
            on_error=self.on_error,
            on_close=self.on_close
        )

        thread = threading.Thread(
            target=self.ws.run_forever,
            daemon=True
        )

        thread.start()