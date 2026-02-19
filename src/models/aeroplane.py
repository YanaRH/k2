"""Модель самолета с атрибутами и методами сравнения."""

from __future__ import annotations
from typing import Any, List, Optional


class Aeroplane:
    """Класс для представления информации о самолете."""

    __slots__ = (
        "_callsign",
        "_origin_country",
        "_velocity",
        "_altitude",
        "_longitude",
        "_latitude",
        "_vertical_rate"
    )

    # Аннотации типов для __slots__
    _callsign: str
    _origin_country: str
    _velocity: float
    _altitude: float
    _longitude: Optional[float]
    _latitude: Optional[float]
    _vertical_rate: Optional[float]

    def __init__(
            self,
            callsign: str,
            origin_country: str,
            velocity: float,
            altitude: float,
            longitude: Optional[float] = None,
            latitude: Optional[float] = None,
            vertical_rate: Optional[float] = None
    ) -> None:
        """Инициализация экземпляра самолета."""
        self._validate_callsign(callsign)
        self._validate_country(origin_country)
        self._validate_velocity(velocity)
        self._validate_altitude(altitude)

        self._callsign = callsign.strip()
        self._origin_country = origin_country.strip()
        self._velocity = float(velocity)
        self._altitude = float(altitude)
        self._longitude = longitude
        self._latitude = latitude
        self._vertical_rate = vertical_rate

    # Приватные методы валидации
    def _validate_callsign(self, callsign: Any) -> None:
        """Валидация позывного."""
        if not isinstance(callsign, str):
            raise ValueError("Позывной должен быть строкой")
        if not callsign.strip():
            raise ValueError("Позывной не может быть пустым")