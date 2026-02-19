"""Тесты для модуля API."""

import pytest
from unittest.mock import Mock, patch, MagicMock

from src.api.api import BaseAPI, AeroplanesAPI


class TestBaseAPI:
    """Тесты для абстрактного класса BaseAPI."""

    def test_cannot_instantiate_base_api(self) -> None:
        """Тест, что BaseAPI нельзя инстанцировать напрямую."""
        with pytest.raises(TypeError):
            BaseAPI()


class TestAeroplanesAPI:
    """Тесты для класса AeroplanesAPI."""

    @pytest.fixture
    def api(self) -> AeroplanesAPI:
        """Фикстура для создания экземпляра API."""
        return AeroplanesAPI()

    def test_init(self, api: AeroplanesAPI) -> None:
        """Тест инициализации."""
        assert api._nominatim_base_url == "https://nominatim.openstreetmap.org"
        assert api._opensky_base_url == "https://opensky-network.org/api"
        assert api._session is None

    @patch('requests.Session')
    def test_connect(self, mock_session_class: MagicMock, api: AeroplanesAPI) -> None:
        """Тест метода _connect."""
        mock_session = MagicMock()
        mock_session.get.return_value = MagicMock(status_code=200)
        mock_session_class.return_value = mock_session

        result = api._connect("https://example.com")

        assert result is mock_session
        mock_session.get.assert_called_once()

    @patch('requests.Session')
    def test_get_country_coordinates(self, mock_session_class: MagicMock, api: AeroplanesAPI) -> None:
        """Тест получения координат страны."""
        mock_session = MagicMock()
        mock_response = MagicMock()
        mock_response.json.return_value = [{
            "boundingbox": ["40.0", "50.0", "-10.0", "5.0"],
            "display_name": "Spain"
        }]
        mock_session.get.return_value = mock_response
        mock_session.headers = {}
        api._session = mock_session

        result = api.get_country_coordinates("Spain")

        assert result["south"] == 40.0
        assert result["north"] == 50.0
        assert result["west"] == -10.0
        assert result["east"] == 5.0

    @patch('requests.Session')
    def test_get_country_coordinates_not_found(self, mock_session_class: MagicMock, api: AeroplanesAPI) -> None:
        """Тест, когда страна не найдена."""
        mock_session = MagicMock()
        mock_response = MagicMock()
        mock_response.json.return_value = []
        mock_session.get.return_value = mock_response
        mock_session.headers = {}
        api._session = mock_session

        with pytest.raises(ValueError):
            api.get_country_coordinates("UnknownCountry")

    @patch('requests.Session')
    def test_get_aeroplanes(self, mock_session_class: MagicMock, api: AeroplanesAPI) -> None:
        """Тест получения самолетов."""
        mock_session = MagicMock()
        mock_response = MagicMock()
        mock_response.json.return_value = {
            "states": [["abc123", "CALL1", "USA", 100.0, 5000.0]]
        }
        mock_session.get.return_value = mock_response
        mock_session.headers = {}
        api._session = mock_session

        with patch.object(api, 'get_country_coordinates', return_value={
            "south": 40.0, "north": 50.0, "west": -10.0, "east": 5.0
        }):
            result = api.get_aeroplanes("Spain")

        assert len(result) == 1
        assert result[0][1] == "CALL1"