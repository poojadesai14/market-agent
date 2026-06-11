# Market Agent

An AI-powered stock market analysis agent built with Python, Ollama, and Llama 3.2.

## Overview

Market Agent combines technical analysis indicators with a local large language model (LLM) to generate natural-language market commentary.

The application retrieves market data using Yahoo Finance, calculates key indicators such as moving averages and RSI, evaluates trend strength, and uses an AI model to explain the results in plain English.

## Features

* Single stock analysis
* Multi-stock comparison
* Market summary generation
* Stock ranking based on trend score
* Moving Average (50-day and 200-day)
* RSI (Relative Strength Index)
* Trend scoring and classification
* AI-generated market commentary using Ollama + Llama 3.2

## Architecture

```text
                User Query
                     │
                     ▼
              Market Agent
                     │
                     ▼
                  Router
                     │
      ┌──────────────┼──────────────┐
      ▼              ▼              ▼
   Analyze        Compare       Summary
      │              │              │
      └──────────────┼──────────────┘
                     ▼
      Market Data + Indicators
                     │
                     ▼
                  Ollama
                     │
                     ▼
             AI Commentary
```

## Example Queries

Analyze AAPL

Compare AAPL and MSFT

Compare AAPL MSFT GOOGL TSLA

Give me a market summary

## Sample Output

AAPL is currently in a bullish trend with price trading above its 50-day moving average. RSI remains neutral, suggesting momentum is positive but not yet overbought. Overall outlook remains constructive as long as price stays above key moving averages.

## Tech Stack

* Python
* Pandas
* yfinance
* Ollama
* Llama 3.2
* Git

## Installation

Clone the repository:

git clone https://github.com/poojadesai14/market-agent.git

cd market-agent

Create a virtual environment:

python -m venv .venv

Activate it:

source .venv/bin/activate

Install dependencies:

pip install -r requirements.txt

## Run

From the project root:

python src/main.py

## Future Improvements

* News sentiment analysis
* Portfolio analysis
* Streamlit dashboard
* Function calling agents
* Multi-agent workflows
* Historical backtesting
* Alert generation

## Learning Outcomes

This project was built to learn:

* Python development
* Financial data analysis
* Technical indicators
* Prompt engineering
* LLM integration
* Agentic AI concepts
* Tool-based AI workflows

## Disclaimer

This project is intended for educational purposes only and does not constitute financial advice.


## Project Structure

```text
market-agent/
├── src/
│   ├── main.py
│   ├── market_data.py
│   ├── indicators.py
│   ├── trend_analysis.py
│   └── agents/
│       └── market_agent.py
├── requirements.txt
├── README.md
└── .gitignore
```