from unittest.mock import mock_open, patch

from src.utils.utils import load_transactions


@patch("builtins.open", new_callable=mock_open, read_data='[{"id": 1}]')
def test_load_transactions_success(mock_file):
    result = load_transactions("data/operations.json")
    assert result == [{"id": 1}]
    mock_file.assert_called_once_with("data/operations.json", encoding="utf-8")


@patch("builtins.open", side_effect=FileNotFoundError)
def test_load_transactions_file_not_found(mock_file):
    assert load_transactions("missing.json") == []


@patch("builtins.open", new_callable=mock_open, read_data='{"key": "value"}')
def test_load_transactions_not_a_list(mock_file):
    assert load_transactions("data/operations.json") == []


@patch("builtins.open", new_callable=mock_open, read_data='')
def test_load_transactions_empty_file(mock_file):
    assert load_transactions("data/operations.json") == []
