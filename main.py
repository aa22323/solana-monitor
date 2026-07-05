import time

from config import Config
from core.logger import success
from core.websocket_client import SolanaWebSocket
from core.rpc import SolanaRPC
from database.sqlite_db import Database


def main():

    success("Solana Smart Monitor")

    db = Database()

    rpc = SolanaRPC(Config.RPC_URL)

    slot = rpc.get_slot()

    db.insert_slot(slot)

    success(f"Slot {slot} saved to database")

    ws = SolanaWebSocket(Config.WS_URL)

    ws.start()

    while True:
        time.sleep(1)


if __name__ == "__main__":
    main()