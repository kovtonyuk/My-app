import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from datetime import datetime
import json
import os

# Карта рейтингов у числові значення (враховуючи стандарт Fitch / S&P шкалу)
rating_scale = {
    "AAA": 1,
    "AA+": 2, "AA": 3, "AA-": 4,
    "A+": 5, "A": 6, "A-": 7,
    "BBB+": 8, "BBB": 9, "BBB-": 10,
    "BB+": 11, "BB": 12, "BB-": 13,
    "B+": 14, "B": 15, "B-": 16,
    "CCC+": 17, "CCC": 18, "CCC-": 19,
    "CC": 20, "C": 21, "D": 22
}

def plot_rating_over_time(ticker):
    history_file = f"data/history/{ticker}.json"
    if not os.path.exists(history_file):
        return None

    with open(history_file, "r") as f:
        history = json.load(f)

    dates = []
    ratings = []
    for entry in history:
        date_str = entry.get("date", "")
        rating_str = entry.get("rating", None)

        # Пропускаємо записи з некоректною датою або рейтингом
        try:
            date_obj = datetime.strptime(date_str, "%Y-%m-%d")
        except ValueError:
            # Якщо дата некоректна, пропускаємо запис
            continue

        rating_val = rating_scale.get(rating_str, None)
        if rating_val is None:
            continue

        dates.append(date_obj)
        ratings.append(rating_val)

    if not dates:
        return None  # Нема валідних даних для побудови графіка

    plt.figure(figsize=(10, 5))
    plt.plot(dates, ratings, marker='o')

    plt.title(f"Rating History: {ticker}")
    plt.xlabel("Date")
    plt.ylabel("Rating")

    plt.gca().xaxis.set_major_formatter(mdates.DateFormatter('%Y-%m-%d'))
    plt.gca().xaxis.set_major_locator(mdates.AutoDateLocator())

    plt.gcf().autofmt_xdate()

    yticks = list(rating_scale.values())
    yticklabels = list(rating_scale.keys())
    plt.yticks(yticks, yticklabels)

    chart_path = f"data/{ticker}_rating_chart.png"
    plt.savefig(chart_path)
    plt.close()

    return chart_path
