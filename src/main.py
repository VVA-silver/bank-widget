from src.file_readers import load_transactions_from_excel, load_transactions_from_csv
from src.config import TRANSACTION_CSV, TRANSACTION_EXCEL

if __name__ == "__main__":
    transactions = load_transactions_from_excel(TRANSACTION_EXCEL)
    print(transactions)
    transactions = load_transactions_from_csv(TRANSACTION_CSV)
    print(transactions)
