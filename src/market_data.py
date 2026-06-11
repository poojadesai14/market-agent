import yfinance as yf
def get_market_data(symbols, period='2y'):
    """
    Fetch historical market data for a given ticker and period.

    Args:
        symbols (list): A list of stock ticker symbols.
        period (str): The period for which to fetch data (e.g., '1d', '5d', '1mo', '3mo', '6mo', '1y', etc.).

    Returns:
        dict: A dictionary containing the historical market data for each ticker.
    """
    
    if isinstance(symbols, str):
        symbols = [symbols]
    results = {}

    for symbol in symbols:
        try:
            df = yf.download(symbol, period=period,auto_adjust=True, progress=False)
            results[symbol] = df
        except Exception as e:
            print(f"Error fetching data for {symbol}: {e}")

    return results

