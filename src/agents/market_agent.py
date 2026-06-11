import json
import ollama

from indicators import *
from trend_analysis import *
from market_data import *

def analyze_stock_tool (symbol: str):
    df = get_market_data ([symbol])[symbol]

    return {
        "price": latest_price(df),
        "ma50": latest_ma(df, window=50),
        "ma200": latest_ma(df, window=200),
        "rsi": latest_rsi(df),
        "trend": market_trend(df),
        "trend_score": trend_score(df)
    }


def run_agent(query):
    import re
    tickers = extract_tickers(query)
    print(f"Extracted potential stock symbols: {tickers}")

    if "summary" in query.lower() or "overview" in query.lower():
        data = market_summary_tool()
    elif not tickers:
        return "Could not find a stock ticker symbol in your query. Please specify a valid stock symbol (e.g., AAPL, GOOGL)."
    # Step 1: ask model what stock it needs
    elif len(tickers) == 1:
        symbol = tickers[0]
        data = analyze_stock_tool(symbol)

    elif len(tickers) == 2:
        symbol1, symbol2 = tickers[0], tickers[1]
    
        data = compare_stocks_tool(symbol1, symbol2)
    elif len(tickers) > 2:
        data = rank_stocks_tool(tickers)


    else:
        return "Please specify one or two stock symbols for analysis (e.g., AAPL or AAPL and GOOGL)."

    print(json.dumps(data, indent=2))
    final_prompt = f"""
    You are a professional market analysis agent.

    Market Data:
    {json.dumps(data, indent=2)}

    Rules:
    - Use ONLY the provided data.
    - Do not invent numbers or assumptions.
    - Do not use absolute stock price as a reason to recommend a stock.
    - If data is inconclusive, say so.

    For a single stock:
    - Explain the trend.
    - Explain the relationship between price, MA50, and MA200.
    - Explain RSI.
    - Provide a short outlook.

    For two stocks:
    - Compare trend scores.
    - Compare price vs moving averages.
    - Compare RSI values.
    - Explain which stock currently appears stronger based ONLY on the provided metrics.

    For multiple stocks:
    - Rank them by trend_score.
    - Explain the ranking.

    For a market summary:
    - Summarize the overall sentiment.
    - Identify strongest and weakest stocks.
    - Highlight any unusual RSI or trend values.
    """
    final_response = ollama.chat(model="llama3.2", messages=[{"role": "user", "content": final_prompt}])


    return final_response ["message"] ["content"]

def compare_stocks_tool(symbol1, symbol2):
    data1 = analyze_stock_tool(symbol1)
    data2 = analyze_stock_tool(symbol2)

    return {
        symbol1: data1,
        symbol2: data2
    }

def extract_tickers(query):
    import re

    stop_words = set(["COMPARE", "ANALYZE", "STOCK", "AND", "WITH", "TO", "THE", "OF", "IN", "ON"])
    matches = re.findall(r'\b[A-Z]{1,5}\b', query.upper())
    return [match for match in matches if match not in stop_words]

def market_summary_tool():
    symbols = ["AAPL", "GOOGL", "AMZN", "MSFT", "TSLA"]
    summary = {}
    for symbol in symbols:
        summary[symbol] = analyze_stock_tool(symbol)
    return summary

def rank_stocks_tool(symbols):
    ranked_stocks = []
    for symbol in symbols:
        data = analyze_stock_tool(symbol)
        score = data["trend_score"]
        ranked_stocks.append((symbol, score))
    
    ranked_stocks.sort(key=lambda x: x[1], reverse=True)
    return ranked_stocks