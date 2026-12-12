import json
from pathlib import Path
from typing import Any

from src.logger_config import setup_logger

logger = setup_logger(__name__, "logs/utils.log")


def load_transactions(file_path: str | Path) -> list[dict[str, Any]]:
    """Читает JSON-файл и возвращает список транзакций."""
    logger.info(f"Попытка чтения файла: {file_path}")

    try:
        with open(file_path, encoding="utf-8") as f:
            data = json.load(f)
    except FileNotFoundError:
        logger.error(f"Файл не найден: {file_path}")
        return []
    except json.JSONDecodeError:
        logger.error(f"Ошибка декодирования JSON в файле: {file_path}")
        return []
    except OSError as e:
        logger.error(f"Ошибка доступа к файлу {file_path}: {e}")
        return []

    if not isinstance(data, list):
        logger.error(f"Данные в файле {file_path} не являются списком")
        return []

    logger.info(f"Успешно прочитано {len(data)} транзакций из {file_path}")
    return data
