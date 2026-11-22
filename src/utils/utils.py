import json
from pathlib import Path
from typing import Any


def load_transactions(file_path: str | Path) -> list[dict[str, Any]]:
    """Читает JSON-файл и возвращает список транзакций.

    Если файл не найден, пуст или содержит не список — возвращает [].
    """
    try:
        with open(file_path, encoding="utf-8") as f:
            data = json.load(f)
    except (FileNotFoundError, json.JSONDecodeError, OSError):
        return []

    if not isinstance(data, list):
        return []

    return data
