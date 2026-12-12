from src.logger_config import setup_logger

logger = setup_logger(__name__, "logs/masks.log")


def get_mask_card_number(card_number: str) -> str:
    """Возвращает маску номера карты."""
    logger.info(f"Запрос на маскировку карты: {card_number}")

    card_number_str = str(card_number)
    if not card_number_str or len(card_number_str) < 16:
        logger.error(f"Некорректный номер карты: {card_number}")
        raise ValueError("Номер карты должен содержать не менее 16 цифр")

    masked = (
        f"{card_number_str[:4]} {card_number_str[4:6]}** "
        f"**** {card_number_str[-4:]}"
    )
    logger.info(f"Карта успешно замаскирована: {masked}")
    return masked


def get_mask_account(account_number: str) -> str:
    """Возвращает маску номера счета."""
    logger.info(f"Запрос на маскировку счета: {account_number}")

    account_number_str = str(account_number)
    if not account_number_str or len(account_number_str) < 4:
        logger.error(f"Некорректный номер счета: {account_number}")
        raise ValueError("Номер счета должен содержать не менее 4 цифр")

    masked = f"**{account_number_str[-4:]}"
    logger.info(f"Счет успешно замаскирован: {masked}")
    return masked
