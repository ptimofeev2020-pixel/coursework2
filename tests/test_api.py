"""Тесты API классов."""

from abc import ABC
from unittest.mock import MagicMock, patch

import pytest

from src.api import AeroplanesAPI, BaseAPI


class TestBaseAPI:
    def test_is_abstract(self) -> None:
        assert issubclass(BaseAPI, ABC)

    def test_cannot_instantiate(self) -> None:
        with pytest.raises(TypeError):
            BaseAPI()  # type: ignore[abstract]

    def test_aeroplanesapi_inherits(self) -> None:
        assert issubclass(AeroplanesAPI, BaseAPI)


class TestAeroplanesAPIBbox:
    """Тесты получения bounding box."""

    @patch("src.api.requests.get")
    def test_get_country_bbox_success(self, mock_get: MagicMock) -> None:
        mock_response = MagicMock()
        mock_response.json.return_value = [{"boundingbox": ["36.0", "43.8", "-9.5", "3.3"]}]
        mock_response.raise_for_status.return_value = None
        mock_get.return_value = mock_response

        api = AeroplanesAPI()
        bbox = api.get_country_bbox("Spain")
        assert bbox == [36.0, 43.8, -9.5, 3.3]

    @patch("src.api.requests.get")
    def test_get_country_bbox_not_found(self, mock_get: MagicMock) -> None:
        mock_response = MagicMock()
        mock_response.json.return_value = []
        mock_response.raise_for_status.return_value = None
        mock_get.return_value = mock_response

        api = AeroplanesAPI()
        with pytest.raises(ValueError, match="не найдена"):
            api.get_country_bbox("Nonexistent")

    @patch("src.api.requests.get")
    def test_get_country_bbox_connection_error(self, mock_get: MagicMock) -> None:
        import requests

        mock_get.side_effect = requests.RequestException("timeout")

        api = AeroplanesAPI()
        with pytest.raises(ConnectionError):
            api.get_country_bbox("Spain")


class TestAeroplanesAPIGetAeroplanes:
    """Тесты получения самолётов."""

    @patch("src.api.requests.get")
    def test_get_aeroplanes_success(self, mock_get: MagicMock) -> None:
        mock_bbox_response = MagicMock()
        mock_bbox_response.json.return_value = [{"boundingbox": ["36.0", "43.8", "-9.5", "3.3"]}]
        mock_bbox_response.raise_for_status.return_value = None

        mock_opensky_response = MagicMock()
        mock_opensky_response.json.return_value = {
            "states": [
                ["abc123", "UAL1621 ", "United States", None, None, -3.5, 40.4, 10203.18, False, 268.79,
                 None, None, None, None, None, None, None],
            ]
        }
        mock_opensky_response.raise_for_status.return_value = None

        mock_get.side_effect = [mock_bbox_response, mock_opensky_response]

        api = AeroplanesAPI()
        result = api.get_aeroplanes("Spain")
        assert len(result) == 1
        assert result[0][1] == "UAL1621 "

    @patch("src.api.requests.get")
    def test_get_aeroplanes_no_states(self, mock_get: MagicMock) -> None:
        mock_bbox_response = MagicMock()
        mock_bbox_response.json.return_value = [{"boundingbox": ["36.0", "43.8", "-9.5", "3.3"]}]
        mock_bbox_response.raise_for_status.return_value = None

        mock_opensky_response = MagicMock()
        mock_opensky_response.json.return_value = {"states": None}
        mock_opensky_response.raise_for_status.return_value = None

        mock_get.side_effect = [mock_bbox_response, mock_opensky_response]

        api = AeroplanesAPI()
        result = api.get_aeroplanes("Spain")
        assert result == []

    @patch("src.api.requests.get")
    def test_get_aeroplanes_opensky_error(self, mock_get: MagicMock) -> None:
        import requests

        mock_bbox_response = MagicMock()
        mock_bbox_response.json.return_value = [{"boundingbox": ["36.0", "43.8", "-9.5", "3.3"]}]
        mock_bbox_response.raise_for_status.return_value = None

        mock_get.side_effect = [mock_bbox_response, requests.RequestException("error")]

        api = AeroplanesAPI()
        with pytest.raises(ConnectionError):
            api.get_aeroplanes("Spain")
