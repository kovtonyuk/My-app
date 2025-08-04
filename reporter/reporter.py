def format_graham_analysis(company: dict) -> str:
    pe  = company.get("pe_ratio", 0)
    pb  = company.get("pb_ratio", 0)
    cr  = company.get("current_ratio", 0)
    d2e = company.get("debt_to_equity", 0)
    mc  = company.get("market_cap", 0)

    # базові пороги
    pe_ok  = pe < 15
    pb_ok  = pb < 1.5
    cr_ok  = cr > 2
    d2e_ok = d2e < 0.5           # класичний поріг Грехема
    size_ok = mc > 100_000_000   # > 100 млн $

    # комбінований тест P/E × P/B
    pegpb_ok = (pe * pb) < 22.5

    verdict = "PASS" if all([pe_ok, pb_ok, cr_ok, d2e_ok, size_ok, pegpb_ok]) else "FAIL"

    return (
        f"Graham Analysis for {company['ticker']}:\n"
        f" - P/E Ratio: {pe:.2f}  (target < 15)\n"
        f" - P/B Ratio: {pb:.2f}  (target < 1.5)\n"
        f" - P/E × P/B  : {pe*pb:.2f}  (target < 22.5)\n"
        f" - Current Ratio: {cr:.2f}  (target > 2)\n"
        f" - Debt-to-Equity: {d2e:.2f}  (target < 0.5)\n"
        f" - Market Cap: {mc/1_000_000:,.1f} M $ (target > 100 M)\n"
        f" - Verdict: {verdict}\n"
    )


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
