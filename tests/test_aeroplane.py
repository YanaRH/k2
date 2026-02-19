"""Тесты для класса Aeroplane."""

import pytest

from src.models import Aeroplane


class TestAeroplane:
    """Тесты для класса Aeroplane."""

    @pytest.fixture
    def valid_aeroplane(self):
        """Фикстура для создания валидного самолета."""
        return Aeroplane(
            callsign="UAL1621",
            origin_country="United States",
            velocity=268.79,
            altitude=10203.18
        )

    def test_init(self, valid_aeroplane):
        """Тест инициализации."""
        assert valid_aeroplane.callsign == "UAL1621"
        assert valid_aeroplane.origin_country == "United States"
        assert valid_aeroplane.velocity == 268.79
        assert valid_aeroplane.altitude == 10203.18

    def test_init_with_optional_params(self):
        """Тест инициализации с дополнительными параметрами."""
        aero = Aeroplane(
            callsign="UAL1621",
            origin_country="United States",
            velocity=268.79,
            altitude=10203.18,
            longitude=10.5,
            latitude=20.3,
            vertical_rate=5.0
        )

        assert aero.longitude == 10.5
        assert aero.latitude == 20.3
        assert aero.vertical_rate == 5.0

    def test_validate_callsign_empty(self):
        """Тест валидации пустого позывного."""
        with pytest.raises(ValueError):
            Aeroplane("", "USA", 100.0, 1000.0)

    def test_validate_callsign_not_string(self):
        """Тест валидации нестрокового позывного."""
        with pytest.raises(ValueError):
            Aeroplane(123, "USA", 100.0, 1000.0)

    def test_validate_country_empty(self):
        """Тест валидации пустой страны."""
        with pytest.raises(ValueError):
            Aeroplane("CALL", "", 100.0, 1000.0)

    def test_validate_velocity_negative(self):
        """Тест валидации отрицательной скорости."""
        with pytest.raises(ValueError):
            Aeroplane("CALL", "USA", -10.0, 1000.0)

    def test_validate_altitude_negative(self):
        """Тест валидации отрицательной высоты."""
        with pytest.raises(ValueError):
            Aeroplane("CALL", "USA", 100.0, -100.0)

    def test_comparison_by_altitude(self, valid_aeroplane):
        """Тест сравнения по высоте."""
        aero2 = Aeroplane("CALL2", "USA", 200.0, 5000.0)

        assert valid_aeroplane > aero2
        assert valid_aeroplane >= aero2
        assert aero2 < valid_aeroplane
        assert aero2 <= valid_aeroplane