"""Модель самолета с атрибутами и методами сравнения."""

from __future__ import annotations
from typing import Any, List, Optional


class Aeroplane:
    """Класс для представления информации о самолете."""

    __slots__ = [
        "_callsign",
        "_origin_country",
        "_velocity",
        "_altitude",
        "_longitude",
        "_latitude",
        "_vertical_rate"
    ]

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
        if not isinstance(callsign, str):
            raise ValueError("Позывной должен быть строкой")
        if not callsign.strip():
            raise ValueError("Позывной не может быть пустым")

    def _validate_country(self, country: Any) -> None:
        if not isinstance(country, str):
            raise ValueError("Страна должна быть строкой")
        if not country.strip():
            raise ValueError("Страна не может быть пустой")

    def _validate_velocity(self, velocity: Any) -> None:
        if velocity is None:
            return
        if not isinstance(velocity, (int, float)):
            raise ValueError("Скорость должна быть числом")
        if velocity < 0:
            raise ValueError("Скорость не может быть отрицательной")

    def _validate_altitude(self, altitude: Any) -> None:
        if altitude is None:
            return
        if not isinstance(altitude, (int, float)):
            raise ValueError("Высота должна быть числом")
        if altitude < 0:
            raise ValueError("Высота не может быть отрицательной")

    # Свойства
    @property
    def callsign(self) -> str:
        return self._callsign

    @property
    def origin_country(self) -> str:
        return self._origin_country

    @property
    def velocity(self) -> float:
        return self._velocity

    @property
    def altitude(self) -> float:
        return self._altitude

    @property
    def longitude(self) -> Optional[float]:
        return self._longitude

    @property
    def latitude(self) -> Optional[float]:
        return self._latitude

    @property
    def vertical_rate(self) -> Optional[float]:
        return self._vertical_rate

    # Магические методы сравнения по высоте
    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Aeroplane):
            return NotImplemented
        return self._altitude == other._altitude and self._velocity == other._velocity

    def __lt__(self, other: Aeroplane) -> bool:
        if not isinstance(other, Aeroplane):
            return NotImplemented
        return self._altitude < other._altitude

    def __le__(self, other: Aeroplane) -> bool:
        if not isinstance(other, Aeroplane):
            return NotImplemented
        return self._altitude <= other._altitude

    def __gt__(self, other: Aeroplane) -> bool:
        if not isinstance(other, Aeroplane):
            return NotImplemented
        return self._altitude > other._altitude

    def __ge__(self, other: Aeroplane) -> bool:
        if not isinstance(other, Aeroplane):
            return NotImplemented
        return self._altitude >= other._altitude

    def __repr__(self) -> str:
        return f"Aeroplane(callsign='{self._callsign}', origin_country='{self._origin_country}', velocity={self._velocity}, altitude={self._altitude})"

    def __str__(self) -> str:
        return f"✈️ {self._callsign} | {self._origin_country} | Скорость: {self._velocity:.2f} м/с | Высота: {self._altitude:.0f} м"

    def to_dict(self) -> dict:
        return {
            "callsign": self._callsign,
            "origin_country": self._origin_country,
            "velocity": self._velocity,
            "altitude": self._altitude,
            "longitude": self._longitude,
            "latitude": self._latitude,
            "vertical_rate": self._vertical_rate
        }

    @staticmethod
    def from_list(data: list) -> Optional[Aeroplane]:
        if not data or len(data) < 10:
            return None

        callsign = data[1] or "Unknown"
        if not callsign or callsign.strip() == "":
            return None

        try:
            return Aeroplane(
                callsign=callsign,
                origin_country=data[2] or "Unknown",
                velocity=data[3] if data[3] is not None else 0.0,
                altitude=data[4] if data[4] is not None else 0.0,
                longitude=data[5],
                latitude=data[6],
                vertical_rate=data[7]
            )
        except (ValueError, TypeError):
            return None

    @staticmethod
    def cast_to_object_list(data: List[list]) -> List[Aeroplane]:
        return [aeroplane for item in data if (aeroplane := Aeroplane.from_list(item)) is not None]