import re
from collections import Counter
from typing import List


def filter_by_state(data: List[dict], state: str = "EXECUTED") -> List[dict]:
    """
    Фильтрует список словарей по значению ключа 'state'.

    :param data: список словарей с банковскими операциями
    :param state: значение статуса для фильтрации (по умолчанию 'EXECUTED')
    :return: отфильтрованный список словарей
    """
    return [item for item in data if item.get("state") == state]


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
    descriptions = [
        item.get("description")
        for item in data
        if item.get("description") in categories
    ]

    counter = Counter(descriptions)
    result = {category: counter.get(category, 0) for category in categories}
    return result
