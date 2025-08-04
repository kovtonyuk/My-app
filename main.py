from company_selector.screener import fetch_companies_by_criteria
from data_fetcher.rating_fetcher import fetch_rating
from data_fetcher.esg_fetcher import get_esg_data
from data_fetcher.industry_fetcher import fetch_industry_outlook, get_industry_yfinance, normalize_industry_name
from analyzer.analyzer import analyze_company
from analyzer.history_comparator import update_history, compare_with_history
from visualizer.rating_chart import plot_rating_over_time
from reporter.reporter import generate_summary
from reporter.pdf_generator import generate_pdf_report
from notifier.telegram_sender import send_report_to_telegram
import time
import json
import os
from datetime import datetime

CACHE_FILE = "cache/esg_rating_cache.json"
MAX_PER_MINUTE = 60

def load_cache():
    if os.path.exists(CACHE_FILE):
        with open(CACHE_FILE, "r") as f:
            return json.load(f)
    return {}

def save_cache(cache):
    os.makedirs("cache", exist_ok=True)
    with open(CACHE_FILE, "w") as f:
        json.dump(cache, f)

def main():
    companies = fetch_companies_by_criteria()
    print(f"Обрано компаній: {len(companies)}")

    cache = load_cache()
    updated = 0

    for i, company in enumerate(companies):
        ticker = company["ticker"]

        if ticker in cache:
            print(f"Using cached data for {ticker}")
            current_data = cache[ticker]["rating"]

            # if current_data["rating"] == "N/A":
            #     print(f"🔁 Refetching rating for {ticker} due to N/A")
            #     current_data = fetch_rating(ticker)
            #     cache[ticker]["rating"] = current_data

            esg = cache[ticker]["esg"]

            # if current_data["esg"] == "N/A":
            #     print(f"🔁 Refetching rating for {ticker} due to N/A")
            #     current_data = fetch_esg_data(ticker)
            #     cache[ticker]["esg"] = current_data
        else:
            # Передаємо фінансові дані у fetch_rating
            current_data = fetch_rating(ticker)
            #esg = fetch_esg_data(ticker)
            esg = get_esg_data(ticker)
            # if current_data["date"] == "N/A":
            #     current_data["date"] = datetime.now().strftime("%Y-%m-%d")
            cache[ticker] = {"rating": current_data, "esg": esg}
            updated += 1

        industry_name = get_industry_yfinance(ticker)
        industry_name = normalize_industry_name(industry_name)
        industry_outlook = fetch_industry_outlook(industry_name)

        update_history(ticker, current_data)
        history_diff = compare_with_history(ticker, current_data)

        analysis = analyze_company(current_data, history_diff, esg, industry_outlook)
        # додаємо фінансові показники до current_data
        current_data.update({
            "pe_ratio": company.get("pe_ratio"),
            "pb_ratio": company.get("pb_ratio"),
            "current_ratio": company.get("current_ratio"),
            "debt_to_equity": company.get("debt_to_equity"),
            "market_cap": company.get("market_cap"),
        })
        chart_path = plot_rating_over_time(ticker)
        summary = generate_summary(analysis, company, industry_name)
        if chart_path:
             send_report_to_telegram(ticker, summary, chart_path)
        else:
             send_report_to_telegram(ticker, summary, None)
        pdf_path = generate_pdf_report(ticker, summary, chart_path)
        send_report_to_telegram(ticker, summary, pdf_path)
        #send_report_to_telegram(ticker, summary)

        if updated % MAX_PER_MINUTE == 0:
            print("Rate limit reached, sleeping for 60 seconds...")
            time.sleep(60)

    save_cache(cache)

if __name__ == "__main__":
    main()