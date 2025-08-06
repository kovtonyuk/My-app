from datetime import datetime
from db.database import init_db, get_cached_data, cache_data, save_company_data
from company_selector.screener import fetch_companies_by_criteria
from data_fetcher.rating_fetcher import fetch_rating
from data_fetcher.esg_fetcher import get_esg_data
from analyzer.analyzer import analyze_company, detect_trend_for_industry
from analyzer.history_comparator import compare_with_history
from reporter.reporter import generate_summary
from notifier.telegram_sender import send_report_to_telegram
from data_fetcher.industry_fetcher import get_industry_yfinance, fetch_industry_outlook

def main():
    init_db()
    tickers = fetch_companies_by_criteria()

    for company in tickers:
        ticker = company["ticker"]
        company_name = company.get("name", "Unknown")
        sector = company.get("sector", "Unknown")

        cached = get_cached_data(ticker)

        if cached:
            print(f"Using cached data for {ticker}")
            summary = cached.get('summary', '')
            current_data = {
                "pe_ratio": cached.get('pe_ratio'),
                "pb_ratio": cached.get('pb_ratio'),
                "debt_to_equity": cached.get('debt_to_equity'),
                "current_ratio": cached.get('current_ratio'),
                "market_cap": cached.get('market_cap'),
                "esg_score": cached.get('esg_score'),
                "industry": cached.get('industry'),
                "rating": cached.get('rating_value')
            }
            industry_name = cached.get("industry", "Unknown")
            industry_info = {"trend": cached.get("industry_trend", "Unknown")}
            esg_data = {"esg_score": cached.get("esg_score", 0)} 
        else:
            # 1. Fetch дані
            current_data = fetch_rating(ticker)
            esg_data = get_esg_data(ticker)
            industry_name = get_industry_yfinance(ticker)
            industry_info = fetch_industry_outlook(industry_name)

            history_diff = compare_with_history(ticker, current_data)
            analysis = analyze_company(current_data, history_diff, esg_data, industry_info)
            summary = generate_summary(analysis, company=ticker, industry_name=industry_name)

            # 2. Кешування для Telegram
            cache_data(
                ticker,
                current_data.get('pe_ratio'),
                current_data.get('pb_ratio'),
                current_data.get('debt_to_equity'),
                current_data.get('current_ratio'),
                current_data.get('market_cap'),
                current_data.get('esg_score'),
                industry_name   ,
                summary
            )

            # 3. Збереження в базу
            save_company_data({
                "ticker": ticker,
                "name": company_name,
                "sector": sector,
                "pe_ratio": current_data.get('pe_ratio'),
                "pb_ratio": current_data.get('pb_ratio'),
                "debt_to_equity": current_data.get('debt_to_equity'),
                "current_ratio": current_data.get('current_ratio'),
                "market_cap": current_data.get('market_cap'),
                "esg_score": esg_data.get("esg_score", 0),
                "industry": industry_name,
                "industry_trend": industry_info.get("trend", "Unknown"),
                "rating_agency": "Moody’s",
                "rating_value": current_data.get("rating", "N/A"),
                "last_updated": datetime.now().isoformat()
            })

        # 4. Надіслати в Telegram
        send_report_to_telegram(ticker, {
            "ticker": ticker,
            "name": company_name,
            "sector": sector,
            "pe_ratio": current_data.get('pe_ratio'),
            "pb_ratio": current_data.get('pb_ratio'),
            "debt_to_equity": current_data.get('debt_to_equity'),
            "current_ratio": current_data.get('current_ratio'),
            "market_cap": current_data.get('market_cap'),
            "esg_score": esg_data.get("esg_score", 0),
            "industry": industry_name,
            "industry_trend": industry_info.get("trend", "Unknown"),
            "rating_agency": "Moody’s",
            "rating_value": current_data.get("rating", "N/A"),
            "last_updated": datetime.now().isoformat()
        })

if __name__ == '__main__':
    main()