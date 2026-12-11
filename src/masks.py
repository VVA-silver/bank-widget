import logging
from typing import Any

# Импортируем наш конфигуратор
from src.logger_config import setup_logger

# Создаем и настраиваем логгер для модуля masks
logger = setup_logger(__name__, "logs/masks.log")


# === ВАШИ СУЩЕСТВУЮЩИЕ ФУНКЦИИ ===
# (Убедитесь, что у вас нет дубликатов функций, как было на прошлом скриншоте)


def get_mask_card_number(card_number: str) -> str:
    """Возвращает маску номера карты."""
    # Логируем начало работы (успешный сценарий)
    logger.info(f"Запрос на маскировку карты: {card_number}")

    card_number_str = str(card_number)
    if not card_number_str or len(card_number_str) < 16:
        # Логируем ошибку с уровнем ERROR
        logger.error(f"Некорректный номер карты: {card_number}")
        raise ValueError("Номер карты должен содержать не менее 16 цифр")

    masked = f"{card_number_str[:4]} {card_number_str[4:6]}** **** {card_number_str[-4:]}"

    # Логируем успешное завершение
    logger.info(f"Карта успешно замаскирована: {masked}")
    return masked


def get_mask_account(account_number: str) -> str:
    """Возвращает маску номера счета."""
    logger.info(f"Запрос на маскировку счета: {account_number}")

    account_number_str = str(account_number)
    if not account_number_str or len(account_number_str) < 4:
        # Логируем ошибку с уровнем ERROR
        logger.error(f"Некорректный номер счета: {account_number}")
        raise ValueError("Номер счета должен содержать не менее 4 цифр")

    masked = f"**{account_number_str[-4:]}"

    # Логируем успешное завершение
    logger.info(f"Счет успешно замаскирован: {masked}")
    return masked


import logging
import os

# --- НАСТРОЙКА ЛОГГЕРА ДЛЯ МОДУЛЯ MASKS ---
# 1. Создаем логгер с именем текущего модуля (__name__)
logger = logging.getLogger(__name__)

# 2. Устанавливаем минимальный уровень логирования (DEBUG и выше)
logger.setLevel(logging.DEBUG)

# 3. Создаем папку logs, если её еще нет (exist_ok=True не выдаст ошибку, если папка уже есть)
os.makedirs("logs", exist_ok=True)

# 4. Создаем FileHandler. mode="w" означает, что файл будет перезаписываться при каждом запуске.
# encoding="utf-8" нужен для корректной работы с русскими символами.
file_handler = logging.FileHandler("logs/masks.log", mode="w", encoding="utf-8")

# 5. Создаем Formatter. Формат: время - имя модуля - уровень - сообщение
file_formatter = logging.Formatter("%(asctime)s - %(name)s - %(levelname)s - %(message)s")

# 6. Устанавливаем форматер для handler'а
file_handler.setFormatter(file_formatter)

# 7. Добавляем handler к логгеру
logger.addHandler(file_handler)


# ------------------------------------------


def get_mask_card_number(card_number: str) -> str:
    """Возвращает маску номера карты.

    Пример: 1234 56** **** 1234
    """
    # Логируем начало работы (успешный сценарий)
    logger.info(f"Запрос на маскировку карты: {card_number}")

    # Проверка на корректность (ошибочный сценарий)
    if not card_number or len(card_number) < 16:
        logger.error(f"Некорректный номер карты: {card_number}")
        raise ValueError("Номер карты должен содержать не менее 16 цифр")

    # Ваш существующий код маскировки карты...
    # Например:
    masked = f"{card_number[:4]} {card_number[4:6]}** **** {card_number[-4:]}"

    # Логируем успешный результат
    logger.info(f"Карта успешно замаскирована: {masked}")
    return masked


def get_mask_account(account_number: str) -> str:
    """Возвращает маску номера счета.

    Пример: **1234
    """
    logger.info(f"Запрос на маскировку счета: {account_number}")

    if not account_number or len(account_number) < 4:
        logger.error(f"Некорректный номер счета: {account_number}")
        raise ValueError("Номер счета должен содержать не менее 4 цифр")

    # Ваш существующий код маскировки счета...
    masked = f"**{account_number[-4:]}"

    logger.info(f"Счет успешно замаскирован: {masked}")
    return masked

    card_number = str(card_number)
    return f"{card_number[:4]} " f"{card_number[4:6]}** " f"**** " f"{card_number[-4:]}"


def get_mask_account(account_number: int | str) -> str:
    """
    Маскирует номер банковского счёта.

    :param account_number: номер счёта
    :return: строка вида '**7890'
    """
    account_number = str(account_number)
    return f"**{account_number[-4:]}"
