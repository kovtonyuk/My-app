import sqlite3
from datetime import datetime

DB_NAME = 'credit_bot.db'


def init_db():
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS cache (
            ticker TEXT PRIMARY KEY,
            name TEXT,
            sector TEXT,
            pe_ratio REAL,
            pb_ratio REAL,
            debt_to_equity REAL,
            current_ratio REAL,
            market_cap REAL,
            esg_score REAL,
            industry TEXT,
            industry_trend TEXT,
            rating_agency TEXT,
            rating_value TEXT,
            last_updated TEXT,
            summary TEXT
        )
    ''')
    conn.commit()
    conn.close()

def cache_data(ticker, pe_ratio, pb_ratio, debt_to_equity, current_ratio, market_cap, esg_score, industry, summary):
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute('''
        INSERT OR REPLACE INTO cache (ticker, pe_ratio, pb_ratio, debt_to_equity, current_ratio, market_cap, esg_score, industry, summary, last_updated)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    ''', (ticker, pe_ratio, pb_ratio, debt_to_equity, current_ratio, market_cap, esg_score, industry, summary, datetime.utcnow().isoformat()))
    conn.commit()
    conn.close()

def get_cached_data(ticker):
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute('SELECT pe_ratio, pb_ratio, debt_to_equity, current_ratio, market_cap, esg_score, industry, summary, last_updated FROM cache WHERE ticker = ?', (ticker,))
    row = c.fetchone()
    conn.close()
    if row:
        return {
            'pe_ratio': row[0],
            'pb_ratio': row[1],
            'debt_to_equity': row[2],
            'current_ratio': row[3],
            'market_cap': row[4],
            'esg_score': row[5],
            'industry': row[6],
            'summary': row[7],
            'last_updated': row[8]
        }
    return None

def save_company_data(data: dict):
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute('''
        INSERT OR REPLACE INTO cache (
            ticker, name, sector, pe_ratio, pb_ratio, debt_to_equity, current_ratio, market_cap,
            esg_score, industry, industry_trend, rating_agency, rating_value, last_updated
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    ''', (
        data["ticker"], data["name"], data["sector"],
        data["pe_ratio"], data["pb_ratio"], data["debt_to_equity"], data["current_ratio"], data["market_cap"],
        data["esg_score"], data["industry"], data["industry_trend"],
        data["rating_agency"], data["rating_value"], data["last_updated"]
    ))
    conn.commit()
    conn.close()

def get_company_from_db(ticker: str):
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    c = conn.cursor()

    c.execute("SELECT * FROM cache WHERE ticker = ?", (ticker,))
    row = c.fetchone()
    conn.close()

    if row:
        return dict(row)
    return None