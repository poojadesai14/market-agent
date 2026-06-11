from market_data import get_market_data
from reporting import analyze_stock, market_commentary, market_summary
from agents.market_agent import run_agent   


SYMBOLS = ['AAPL', 'GOOGL', 'MSFT', 'AMZN', 'TSLA']

def main():
    while True:
        query = input("\n Ask Agent:")
        if query.lower() in ['exit', 'quit']:
            print("Exiting the market analysis agent. Goodbye!")
            break
        print("\n" + run_agent(query))


if __name__ == "__main__":
    main()