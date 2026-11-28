import os
from typing import Any

import requests
from dotenv import load_dotenv

load_dotenv()

API_URL = "https://api.apilayer.com/exchangerates_data/convert"


def convert_to_rub(transaction: dict[str, Any]) -> float:
    """Конвертирует сумму транзакции в рубли.

    Для RUB возвращает исходную сумму.
    Для USD/EUR обращается к внешнему API.
    """
    amount = transaction["operationAmount"]["amount"]
    currency = transaction["operationAmount"]["currency"]["code"]

    if currency == "RUB":
        return float(amount)

    api_key = os.getenv("APILAYER_API_KEY")
    if not api_key:
        raise ValueError("APILAYER_API_KEY не задан")

    params = {
        "from": currency,
        "to": "RUB",
        "amount": amount,
    }
    headers = {"apikey": api_key}

    response = requests.get(API_URL, headers=headers, params=params, timeout=10)
    response.raise_for_status()
    return float(response.json()["result"])
