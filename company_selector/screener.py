import requests
import pandas as pd
import yfinance as yf
from io import StringIO
import logging

def fetch_sp500_tickers():
    url = "https://datahub.io/core/s-and-p-500-companies/r/constituents.csv"
    response = requests.get(url)
    response.raise_for_status()
    df = pd.read_csv(StringIO(response.text))
    return df['Symbol'].tolist()

def fetch_companies_by_criteria():
    sp500_tickers = fetch_sp500_tickers()
    selected_companies = []

    for ticker in sp500_tickers[:500]:
        try:
            stock = yf.Ticker(ticker)
            info = stock.info

            pe_ratio = info.get('trailingPE') or 0
            pb_ratio = info.get('priceToBook') or 0
            current_ratio = info.get('currentRatio') or 0
            debt_to_equity = info.get('debtToEquity') or 0
            market_cap = info.get('marketCap') or 0

            if (
                pe_ratio and pe_ratio < 25 and
                pb_ratio and pb_ratio < 3.5 and
                current_ratio and current_ratio > 2 and
                market_cap and market_cap > 50_000_000
            ):
                selected_companies.append({
                    'name': info.get('longName') or ticker,
                    'ticker': ticker,
                    'industry': info.get('industry') or 'Unknown',
                    'pe_ratio': pe_ratio,
                    'pb_ratio': pb_ratio,
                    'current_ratio': current_ratio,
                    'debt_to_equity': debt_to_equity,
                    'market_cap': market_cap
                })
        except Exception as e:
            logging.error(f"Error fetching data for {ticker}: {e}")
            continue

    logging.info(f"Обрано компаній: {len(selected_companies)}")
    return selected_companies