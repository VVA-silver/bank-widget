import re
from collections import Counter
from typing import List


def filter_by_state(data: list[dict], state: str = "EXECUTED") -> list[dict]:
    """
    Фильтрует список словарей по значению ключа 'state'.
    Безопасно работает с None и нестроковыми значениями (CSV/Excel).
    """
    result = []
    for item in data:
        raw_state = item.get("state", "")
        state_str = str(raw_state).strip().upper()
        if state_str == str(state).strip().upper():
            result.append(item)
    return result


def sort_by_date(data: List[dict], reverse: bool = True) -> List[dict]:
    """
    Сортирует список словарей по значению ключа 'date'.

    :param data: список словарей с банковскими операциями
    :param reverse: порядок сортировки; True — убывание (новые первыми),
                    False — возрастание (старые первыми); по умолчанию True
    :return: новый список словарей, отсортированный по дате
    """
    return sorted(data, key=lambda item: item.get("date", ""), reverse=reverse)


def process_bank_search(data: list[dict], search: str) -> list[dict]:
    """
    Фильтрует список транзакций по строке поиска в описании.
    Использует регулярные выражения (регистронезависимый поиск).
    """
    if not search:
        return data

    pattern = re.compile(re.escape(search), re.IGNORECASE)
    result = []

    for item in data:
        description = item.get("description", "")
        if pattern.search(description):
            result.append(item)

    return result


def process_bank_operations(data: list[dict], categories: list) -> dict:
    """
    Подсчитывает количество операций по заданным категориям (из поля description).
    """
    descriptions = [item.get("description") for item in data if item.get("description") in categories]

    counter = Counter(descriptions)
    result = {category: counter.get(category, 0) for category in categories}
    return result
