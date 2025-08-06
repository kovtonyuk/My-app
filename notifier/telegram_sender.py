import requests
from config import TELEGRAM_BOT_TOKEN, TELEGRAM_CHAT_ID
import logging
import re

def dict_to_multiline_string(data: dict) -> str:
    lines = []
    for k, v in data.items():
        key = escape_markdown(str(k))
        val = escape_markdown(repr(v))
        lines.append(f"'{key}': {val},")
    return '\n'.join(lines)

def escape_markdown(text: str) -> str:
    escape_chars = r'\_*[]()~`>#+-=|{}.!'
    return re.sub(f"([{re.escape(escape_chars)}])", r'\\\1', text)

def send_report_to_telegram(ticker, summary):
    bot_token = TELEGRAM_BOT_TOKEN
    chat_id = TELEGRAM_CHAT_ID

    # 1. Надсилаємо текстовий підсумок
    msg_url = f"https://api.telegram.org/bot{bot_token}/sendMessage"
    text = f"*{escape_markdown(ticker)} Summary:*\n{dict_to_multiline_string(summary)}"

    msg_response = requests.post(msg_url, data={
        "chat_id": chat_id,
        "text": text,
        "parse_mode": "Markdown"
    })

    if not msg_response.ok:
        logging.error(f"Failed to send message: {msg_response.status_code} {msg_response.text}")

    # 2. Надсилаємо файл-графік
    # if chart_path is not None:
    #     try:
    #         with open(chart_path, "rb") as f:
    #             file_url = f"https://api.telegram.org/bot{bot_token}/sendDocument"
    #             doc_response = requests.post(
    #                 file_url,
    #                 data={
    #                     "chat_id": chat_id,
    #                     "caption": f"{ticker} — графік рейтингу за часом"
    #                 },
    #                 files={"document": f}
    #             )
    #             if not doc_response.ok:
    #                 logging.error(f"Failed to send document: {doc_response.status_code} {doc_response.text}")
    #     except FileNotFoundError:
    #         logging.error(f"Chart file not found: {chart_path}")
    # else:
    #     logging.error(f"Chart path is None, файл не існує або не створений")

    # 2. Надсилаємо PDF-файл
    # if file_path and os.path.exists(file_path):
    #     with open(file_path, "rb") as file:
    #         file_type = 'document' if file_path.endswith('.pdf') else 'photo'
    #         file_field = ('document' if file_type == 'document' else 'photo')

    #         requests.post(
    #             f"https://api.telegram.org/bot{bot_token}/send{file_type.capitalize()}",
    #             data={"chat_id": chat_id},
    #             files={file_field: file}
    #         )
    # with open(pdf_path, "rb") as f:
    #     file_url = f"https://api.telegram.org/bot{bot_token}/sendDocument"
    #     requests.post(file_url, data={"chat_id": chat_id}, files={"document": f})
