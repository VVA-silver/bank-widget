import logging
import os

import pandas as pd

from src.logger_config import setup_logger

# Создаем логгер для этого модуля
logger = setup_logger(__name__, "logs/file_readers.log")


def load_transactions_from_csv(file_path: str) -> list[dict]:
    """
    Считывает финансовые операции из CSV-файла.

    Args:
        file_path: Путь к CSV-файлу.

    Returns:
        Список словарей с транзакциями.
    """
    logger.info(f"Попытка чтения CSV файла: {file_path}")

    if not os.path.exists(file_path):
        logger.error(f"Файл не найден: {file_path}")
        return []

    try:
        # В российских выгрузках часто используется разделитель ';'
        df = pd.read_csv(file_path, sep=';')

        # Преобразуем NaN в None для корректной работы со словарями
        df = df.where(pd.notnull(df), None)

        # Преобразуем DataFrame в список словарей
        transactions = df.to_dict(orient='records')

        logger.info(f"Успешно прочитано {len(transactions)} транзакций из CSV")
        return transactions

    except Exception as e:
        logger.error(f"Ошибка при чтении CSV файла {file_path}: {e}")
        return []


def load_transactions_from_excel(file_path: str) -> list[dict]:
    """Считывает транзакции из excel файла и возвращает список словарей с транзакциями"""
    path = str(file_path)
    if not os.path.exists(path):
        raise FileNotFoundError(f"Файл не найден: {path}")
    if not path.lower().endswith((".xlsx", ".xls")):
        raise ValueError("Файл должен быть в формате .xlsx или .xls")

    try:
        excel_data = pd.read_excel(path)
    except Exception as e:
        raise ValueError(f"Ошибка чтения Excel: {e}")
    if excel_data.empty:
        raise ValueError("Excel-файл пуст")

    transactions = excel_data.to_dict(orient="records")
    if not transactions:
        raise ValueError("Нет данных для обработки")
    return transactions