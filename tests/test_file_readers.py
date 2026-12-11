import os
from unittest.mock import patch

import pandas as pd

from src.file_readers import (
    load_transactions_from_csv,
    load_transactions_from_excel,
)


# --- ТЕСТЫ ДЛЯ CSV ---

@patch("src.file_readers.pd.read_csv")
@patch("src.file_readers.os.path.exists")
def test_load_transactions_from_csv_success(mock_exists, mock_read_csv):
    """Тест успешного чтения CSV."""
    # Говорим моку, что файл существует
    mock_exists.return_value = True

    # Создаем фейковый DataFrame
    fake_df = pd.DataFrame([{"id": 1, "amount": 100}, {"id": 2, "amount": 200}])
    mock_read_csv.return_value = fake_df

    result = load_transactions_from_csv("fake_path.csv")

    assert len(result) == 2
    assert result[0]["id"] == 1
    mock_read_csv.assert_called_once_with("fake_path.csv", sep=';')


@patch("src.file_readers.os.path.exists")
def test_load_transactions_from_csv_not_found(mock_exists):
    """Тест, когда файл CSV не найден."""
    mock_exists.return_value = False

    result = load_transactions_from_csv("missing.csv")
    assert result == []


@patch("src.file_readers.pd.read_csv")
@patch("src.file_readers.os.path.exists")
def test_load_transactions_from_csv_error(mock_exists, mock_read_csv):
    """Тест, когда при чтении CSV возникает ошибка."""
    mock_exists.return_value = True
    # Имитируем ошибку чтения
    mock_read_csv.side_effect = Exception("Ошибка парсинга")

    result = load_transactions_from_csv("corrupted.csv")
    assert result == []


# --- ТЕСТЫ ДЛЯ EXCEL ---

@patch("src.file_readers.pd.read_excel")
@patch("src.file_readers.os.path.exists")
def test_load_transactions_from_excel_success(mock_exists, mock_read_excel):
    """Тест успешного чтения Excel."""
    mock_exists.return_value = True

    fake_df = pd.DataFrame([{"id": 1, "amount": 100}])
    mock_read_excel.return_value = fake_df

    result = load_transactions_from_excel("fake_path.xlsx")

    assert len(result) == 1
    assert result[0]["amount"] == 100
    mock_read_excel.assert_called_once_with("fake_path.xlsx")


@patch("src.file_readers.os.path.exists")
def test_load_transactions_from_excel_not_found(mock_exists):
    """Тест, когда файл Excel не найден."""
    mock_exists.return_value = False

    result = load_transactions_from_excel("missing.xlsx")
    assert result == []


@patch("src.file_readers.pd.read_excel")
@patch("src.file_readers.os.path.exists")
def test_load_transactions_from_excel_error(mock_exists, mock_read_excel):
    """Тест, когда при чтении Excel возникает ошибка."""
    mock_exists.return_value = True
    mock_read_excel.side_effect = Exception("Ошибка формата")

    result = load_transactions_from_excel("corrupted.xlsx")
    assert result == []
