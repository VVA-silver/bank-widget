from src.file_readers import load_transactions_from_csv, load_transactions_from_excel
from src.utils.utils import load_transactions
from src.processing.processing import filter_by_state, sort_by_date, process_bank_search
from src.masks import get_mask_account, get_mask_card_number


def _get_amount_and_currency(t: dict) -> tuple[str, str]:
    """Извлекает сумму и валюту из транзакции любого формата (JSON/CSV/Excel)."""
    # Вариант 1: JSON-формат (вложенный operationAmount)
    if "operationAmount" in t and isinstance(t["operationAmount"], dict):
        amount = t["operationAmount"].get("amount", "")
        currency = t["operationAmount"].get("currency", {}).get("name", "")
        return str(amount), str(currency)

    # Вариант 2: CSV/Excel — поля на верхнем уровне
    amount = t.get("amount", t.get("Amount", ""))
    currency = t.get("currency_name", t.get("Currency", t.get("currency", "")))
    return str(amount), str(currency)


def _mask_item(item: str) -> str:
    """Маскирует карту или счет в строке (универсально для JSON/CSV/Excel)."""
    if not item:
        return item
    item = str(item).strip()

    if item.startswith("Счет"):
        number = item.split()[-1]
        return f"Счет {get_mask_account(number)}"

    # Если строка состоит только из цифр — это карта
    if item.isdigit():
        return get_mask_card_number(item)

    parts = item.split()
    if len(parts) >= 2:
        number = parts[-1]
        if number.isdigit():
            name = " ".join(parts[:-1])
            return f"{name} {get_mask_card_number(number)}"
    return item


def print_transaction(t: dict) -> None:
    """Выводит транзакцию в читаемом виде (универсально для JSON/CSV/Excel)."""
    date_str = str(t.get("date", "")).split("T")[0]
    if "-" in date_str:
        parts = date_str.split("-")
        if len(parts) == 3:
            date_str = f"{parts[2]}.{parts[1]}.{parts[0]}"

    description = t.get("description", "")
    from_sender = _mask_item(t.get("from", "") or "")
    to_receiver = _mask_item(t.get("to", "") or "")
    amount, currency = _get_amount_and_currency(t)

    print(f"{date_str} {description}")
    if from_sender and to_receiver:
        print(f"{from_sender} -> {to_receiver}")
    elif to_receiver:
        print(to_receiver)
    elif from_sender:
        print(from_sender)
    print(f"Сумма: {amount} {currency}\n")


def _normalize_transaction(t: dict) -> dict:
    """Приводит транзакцию из CSV/Excel к формату JSON (operationAmount)."""
    # Если уже JSON-формат — возвращаем как есть
    if isinstance(t.get("operationAmount"), dict):
        return t

    # Иначе собираем operationAmount из полей верхнего уровня
    amount = t.get("amount", t.get("Amount", ""))
    currency_code = t.get("currency_code", t.get("Currency", t.get("currency", "")))
    currency_name = t.get("currency_name", t.get("Валюта", currency_code))

    new_t = dict(t)
    new_t["operationAmount"] = {
        "amount": amount,
        "currency": {"code": currency_code, "name": currency_name},
    }
    return new_t


def main():
    """Основная логика программы."""
    print("Привет! Добро пожаловать в программу работы с банковскими транзакциями.")
    print("Выберите необходимый пункт меню:")
    print("1. Получить информацию о транзакциях из JSON-файла")
    print("2. Получить информацию о транзакциях из CSV-файла")
    print("3. Получить информацию о транзакциях из XLSX-файла")

    choice = input("Пользователь: ")

    if choice == "1":
        print("Для обработки выбран JSON-файл.")
        file_path = "data/operations.json"
        transactions = load_transactions(file_path)
    elif choice == "2":
        print("Для обработки выбран CSV-файл.")
        file_path = "data/transactions.csv"
        transactions = load_transactions_from_csv(file_path)
    elif choice == "3":
        print("Для обработки выбран XLSX-файл.")
        file_path = "data/transactions_excel.xlsx"
        transactions = load_transactions_from_excel(file_path)
    else:
        print("Неверный выбор. Завершение работы.")
        return

    if not transactions:
        print("Не удалось загрузить данные или файл пуст.")
        return

    transactions = [_normalize_transaction(t) for t in transactions]

    # Фильтрация по статусу
    while True:
        print("\nВведите статус, по которому необходимо выполнить фильтрацию.")
        print("Доступные для фильтровки статусы: EXECUTED, CANCELED, PENDING")
        status = input("Пользователь: ").upper()

        if status in ["EXECUTED", "CANCELED", "PENDING"]:
            transactions = filter_by_state(transactions, status)
            print(f'Операции отфильтрованы по статусу "{status}"')
            break
        else:
            print(f'Статус операции "{status}" недоступен.')

    # Сортировка по дате
    print("\nОтсортировать операции по дате? Да/Нет")
    if input("Пользователь: ").lower() == "да":
        print("Отсортировать по возрастанию или по убыванию?")
        sort_order = input("Пользователь: ").lower()
        reverse_sort = True if "убыван" in sort_order else False
        transactions = sort_by_date(transactions, reverse=reverse_sort)

    # Фильтрация по рублям
    print("\nВыводить только рублевые транзакции? Да/Нет")
    if input("Пользователь: ").lower() == "да":
        transactions = [
            t for t in transactions
            if str(t.get("operationAmount", {}).get("currency", {}).get("code", "")).upper() == "RUB"
        ]

    # Поиск по слову в описании
    print("\nОтфильтровать список транзакций по определенному слову в описании? Да/Нет")
    if input("Пользователь: ").lower() == "да":
        search_word = input("Введите слово для поиска: ")
        transactions = process_bank_search(transactions, search_word)

    # Вывод результатов
    print("\nРаспечатываю итоговый список транзакций...\n")

    if not transactions:
        print("Не найдено ни одной транзакции, подходящей под ваши условия фильтрации")
    else:
        print(f"Всего банковских операций в выборке: {len(transactions)}\n")
        for t in transactions:
            print_transaction(t)


if __name__ == "__main__":
    main()
# Final check
