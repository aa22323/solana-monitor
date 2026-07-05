from dotenv import load_dotenv
import os

load_dotenv()


class Config:

    RPC_URL = os.getenv(
        "RPC_URL",
        "https://api.mainnet-beta.solana.com"
    )

    WS_URL = os.getenv(
        "WS_URL",
        "wss://api.mainnet-beta.solana.com"
    )

    LOG_LEVEL = os.getenv(
        "LOG_LEVEL",
        "INFO"
    )

    TELEGRAM_TOKEN = os.getenv(
        "TELEGRAM_TOKEN",
        ""
    )

    TELEGRAM_CHAT_ID = os.getenv(
        "TELEGRAM_CHAT_ID",
        ""
    )