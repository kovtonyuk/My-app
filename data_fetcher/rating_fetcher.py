import requests
from config import FINNHUB_API_KEY
from datetime import datetime
import logging
from db.database import get_cached_data, cache_data


# def fetch_rating(ticker):
#     url = f"https://finnhub.io/api/v1/stock/recommendation?symbol={ticker}&token={FINNHUB_API_KEY}"
#     try:
#         response = requests.get(url)
#         response.raise_for_status()
#         data = response.json()

#         if data:
#             latest = data[0]
#             total = sum(latest.get(k, 0) for k in ["strongBuy", "buy", "hold", "sell", "strongSell"])
#             rating = "N/A"
#             outlook = "N/A"

#             if total > 0:
#                 score = (
#                     latest.get("strongBuy", 0) * 2 +
#                     latest.get("buy", 0) * 1 +
#                     latest.get("hold", 0) * 0 +
#                     latest.get("sell", 0) * -1 +
#                     latest.get("strongSell", 0) * -2
#                 )
#                 avg_score = score / total

#                 if avg_score >= 1.5:
#                     rating = "Strong Buy"
#                 elif avg_score >= 0.5:
#                     rating = "Buy"
#                 elif avg_score >= -0.5:
#                     rating = "Hold"
#                 elif avg_score >= -1.5:
#                     rating = "Sell"
#                 else:
#                     rating = "Strong Sell"

#                 if avg_score >= 0.5:
#                     outlook = "Positive"
#                 elif avg_score <= -0.5:
#                     outlook = "Negative"
#                 else:
#                     outlook = "Neutral"

#             return {
#                 "ticker": ticker,
#                 "rating": rating,
#                 "outlook": outlook,
#                 "date": latest.get("period", "N/A")
#             }

#     except Exception as e:
#         logging.error(f"Rating fetch error for {ticker}: {e}")

#     return {
#         "ticker": ticker,
#         "rating": "N/A",
#         "outlook": "N/A",
#         "date": datetime.now().strftime("%Y-%m-%d")
#     }

# def fetch_rating(ticker):
#     cache_key = f"rating:{ticker}"
#     cached = get_cached_data(cache_key)
#     if cached:
#         return cached

#     url = f"https://finnhub.io/api/v1/stock/recommendation?symbol={ticker}&token={FINNHUB_API_KEY}"
#     try:
#         response = requests.get(url)
#         response.raise_for_status()
#         data = response.json()

#         if data:
#             latest = data[0]
#             total = sum(latest.get(k, 0) for k in ["strongBuy", "buy", "hold", "sell", "strongSell"])
#             rating = "N/A"
#             outlook = "N/A"

#             if total > 0:
#                 score = (
#                     latest.get("strongBuy", 0) * 2 +
#                     latest.get("buy", 0) * 1 +
#                     latest.get("hold", 0) * 0 +
#                     latest.get("sell", 0) * -1 +
#                     latest.get("strongSell", 0) * -2
#                 )
#                 avg_score = score / total

#                 if avg_score >= 1.5:
#                     rating = "Strong Buy"
#                 elif avg_score >= 0.5:
#                     rating = "Buy"
#                 elif avg_score >= -0.5:
#                     rating = "Hold"
#                 elif avg_score >= -1.5:
#                     rating = "Sell"
#                 else:
#                     rating = "Strong Sell"

#                 if avg_score >= 0.5:
#                     outlook = "Positive"
#                 elif avg_score <= -0.5:
#                     outlook = "Negative"
#                 else:
#                     outlook = "Neutral"

#             result = {
#                 "ticker": ticker,
#                 "rating": rating,
#                 "outlook": outlook,
#                 "date": latest.get("period", datetime.now().strftime("%Y-%m-%d"))
#             }
#             save_company(cache_key, result)
#             return result

#     except Exception as e:
#         logging.error(f"Rating fetch error for {ticker}: {e}")

#     fallback = {
#         "ticker": ticker,
#         "rating": "N/A",
#         "outlook": "N/A",
#         "date": datetime.now().strftime("%Y-%m-%d")
#     }
#     save_company(cache_key, fallback)
#     return fallback

def fetch_rating(ticker):
    cached = get_cached_data(ticker)
    if cached:
        return cached

    url = f"https://finnhub.io/api/v1/stock/recommendation?symbol={ticker}&token={FINNHUB_API_KEY}"
    try:
        response = requests.get(url)
        response.raise_for_status()
        data = response.json()

        if data:
            latest = data[0]
            total = sum(latest.get(k, 0) for k in ["strongBuy", "buy", "hold", "sell", "strongSell"])
            rating = "N/A"
            outlook = "N/A"

            if total > 0:
                score = (
                    latest.get("strongBuy", 0) * 2 +
                    latest.get("buy", 0) * 1 +
                    latest.get("hold", 0) * 0 +
                    latest.get("sell", 0) * -1 +
                    latest.get("strongSell", 0) * -2
                )
                avg_score = score / total

                if avg_score >= 1.5:
                    rating = "Strong Buy"
                elif avg_score >= 0.5:
                    rating = "Buy"
                elif avg_score >= -0.5:
                    rating = "Hold"
                elif avg_score >= -1.5:
                    rating = "Sell"
                else:
                    rating = "Strong Sell"

                if avg_score >= 0.5:
                    outlook = "Positive"
                elif avg_score <= -0.5:
                    outlook = "Negative"
                else:
                    outlook = "Neutral"

            result = {
                "ticker": ticker,
                "rating": rating,
                "outlook": outlook,
                "date": latest.get("period", datetime.now().strftime("%Y-%m-%d"))
            }
            cache_data(ticker, result)
            return result

    except Exception as e:
        logging.error(f"Rating fetch error for {ticker}: {e}")

    fallback = {
        "ticker": ticker,
        "rating": "N/A",
        "outlook": "N/A",
        "date": datetime.now().strftime("%Y-%m-%d")
    }
    cache_data(ticker, fallback)
    return fallback
