from indicators import latest_price, latest_rsi
from indicators import latest_ma

def market_trend(df):
    """
    Analyze the market trend based on historical data.

    Args:
        df (pandas.DataFrame): A DataFrame containing historical market data with a 'Close' column.

    Returns:
        str: A string indicating the market trend ('Bullish', 'Bearish', or 'Neutral').
    """
    price = latest_price(df)
    ma50 = latest_ma(df,50)
    ma200 = latest_ma(df,200)

    if price > ma50 and price > ma200:
        return 'Strong Bullish'
    elif price < ma50 and price < ma200:
        return 'Strong Bearish'
    else:
        return 'Neutral'
    

def trend_score(df):
    """
    Calculate a trend score based on the relationship between price and moving averages.

    Args:
        df (pandas.DataFrame): A DataFrame containing historical market data with a 'Close' column.
    Returns:
        int: A score indicating the strength of the trend (positive for bullish, negative for bearish
                and zero for neutral).
    """
    price = latest_price(df)
    ma50 = latest_ma(df,50)
    ma200 = latest_ma(df,200)
    rsi = latest_rsi(df)

    score = 0

    if price > ma50:
        score += 1
    elif price < ma50:
        score -= 1

    if price > ma200:
        score += 1
    elif price < ma200:
        score -= 1

    if rsi > 50:
        score += 1
    elif rsi < 50:
        score -= 1

    return score


def market_trend_score(df):
    """
    Analyze the market trend and return a score.

    Args:
        df (pandas.DataFrame): A DataFrame containing historical market data with a 'Close' column.
    Returns:
        str: A string indicating the market trend based on the score ('Strong Bullish', 'Bullish', 'Neutral', 'Bearish', 'Strong Bearish').
    """
    score = trend_score(df)

    if score >=3:
        return 'Strong Bullish'
    elif score >= 1:
        return 'Bullish'
    elif score <= -3:
        return 'Strong Bearish'
    elif score == -1:
        return 'Bearish'
    else:
        return 'Neutral'