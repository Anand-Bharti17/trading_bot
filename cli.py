import argparse
import sys
from bot.validators import validate_symbol, validate_side, validate_order_type, validate_quantity, validate_price
from bot.orders import place_order

def main():
    parser = argparse.ArgumentParser(description="Binance Futures Testnet Trading Bot")
    parser.add_argument("--symbol", required=True, help="Trading pair symbol (e.g., BTCUSDT)")
    parser.add_argument("--side", required=True, help="BUY or SELL")
    parser.add_argument("--type", required=True, help="MARKET or LIMIT")
    parser.add_argument("--qty", required=True, type=float, help="Order quantity")
    parser.add_argument("--price", type=float, help="Order price (Required for LIMIT orders)")
    
    args = parser.parse_args()
    
    try:
        # 1. Validate Inputs
        symbol = validate_symbol(args.symbol)
        side = validate_side(args.side)
        order_type = validate_order_type(args.type)
        quantity = validate_quantity(args.qty)
        price = validate_price(order_type, args.price)
        
        # 2. Print Request Summary
        print("\n=== Order Request Summary ===")
        print(f"Symbol:   {symbol}")
        print(f"Side:     {side}")
        print(f"Type:     {order_type}")
        print(f"Quantity: {quantity}")
        if order_type == "LIMIT":
            print(f"Price:    {price}")
        print("=============================\n")
        
        # 3. Execute Order
        response = place_order(symbol, side, order_type, quantity, price)
        
        # 4. Print Response Details
        print("\n✅ SUCCESS: Order placed successfully!")
        print(f"Order ID:    {response.get('orderId')}")
        print(f"Status:      {response.get('status')}")
        print(f"ExecutedQty: {response.get('executedQty')}")
        print(f"AvgPrice:    {response.get('avgPrice', 'N/A')}")
        
    except ValueError as e:
        print(f"\n❌ VALIDATION ERROR: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ FAILED: Order could not be placed. Check trading_bot.log for details.")
        sys.exit(1)

if __name__ == "__main__":
    main()