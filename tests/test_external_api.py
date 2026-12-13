import os
from unittest.mock import Mock, patch

from src.utils.external_api import convert_to_rub


@patch("requests.get")
@patch.dict(os.environ, {"APILAYER_API_KEY": "test_api_key"})
def test_convert_to_rub_usd(mock_get):
    """Тест конвертации USD (с подменой ключа API)."""
    mock_response = Mock()
    mock_response.json.return_value = {"result": 92500.0}
    mock_response.raise_for_status = Mock()
    mock_get.return_value = mock_response

    transaction = {"operationAmount": {"amount": "1000", "currency": {"code": "USD"}}}
    result = convert_to_rub(transaction)

    assert result == 92500.0
    mock_get.assert_called_once()


@patch("requests.get")
@patch.dict(os.environ, {"APILAYER_API_KEY": "test_api_key"})
def test_convert_to_rub_eur(mock_get):
    """Тест конвертации EUR (с подменой ключа API)."""
    mock_response = Mock()
    mock_response.json.return_value = {"result": 100500.0}
    mock_response.raise_for_status = Mock()
    mock_get.return_value = mock_response

    transaction = {"operationAmount": {"amount": "1000", "currency": {"code": "EUR"}}}
    result = convert_to_rub(transaction)

    assert result == 100500.0
