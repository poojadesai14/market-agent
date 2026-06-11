from indicators import latest_price, latest_ma, latest_rsi
from trend_analysis import market_trend, trend_score


def analyze_stock(symbol,df):
    """
    Analyze a stock's market data and generate a report.

    Args:
        symbol (str): The stock ticker symbol.
        df (pandas.DataFrame): A DataFrame containing historical market data with a 'Close' column.
    Returns:
        str: A formatted string report summarizing the stock's market trend and indicators.
    """
    return {
        "symbol": symbol,
        "latest_price": latest_price(df),
        "ma50": latest_ma(df, window=50),
        "ma200": latest_ma(df, window=200),
        "rsi": latest_rsi(df),
        "trend": market_trend(df),
        "trend_score": trend_score(df)
    }


def market_summary(results):
    """
    Generate a summary report for multiple stocks.

    Args:
        results (list): A list of dictionaries containing analysis results for each stock.
    Returns:
        str: A formatted string report summarizing the market trends and indicators for all stocks.
    """
    bullish = 0
    bearish = 0
    neutral = 0

    total_rsi = 0

    for stock in results:
        
        total_rsi +=stock['rsi']

        if "Bullish" in stock['trend']:
            bullish += 1
        elif "Bearish" in stock['trend']:
            bearish += 1
        else:
            neutral += 1
        
        avg_rsi = total_rsi / len(results)
        return {
            "bullish": bullish,
            "bearish": bearish,
            "neutral": neutral,
            "average_rsi": round(avg_rsi, 2)
        }
    

def market_commentary(summary):
    """
    Generate a market commentary based on the summary report.

    Args:
        summary (dict): A dictionary containing the market summary with counts of bullish, bearish, and neutral stocks.
    Returns:
        str: A formatted string providing a commentary on the overall market sentiment.
    """
    bullish = summary['bullish']
    bearish = summary['bearish']
    neutral = summary['neutral']
    average_rsi = summary['average_rsi']

    #Determine overall market sentiment
    if bullish > bearish and bullish > neutral:
        sentiment = "Bullish"
    elif bearish > bullish and bearish > neutral:
        sentiment = "Bearish"
    else:
        sentiment = "Neutral"

    # Build commentary text 
    return f"""
    =============================================
    Market Summary:
    ==============================================
    Overall Market Sentiment: {sentiment}
    Number of Bullish Stocks: {bullish}
    Number of Bearish Stocks: {bearish}
    Number of Neutral Stocks: {neutral}
    Average RSI: {average_rsi}

    Interpretation:
    - Market bias is {sentiment.lower()}
    - RSI near 50 indicates mixed momentum across stocks
    """