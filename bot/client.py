import os
import logging
from binance.client import Client
from dotenv import load_dotenv

load_dotenv()

def get_client():
    try:
        api_key = os.getenv("BINANCE_API_KEY")
        api_secret = os.getenv("BINANCE_API_SECRET")

        client = Client(api_key, api_secret)
        client.FUTURES_URL = "https://testnet.binancefuture.com/fapi"

        logging.info("Binance client connected to testnet")
        return client

    except Exception as e:
        logging.error(f"Client error: {e}")
        raise
