from unittest.mock import Mock, patch

import pytest

from src.utils.external_api import convert_to_rub


@patch("requests.get")
def test_convert_to_rub_rub(mock_get):
    transaction = {"operationAmount": {"amount": "1000", "currency": {"code": "RUB"}}}
    assert convert_to_rub(transaction) == 1000.0
    mock_get.assert_not_called()


@patch("requests.get")
def test_convert_to_rub_usd(mock_get):
    mock_response = Mock()
    mock_response.json.return_value = {"result": 92500.0}
    mock_response.raise_for_status = Mock()
    mock_get.return_value = mock_response

    transaction = {"operationAmount": {"amount": "1000", "currency": {"code": "USD"}}}
    result = convert_to_rub(transaction)

    assert result == 92500.0
    assert mock_get.call_args.kwargs["params"]["from"] == "USD"


@patch("requests.get")
def test_convert_to_rub_eur(mock_get):
    mock_response = Mock()
    mock_response.json.return_value = {"result": 100500.0}
    mock_response.raise_for_status = Mock()
    mock_get.return_value = mock_response

    transaction = {"operationAmount": {"amount": "1000", "currency": {"code": "EUR"}}}
    assert convert_to_rub(transaction) == 100500.0
