def latest_price(df):
    """
    Get the latest closing price from the DataFrame.

    Args:
        df (pandas.DataFrame): A DataFrame containing historical market data with a 'Close' column.
    Returns:
        float: The latest closing price.
    """
    close_series = df['Close'].squeeze()  # Ensure it's a Series
    return float(close_series.iloc[-1])

def moving_average(df, window=20):
    """
    Calculate the moving average of the closing prices.

    Args:
        df (pandas.DataFrame): A DataFrame containing historical market data with a 'Close' column.
        window (int): The number of periods to calculate the moving average over.

    Returns:
        pandas.Series: A Series containing the moving average values.
    """
    close_series = df['Close'].squeeze()  # Ensure it's a Series
    return close_series.rolling(window=window).mean()


def latest_ma(df, window=50):
    """
    Get the latest moving average value.

    Args:
        df (pandas.DataFrame): A DataFrame containing historical market data with a 'Close' column.
        window (int): The number of periods to calculate the moving average over.

    Returns:
        float: The latest moving average value.
    """
    ma_series = moving_average(df, window)
    return float(ma_series.iloc[-1])


def calculate_rsi(df, window=14):
    close = df['Close'].squeeze()  

    delta = close.diff()

    gain = delta.where(delta > 0, 0)
    loss = -delta.where(delta < 0, 0)

    avg_gain = gain.rolling(window=window).mean()
    avg_loss = loss.rolling(window=window).mean()

    rs = avg_gain / avg_loss
    rsi = 100 - (100 / (1 + rs))

    return rsi

def latest_rsi(df, window=14):
    rsi_series = calculate_rsi(df, window)
    return float(rsi_series.iloc[-1])

def rsi_signal(rsi, oversold_threshold=30, overbought_threshold=70):
    if rsi < oversold_threshold:
        return 'Oversold'
    elif rsi > overbought_threshold:
        return 'Overbought'
    else:
        return 'Neutral'    