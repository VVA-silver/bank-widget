import logging
import os


def setup_logger(logger_name: str, log_file: str) -> logging.Logger:
    """
    Настраивает и возвращает логгер с заданным именем и файлом для записи.
    """
    # Создаем папку logs, если её нет
    os.makedirs("logs", exist_ok=True)

    # Создаем логгер
    logger = logging.getLogger(logger_name)

    # Устанавливаем уровень логирования (не меньше DEBUG)
    logger.setLevel(logging.DEBUG)

    # Проверяем, чтобы не добавить хендлер дважды (важно при тестах)
    if not logger.handlers:
        # Создаем file_handler. mode="w" перезаписывает файл при каждом запуске
        file_handler = logging.FileHandler(log_file, mode="w", encoding="utf-8")

        # Создаем file_formatter с нужным форматом: время - модуль - уровень - сообщение
        file_formatter = logging.Formatter("%(asctime)s - %(name)s - %(levelname)s - %(message)s")

        # Устанавливаем форматер для хендлера
        file_handler.setFormatter(file_formatter)

        # Добавляем хендлер к логгеру
        logger.addHandler(file_handler)

    return logger
