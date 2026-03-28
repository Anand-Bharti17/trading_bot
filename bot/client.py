import os
from binance.client import Client
from dotenv import load_dotenv
from bot.logging_config import logger

load_dotenv()

def get_binance_client():
    api_key = os.getenv("BINANCE_API_KEY")
    api_secret = os.getenv("BINANCE_API_SECRET")
    
    if not api_key or not api_secret:
        logger.error("API credentials missing in .env file.")
        raise ValueError("BINANCE_API_KEY and BINANCE_API_SECRET must be set in .env")
    
    logger.info("Initializing Binance Client for Testnet.")
    # testnet=True routes the client to https://testnet.binancefuture.com
    client = Client(api_key, api_secret, testnet=True)
    return client