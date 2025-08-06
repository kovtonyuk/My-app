import requests
from bs4 import BeautifulSoup
import logging
from db.database import get_cached_data, cache_data

    
def determine_industry_risk(industry_outlook):
    # простий приклад: якщо тренд поганий, ризик високий
    if industry_outlook.get("trend") == "negative":
        return "High"
    elif industry_outlook.get("trend") == "neutral":
        return "Medium"
    else:
        return "Low"


# def get_esg_data(ticker: str) -> dict:
#     for fetcher in [fetch_esg_data_yahoo, fetch_esg_data_morningstar, fetch_esg_data_openesg]:
#         data = fetcher(ticker)
#         if data and all(k in data for k in ['esg_score', 'environment_score', 'social_score', 'governance_score']):
#             return data

#     return {
#         "esg_score": 0,
#         "environment_score": 0,
#         "social_score": 0,
#         "governance_score": 0
#     }

# def get_esg_data(ticker: str) -> dict:
#     cache_key = f"esg:{ticker}"
#     cached = get_cached_data(cache_key)
#     if cached:
#         return cached

#     for fetcher in [fetch_esg_data_yahoo, fetch_esg_data_morningstar, fetch_esg_data_openesg]:
#         data = fetcher(ticker)
#         if data and all(k in data for k in ['esg_score', 'environment_score', 'social_score', 'governance_score']):
#             save_company(cache_key, data)
#             return data

#     fallback = {
#         "esg_score": 0,
#         "environment_score": 0,
#         "social_score": 0,
#         "governance_score": 0
#     }
#     save_company(cache_key, fallback)
#     return fallback

def get_esg_data(ticker: str) -> dict:
    cached = get_cached_data(ticker)
    if cached:
        return cached

    for fetcher in [fetch_esg_data_yahoo, fetch_esg_data_morningstar, fetch_esg_data_openesg]:
        data = fetcher(ticker)
        if data and all(k in data for k in ['esg_score', 'environment_score', 'social_score', 'governance_score']):
            cache_data(ticker, data)
            return data

    fallback = {
        "esg_score": 0,
        "environment_score": 0,
        "social_score": 0,
        "governance_score": 0
    }
    cache_data(ticker, fallback)
    return fallback


def fetch_esg_data_yahoo(ticker):
    url = f"https://finance.yahoo.com/quote/{ticker}/sustainability?p={ticker}"
    headers = {
        "User-Agent": "Mozilla/5.0"
    }

    try:
        response = requests.get(url, headers=headers)
        response.raise_for_status()
        soup = BeautifulSoup(response.text, 'html.parser')

        def extract_score(soup, testid):
            section = soup.find("section", {"data-testid": testid})
            if section:
                value_tag = section.select_one("div.content div.scoreRank h4")
                if value_tag:
                    try:
                        return float(value_tag.text.strip())
                    except:
                        return 0.0
            return 0.0

        esg_score = extract_score(soup, "TOTAL_ESG_SCORE")
        environment_score = extract_score(soup, "ENVIRONMENTAL_SCORE")
        social_score = extract_score(soup, "SOCIAL_SCORE")
        governance_score = extract_score(soup, "GOVERNANCE_SCORE")

        return {
            "esg_score": esg_score,
            "environment_score": environment_score,
            "social_score": social_score,
            "governance_score": governance_score
        }

    except Exception as e:
        logging.error(f"Yahoo ESG fetch error for {ticker}: {e}")
        return {
            "esg_score": 0,
            "environment_score": 0,
            "social_score": 0,
            "governance_score": 0
        }
    
def fetch_esg_data_morningstar(ticker: str) -> dict:
    import requests
    from bs4 import BeautifulSoup

    # Morningstar вимагає регіон. Часто NASDAQ = XNAS, NYSE = XNYS. Тут NASDAQ
    url = f"https://www.morningstar.com/stocks/xnas/{ticker.lower()}/sustainability"
    headers = {"User-Agent": "Mozilla/5.0"}

    try:
        response = requests.get(url, headers=headers)
        response.raise_for_status()
        soup = BeautifulSoup(response.text, "html.parser")

        esg_score = 0
        env_score = 0
        soc_score = 0
        gov_score = 0

        # Це лише базовий приклад: знайди блоки з відповідними назвами
        for div in soup.find_all("div"):
            text = div.get_text(strip=True)
            if "ESG Risk Rating" in text:
                esg_score = float(text.split(":")[-1].split()[0])
            elif "Environmental Risk" in text:
                env_score = float(text.split(":")[-1].split()[0])
            elif "Social Risk" in text:
                soc_score = float(text.split(":")[-1].split()[0])
            elif "Governance Risk" in text:
                gov_score = float(text.split(":")[-1].split()[0])

        return {
            "esg_score": esg_score,
            "environment_score": env_score,
            "social_score": soc_score,
            "governance_score": gov_score
        }

    except Exception as e:
        logging.error(f"[Morningstar] Error for {ticker}: {e}")
        return {}

def fetch_esg_data_openesg(ticker: str) -> dict:
    # Приклад: ти можеш пізніше підключити OpenESG API або Morningstar скрейпінг
    # Поки що просто повертаємо пусто
    return {}

