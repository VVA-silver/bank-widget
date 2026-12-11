from pathlib import Path

CURRENT_FILE = Path(__file__).resolve()
ROOT_DIR = CURRENT_FILE.parent.parent

TRANSACTION_CSV = str(ROOT_DIR / "data" / "transactions.csv")
TRANSACTION_EXCEL = str(ROOT_DIR / "data" / "transactions_excel.xlsx")




