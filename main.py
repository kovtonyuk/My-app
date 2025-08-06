from db.database import get_cached_data, cache_data
from company_selector.screener import fetch_companies_by_criteria
from data_fetcher.rating_fetcher import fetch_rating
from data_fetcher.esg_fetcher import get_esg_data
from data_fetcher.industry_fetcher import get_industry_yfinance
from analyzer.analyzer import analyze_company
from analyzer.history_comparator import compare_with_history
from reporter.reporter import generate_summary
from notifier.telegram_sender import send_report_to_telegram


def process_company(ticker):
    print(f"\n⏳ Обробка компанії {ticker}...")

    # Спроба взяти з кешу
    cached_data = get_cached_data(ticker)
    if cached_data:
        print(f"✅ Дані знайдено в кеші для {ticker}")
        summary = cached_data
    else:
        print(f"📥 Отримання нових даних для {ticker}...")
        company = {"ticker": ticker}

        # Отримання даних
        company.update(fetch_rating(ticker))         # рейтинги
        company.update(get_esg_data(ticker))              # ESG
        company.update(get_industry_yfinance(ticker))       # галузь

        analysis_result = analyze_company(ticker)
        company.update(analysis_result)

        compare_with_history(company)

        # Підготовка зведених даних
        summary = {
            "ticker": ticker,
            "rating": company.get("rating"),
            "esg_score": company.get("esg_score"),
            "industry_trend": company.get("industry_trend"),
            "analysis": company.get("analysis"),
            "pe_ratio": company.get("pe_ratio"),
            "pb_ratio": company.get("pb_ratio"),
            "current_ratio": company.get("current_ratio"),
            "debt_to_equity": company.get("debt_to_equity"),
            "market_cap": company.get("market_cap"),
        }

        # Кешування
        cache_data(ticker, summary)

    # Надсилання
    send_report_to_telegram(ticker, summary)
    generate_summary(ticker, summary)


def main():
    companies = fetch_companies_by_criteria()
    for ticker in companies:
        try:
            process_company(ticker)
        except Exception as e:
            print(f"❌ Помилка під час обробки {ticker}: {e}")


if __name__ == "__main__":
    main()
