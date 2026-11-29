import json
from pathlib import Path
from typing import Any

from src.logger_config import setup_logger

# Создаем и настраиваем логгер для модуля utils
logger = setup_logger(__name__, "logs/utils.log")


def load_transactions(file_path: str | Path) -> list[dict[str, Any]]:
    """Читает JSON-файл и возвращает список транзакций."""
    logger.info(f"Попытка чтения файла: {file_path}")

    try:
        with open(file_path, encoding="utf-8") as f:
            data = json.load(f)
    except FileNotFoundError:
        # Ошибка 1: Файл не найден
        logger.error(f"Файл не найден: {file_path}")
        return []
    except json.JSONDecodeError:
        # Ошибка 2: Невалидный JSON или пустой файл
        logger.error(f"Ошибка декодирования JSON в файле: {file_path}")
        return []
    except OSError as e:
        # Ошибка 3: Проблемы с доступом
        logger.error(f"Ошибка доступа к файлу {file_path}: {e}")
        return []

    if not isinstance(data, list):
        # Ошибка 4: Данные не являются списком
        logger.error(f"Данные в файле {file_path} не являются списком")
        return []

    # Успешное завершение
    logger.info(f"Успешно прочитано {len(data)} транзакций из {file_path}")
    return data


import json
import logging
import os
from pathlib import Path
from typing import Any

# --- НАСТРОЙКА ЛОГГЕРА ДЛЯ МОДУЛЯ UTILS ---
logger = logging.getLogger(__name__)
logger.setLevel(logging.DEBUG)

# Создаем папку, если её нет
os.makedirs("logs", exist_ok=True)

# FileHandler с mode="w" для перезаписи при каждом запуске
file_handler = logging.FileHandler("logs/utils.log", mode="w", encoding="utf-8")

# Форматтер
file_formatter = logging.Formatter("%(asctime)s - %(name)s - %(levelname)s - %(message)s")
file_handler.setFormatter(file_formatter)

# Добавляем handler
logger.addHandler(file_handler)
# -------------------------------------------


def load_transactions(file_path: str | Path) -> list[dict[str, Any]]:
    """Читает JSON-файл и возвращает список транзакций.

    Возвращает пустой список, если файл не найден, пуст
    или содержит не список.
    """
    logger.info(f"Попытка чтения файла: {file_path}")

    try:
        with open(file_path, encoding="utf-8") as f:
            data = json.load(f)
    except FileNotFoundError:
        # Ошибка 1: Файл не найден
        logger.error(f"Файл не найден: {file_path}")
        return []
    except json.JSONDecodeError:
        # Ошибка 2: Файл пуст или содержит невалидный JSON
        logger.error(f"Ошибка декодирования JSON в файле: {file_path}")
        return []
    except OSError as e:
        # Ошибка 3: Проблемы с доступом к файлу
        logger.error(f"Ошибка доступа к файлу {file_path}: {e}")
        return []

    if not isinstance(data, list):
        # Ошибка 4: JSON содержит не список (например, словарь)
        logger.error(f"Данные в файле {file_path} не являются списком")
        return []
    # Успешное завершение
    logger.info(f"Успешно прочитано {len(data)} транзакций из {file_path}")
    return data
