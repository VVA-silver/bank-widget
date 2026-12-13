from src.file_readers import load_transactions_from_csv, load_transactions_from_excel
from src.processing import process_bank_search
from src.utils.utils import load_transactions


def filter_by_status(transactions: list[dict], status: str) -> list[dict]:
    """Фильтрует транзакции по статусу (регистронезависимо)."""
    return [t for t in transactions if t.get("state", "").upper() == status.upper()]


def sort_by_date(transactions: list[dict], reverse: bool = False) -> list[dict]:
    """Сортирует транзакции по дате."""
    # В JSON дата обычно в формате "2019-08-08T14:19:11.000000"
    # Сортируем по строке (ISO формат позволяет это делать)
    return sorted(transactions, key=lambda x: x.get("date", ""), reverse=reverse)


def filter_rub_only(transactions: list[dict]) -> list[dict]:
    """Оставляет только рублевые транзакции."""
    result = []
    for t in transactions:
        # В JSON валюта может лежать в operationAmount
        currency = t.get("operationAmount", {}).get("currency", {}).get("code")
        if currency == "RUB":
            result.append(t)
    return result


def print_transaction(t: dict) -> None:
    """Выводит транзакцию в читаемом виде."""
    date_str = t.get("date", "").split("T")[0]
    # Преобразуем дату из YYYY-MM-DD в DD.MM.YYYY
    if "-" in date_str:
        parts = date_str.split("-")
        if len(parts) == 3:
            date_str = f"{parts[2]}.{parts[1]}.{parts[0]}"

    description = t.get("description", "")

    # Получаем маску карты/счета
    from_sender = t.get("from", "")
    to_receiver = t.get("to", "")

    # Сумма
    amount_data = t.get("operationAmount", {})
    amount = amount_data.get("amount", 0)
    currency = amount_data.get("currency", {}).get("name", "")

    # Вывод
    print(f"{date_str} {description}")
    if from_sender and to_receiver:
        print(f"{from_sender} -> {to_receiver}")
    elif to_receiver:
        print(to_receiver)
    print(f"Сумма: {amount} {currency}\n")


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

    # Фильтрация по статусу
    while True:
        print("\nВведите статус, по которому необходимо выполнить фильтрацию.")
        print("Доступные для фильтровки статусы: EXECUTED, CANCELED, PENDING")
        status = input("Пользователь: ").upper()

        if status in ["EXECUTED", "CANCELED", "PENDING"]:
            transactions = filter_by_status(transactions, status)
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
        transactions = filter_rub_only(transactions)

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
