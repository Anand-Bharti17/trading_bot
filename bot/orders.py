from binance.exceptions import BinanceAPIException
from bot.logging_config import logger
from bot.client import get_binance_client

def place_order(symbol: str, side: str, order_type: str, quantity: float, price: float = None):
    client = get_binance_client()
    
    logger.info(f"Preparing {order_type} {side} order for {quantity} {symbol} at price {price}")
    
    try:
        if order_type == "MARKET":
            response = client.futures_create_order(
                symbol=symbol,
                side=side,
                type=order_type,
                quantity=quantity
            )
        elif order_type == "LIMIT":
            response = client.futures_create_order(
                symbol=symbol,
                side=side,
                type=order_type,
                timeInForce="GTC", # Good Till Cancelled
                quantity=quantity,
                price=price
            )
        else:
            raise ValueError("Unsupported order type.")
            
        logger.info(f"Order Successful: {response}")
        return response

    except BinanceAPIException as e:
        logger.error(f"Binance API Error: {e.status_code} - {e.message}")
        raise
    except Exception as e:
        logger.error(f"Network/Unknown Error: {str(e)}")
        raise