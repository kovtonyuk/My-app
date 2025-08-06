# import sqlite3
# import json
# import os

# DB_PATH = os.getenv("DB_PATH", "credit_bot.db")


# def get_db_connection():
#     conn = sqlite3.connect(DB_PATH)
#     conn.row_factory = sqlite3.Row
#     return conn


# def init_db():
#     conn = get_db_connection()
#     cursor = conn.cursor()

#     cursor.execute('''
#         CREATE TABLE IF NOT EXISTS cache (
#             ticker TEXT PRIMARY KEY,
#             rating TEXT,
#             esg_score REAL,
#             pe_ratio REAL,
#             pb_ratio REAL,
#             current_ratio REAL,
#             debt_to_equity REAL,
#             market_cap REAL,
#             updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
#         )
#     ''')

#     conn.commit()
#     conn.close()


# def load_from_cache(key: str):
#     conn = get_db_connection()
#     cursor = conn.cursor()

#     cursor.execute("SELECT value FROM cache WHERE key = ?", (key,))
#     row = cursor.fetchone()

#     conn.close()

#     if row:
#         return json.loads(row['value'])
#     return None


# def save_to_cache(ticker, rating_data, esg_data, company_metrics):
#     conn = get_db_connection()
#     cursor = conn.cursor()

#     json_data = json.dumps(data)
#     cursor.execute('''
#         INSERT INTO cache (ticker, rating, esg_score, pe_ratio, pb_ratio, current_ratio, debt_to_equity, market_cap)
#         VALUES (?, ?, ?, ?, ?, ?, ?, ?)
#         ON CONFLICT(ticker) DO UPDATE SET
#             rating=excluded.rating,
#             esg_score=excluded.esg_score,
#             pe_ratio=excluded.pe_ratio,
#             pb_ratio=excluded.pb_ratio,
#             current_ratio=excluded.current_ratio,
#             debt_to_equity=excluded.debt_to_equity,
#             market_cap=excluded.market_cap,
#             updated_at=CURRENT_TIMESTAMP
#     ''', (
#         ticker,
#         rating_data.get("rating"),
#         esg_data.get("score"),  # змінити ключ якщо потрібно
#         company_metrics.get("pe_ratio"),
#         company_metrics.get("pb_ratio"),
#         company_metrics.get("current_ratio"),
#         company_metrics.get("debt_to_equity"),
#         company_metrics.get("market_cap"),))

#     conn.commit()
#     conn.close()

# def load_all_cache():
#     conn = get_db_connection()
#     cursor = conn.cursor()

#     cursor.execute("SELECT key, value FROM cache")
#     rows = cursor.fetchall()
#     conn.close()

#     cache = {}
#     for row in rows:
#         cache[row['key']] = json.loads(row['value'])
#     return cache



import sqlite3
import json
from datetime import datetime

DB_NAME = 'credit_bot.db'


def init_db():
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS cache (ticker TEXT PRIMARY KEY, data TEXT, timestamp TEXT)''')
    c.execute('''CREATE TABLE IF NOT EXISTS companies (ticker TEXT PRIMARY KEY, name TEXT)''')
    c.execute('''CREATE TABLE IF NOT EXISTS alerts (ticker TEXT PRIMARY KEY, last_price REAL)''')
    conn.commit()
    conn.close()


def cache_data(ticker: str, data: dict):
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute("REPLACE INTO cache (ticker, data, timestamp) VALUES (?, ?, ?)",
              (ticker, json.dumps(data), datetime.utcnow().isoformat()))
    conn.commit()
    conn.close()


def get_cached_data(ticker: str):
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute("SELECT data FROM cache WHERE ticker = ?", (ticker,))
    row = c.fetchone()
    conn.close()
    if row:
        return json.loads(row[0])
    return None


def save_company(ticker: str, name: str):
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute("REPLACE INTO companies (ticker, name) VALUES (?, ?)", (ticker, name))
    conn.commit()
    conn.close()


def get_all_companies():
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute("SELECT ticker, name FROM companies")
    companies = c.fetchall()
    conn.close()
    return companies


def update_alert_price(ticker: str, price: float):
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute("REPLACE INTO alerts (ticker, last_price) VALUES (?, ?)", (ticker, price))
    conn.commit()
    conn.close()


def get_last_alert_price(ticker: str):
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute("SELECT last_price FROM alerts WHERE ticker = ?", (ticker,))
    row = c.fetchone()
    conn.close()
    return row[0] if row else None

