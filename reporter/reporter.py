from db.database import get_company_from_db

def format_graham_analysis(ticker: str) -> str:
    company = get_company_from_db(ticker)
    if not company:
        return f"Не вдалося знайти фінансові дані для {ticker}."

    pe = company.get("pe_ratio")
    pb = company.get("pb_ratio")
    de = company.get("debt_to_equity")
    cr = company.get("current_ratio")
    mc  = company.get("market_cap")

    def fmt(value, fmt_str="{:.2f}"):
        return fmt_str.format(value) if value is not None else "N/A"
    
    def verdict_label(condition):
        return "✅" if condition else "❌"
    
    result = f"📘 **Аналіз за методом Бенджаміна Грехема для {ticker}:**\n"

    conditions = [
        ("P/E < 15", pe, pe is not None and pe < 15),
        ("P/B < 1.5", pb, pb is not None and pb < 1.5),
        ("Debt/Equity < 0.5", de, de is not None and de < 0.5),
        ("Current Ratio > 2", cr, cr is not None and cr > 2),
        ("Market Cap > mc/1_000_000", mc, mc is not None and mc >  100_000_000),
    ]

    for label, value, passed in conditions:
        result += f"{verdict_label(passed)} {label} (значення: {fmt(value)})\n"

    # Обчислення P/E × P/B якщо можливо
    pe_pb_product = pe * pb if pe is not None and pb is not None else None
    verdict = "✅" if (
        pe is not None and pe < 15 and
        pb is not None and pb < 1.5 and
        de is not None and de < 0.5 and
        cr is not None and cr > 2 and
        mc is not None and mc > 100_000_000 and
        pe_pb_product is not None and pe_pb_product < 22.5
    ) else "❌"

    result += (
        f"\n📊 Деталі:\n"
        f" - P/E Ratio: {fmt(pe)} (target < 15)\n"
        f" - P/B Ratio: {fmt(pb)} (target < 1.5)\n"
        f" - P/E × P/B: {fmt(pe_pb_product)} (target < 22.5)\n"
        f" - Current Ratio: {fmt(cr)} (target > 2)\n"
        f" - Debt-to-Equity: {fmt(de)} (target < 0.5)\n"
        f" - Market Cap: {fmt(mc / 1_000_000, '{:,.1f}') if mc is not None else 'N/A'} M $ (target > 100 M)\n"
        f"\n🏁 Висновок: {verdict}"
    )

    return result



def generate_summary(analysis, company=None, industry_name=None):       
    summary = ""
    if 'rating' in analysis['current']:
        summary += f"Rating: {analysis['current']['rating']}\n"
    summary += f"Outlook: {analysis['current'].get('outlook', 'Unknown')}\n"
    if analysis.get("history_diff"):
        summary += f"Changes: {analysis['history_diff']}\n"
    summary += f"Total ESG Score: {analysis['esg']['esg_score']},\n"
    summary += f"ESG Environmental Score: {analysis['esg'].get('environment_score', 0)},\n"
    summary += f"ESG Social Score: {analysis['esg'].get('social_score', 0)},\n"
    summary += f"ESG Governance Score: {analysis['esg'].get('governance_score', 0)},\n"
    summary += f"Risk: {analysis['esg'].get('industry_risk', 'N/A')}\n"
    if industry_name:
        summary += f"Industry: {industry_name}\n"
    summary += f"Industry Trend: {analysis['industry']['trend']}\n"
    summary += f"Conclusion: {analysis['conclusion']}\n"

    if company:
        summary += "\n" + format_graham_analysis(company)

    return summary
