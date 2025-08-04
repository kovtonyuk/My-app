import yfinance as yf

def get_industry_yfinance(ticker):
    try:
        company = yf.Ticker(ticker)
        info = company.info
        industry = info.get("industry", "Unknown")
        print(f"Ticker: {ticker}, Industry: {industry}")
        return industry 
    except Exception as e:
        print(f"Error getting industry for {ticker}: {e}")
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

