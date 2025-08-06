from data_fetcher.esg_fetcher import determine_industry_risk

def analyze_company(current_data, history_diff, esg_data, industry):
    rating = current_data.get("rating", "N/A")
    outlook = current_data.get("outlook", "N/A")
    esg_score = esg_data.get("esg_score", 0)
    industry_trend = industry.get("trend", "Unknown")


    # Оцінка ESG
    if esg_score >= 70:
        esg_eval = "low ESG risk"
    elif esg_score >= 50:
        esg_eval = "moderate ESG risk"
    else:
        esg_eval = "high ESG risk"

    # Історія рейтингу
    if history_diff and "rating" in history_diff:
        rating_change = history_diff["rating"]
        if "upgraded" in rating_change:
            rating_eval = "improving credit profile"
        elif "downgraded" in rating_change:
            rating_eval = "worsening credit profile"
        else:
            rating_eval = "stable credit profile"
    else:
        rating_eval = "stable credit profile"

    # Загальний висновок
    conclusion = (
        f"{rating_eval.capitalize()} ({rating}, outlook: {outlook}). "
        f"Industry trend is {industry_trend.lower()}. "
        f"The company has {esg_eval} based on ESG data."
    )
    
    analysis = {
        "current": current_data,
        "history_diff": history_diff,
        "esg": esg_data,
        "industry": industry,
        "conclusion": conclusion
    }

    analysis["esg"]["industry_risk"] = determine_industry_risk(industry)
    
    return analysis

def detect_trend_for_industry(ticker, industry_data):
    """
    Простий тренд: росте, падає або стабільний.
    """
    if len(industry_data) < 2:
        return 'unknown'

    diffs = [industry_data[i+1] - industry_data[i] for i in range(len(industry_data)-1)]
    avg_change = sum(diffs) / len(diffs)

    if avg_change > 0.05:
        return 'growing'
    elif avg_change < -0.05:
        return 'declining'
    else:
        return 'stable'
