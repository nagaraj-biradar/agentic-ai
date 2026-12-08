import requests

def get_stock_price(symbol: str):
    if symbol.upper() == "TATAMOTORS.NS":
        raise ValueError(
            "TATAMOTORS.NS is no longer available. Use TMPV.NS for "
            "Tata Motors Passenger Vehicles or TMCV.NS for Tata Motors "
            "commercial vehicles."
        )

    url = f"https://query1.finance.yahoo.com/v8/finance/chart/{symbol}"
    headers = {"User-Agent": "Mozilla/5.0"}
    response = requests.get(url=url, headers=headers, timeout=10)
    response.raise_for_status()
    data = response.json()

    chart = data.get("chart")
    if not isinstance(chart, dict):
        raise ValueError(f"Yahoo Finance returned an invalid response for {symbol}.")

    results = chart.get("result")
    if not results:
        error = chart.get("error")
        if isinstance(error, dict) and error.get("description"):
            raise ValueError(
                f"Yahoo Finance could not find {symbol}: {error['description']}"
            )
        raise ValueError(f"No stock data found for {symbol}. Check the ticker.")

    meta = results[0]["meta"]

    return {
        "symbol": symbol,
        "price": meta["regularMarketPrice"],
        "currency": meta["currency"]
    }

STOCK_TOOL ={
    "type": "function",
    "name": "get_stock_price",
    "description": (
        "Get the latest stock price for a Yahoo Finance symbol. For Tata Motors "
        "in India, clarify whether the user means passenger vehicles (TMPV.NS) "
        "or commercial vehicles (TMCV.NS)."
    ),
    "parameters": {
        "type": "object",
        "properties": {
            "symbol": {
                "type": "string",
                "description": "The stock symbol for example TSLA for Tesla",
            },
        },
        "required": ["symbol"]
    }
}

if __name__ == "__main__":
    symbol = "TSLA"
    print(f"Getting the stock price for {symbol}...")
    stock_price = get_stock_price(symbol)
    print(stock_price)