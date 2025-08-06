import yfinance as yf
import logging
from db.database import get_cached_data, cache_data
from data_fetcher.rating_fetcher import fetch_rating

def get_industry_yfinance(ticker: str) -> str:
    # Спробуй дістати кеш
    cached = get_cached_data(ticker)
    if cached:
        logging.info(f"Cache hit for {ticker}")
        return cached.get("industry", "Unknown")

    logging.info(f"Cache miss for {ticker}, fetching data...")

    # Отримати поточні фінансові дані
    current_data = fetch_rating(ticker)
    if not current_data:
        logging.warning(f"fetch_rating returned None for {ticker}, using empty values.")
        current_data = {}

    try:
        info = yf.Ticker(ticker).info

        industry = info.get("industry", "Unknown")
        summary = info.get("longBusinessSummary", "")

        logging.info(f"Fetched industry from yfinance for {ticker}: {industry}")

        # Кешуємо всі дані
        cache_data(
            ticker,
            current_data.get("pe_ratio"),
            current_data.get("pb_ratio"),
            current_data.get("debt_to_equity"),
            current_data.get("current_ratio"),
            current_data.get("market_cap"),
            current_data.get('esg_score'),
            industry,
            summary
        )

        return industry

    except Exception as e:
        logging.error(f"Error getting industry for {ticker}: {e}")
        return "Unknown"

def normalize_industry_name(industry):
    mapping = {
        "Consumer Electronics": "Information Technology",
        "Software": "Information Technology",
        "Biotechnology": "Health Care",
        "Health Care Equipment": "Health Care",
        # додай інші відповідності за потребою
    }
    return mapping.get(industry, industry)  # якщо немає у мапі — повертаємо як є


def fetch_industry_outlook(industry):
    trends = {
        "Information Technology": {
            "trend": "Growing",
            "factors": ["AI & Machine Learning", "Cloud Computing", "Cybersecurity"]
        },
        "Health Care": {
            "trend": "Growing",
            "factors": ["Aging Population", "Biotech R&D", "Telemedicine"]
        },
        "Financials": {
            "trend": "Stable",
            "factors": ["Interest Rates", "Regulatory Environment", "Digital Banking"]
        },
        "Consumer Discretionary": {
            "trend": "Mixed",
            "factors": ["Consumer Spending", "Inflation", "E-commerce Trends"]
        },
        "Communication Services": {
            "trend": "Growing",
            "factors": ["Streaming Demand", "5G Deployment", "Digital Advertising"]
        },
        "Industrials": {
            "trend": "Stable",
            "factors": ["Supply Chain", "Automation", "Infrastructure Spending"]
        },
        "Consumer Staples": {
            "trend": "Stable",
            "factors": ["Recession Resilience", "Essential Goods Demand"]
        },
        "Utilities": {
            "trend": "Stable",
            "factors": ["Energy Transition", "Regulations", "ESG Pressures"]
        },
        "Real Estate": {
            "trend": "Volatile",
            "factors": ["Interest Rates", "Remote Work", "Commercial Vacancy"]
        },
        "Materials": {
            "trend": "Cyclical",
            "factors": ["Commodity Prices", "Global Demand", "Sustainability"]
        },
        "Energy": {
            "trend": "Volatile",
            "factors": ["Oil Prices", "Clean Energy Transition", "Geopolitics"]
        },
        "Unknown": {
            "trend": "Stable",
            "factors": ["General macroeconomic environment"]
        }
    }
    return trends.get(industry, trends["Unknown"])
    """
    Аналізує індустріальні дані та повертає тренд:
    'growing', 'declining' або 'neutral'.

    :param industry_data: Дані з ключами типу '2022', '2023', '2024'
    :return: Строковий тренд
    """
    years = sorted(industry_data.keys())
    values = [industry_data[year] for year in years]

    if len(values) < 2:
        return "neutral"

    if all(values[i] < values[i+1] for i in range(len(values)-1)):
        return "growing"
    elif all(values[i] > values[i+1] for i in range(len(values)-1)):
        return "declining"
    else:
        return "neutral"
