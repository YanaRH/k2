"""Модуль для работы с внешними API (Nominatim, OpenSky)."""

from abc import ABC, abstractmethod
from typing import Any, Dict, List, Optional
import requests


class BaseAPI(ABC):
    """Абстрактный класс для работы с API.

    Этот класс определяет базовый интерфейс для подключения к внешним сервисам
    и получения данных через API.
    """

    def __init__(self) -> None:
        """Инициализация базового API."""
        self._session: Optional[requests.Session] = None

    @abstractmethod
    def _connect(self, base_url: str) -> requests.Session:
        """Приватный метод для подключения к API.

        Args:
            base_url: Базовый URL API.

        Returns:
            Сессия для выполнения запросов.

        Raises:
            requests.RequestException: При ошибке подключения.
        """
        pass

    @abstractmethod
    def get_data(self, endpoint: str, params: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        """Абстрактный метод для получения данных от API.

        Args:
            endpoint: Эндпоинт API.
            params: Параметры запроса.

        Returns:
            Данные от API в виде словаря.
        """
        pass


class AeroplanesAPI(BaseAPI):
    """Класс для работы с API OpenSky Network и Nominatim.

    Наследуется от BaseAPI и реализует методы для получения
    географических координат стран и информации о самолетах.
    """

    def __init__(self) -> None:
        """Инициализация API для работы с самолетами."""
        super().__init__()
        self._nominatim_base_url = "https://nominatim.openstreetmap.org"
        self._opensky_base_url = "https://opensky-network.org/api"

    def _connect(self, base_url: str) -> requests.Session:
        """Подключение к API.

        Args:
            base_url: Базовый URL для подключения.

        Returns:
            Настроенная сессия для запросов.
        """
        if self._session is None:
            self._session = requests.Session()
            self._session.headers.update({
                "User-Agent": "AircraftProject/1.0"
            })

        # Проверка доступности API
        try:
            response = self._session.get(base_url, timeout=5)
            response.raise_for_status()
        except requests.RequestException as e:
            raise ConnectionError(f"Не удалось подключиться к {base_url}: {e}")

        return self._session

    def get_country_coordinates(self, country_name: str) -> Dict[str, float]:
        """Получение координат страны через Nominatim API.

        Args:
            country_name: Название страны.

        Returns:
            Словарь с координатами boundingbox.

        Raises:
            ValueError: Если страна не найдена.
        """
        self._connect(self._nominatim_base_url)

        params = {
            "q": country_name,
            "format": "json",
            "limit": 1
        }

        response = self._session.get(
            f"{self._nominatim_base_url}/search",
            params=params
        )
        response.raise_for_status()

        data = response.json()

        if not data:
            raise ValueError(f"Страна '{country_name}' не найдена")

        country_data = data[0]
        bounding_box = country_data.get("boundingbox", [])

        return {
            "south": float(bounding_box[0]),
            "north": float(bounding_box[1]),
            "west": float(bounding_box[2]),
            "east": float(bounding_box[3]),
            "display_name": country_data.get("display_name", "")
        }

    def get_aeroplanes(
            self,
            country_name: str,
            lamin: Optional[float] = None,
            lomin: Optional[float] = None,
            lamax: Optional[float] = None,
            lomax: Optional[float] = None
    ) -> List[Dict[str, Any]]:
        """Получение информации о самолетах через OpenSky API.

        Args:
            country_name: Название страны для получения координат.
            lamin: Минимальная широта.
            lomin: Минимальная долгота.
            lamax: Максимальная широта.
            lomax: Максимальная долгота.

        Returns:
            Список словарей с данными о самолетах.
        """
        # Если координаты не переданы, получаем их из Nominatim
        if all(v is None for v in [lamin, lomin, lamax, lomax]):
            coords = self.get_country_coordinates(country_name)
            lamin = coords["south"]
            lomin = coords["west"]
            lamax = coords["north"]
            lomax = coords["east"]

        self._connect(self._opensky_base_url)

        params = {
            " lamin": lamin,
            "lomin": lomin,
            "lamax": lamax,
            "lomax": lomax
        }

        response = self._session.get(
            f"{self._opensky_base_url}/states/all",
            params=params
        )
        response.raise_for_status()

        data = response.json()
        return data.get("states", [])

    def get_data(self, endpoint: str, params: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        """Получение данных от API (реализация абстрактного метода).

        Args:
            endpoint: Эндпоинт API.
            params: Параметры запроса.

        Returns:
            Данные от API.
        """
        base_url = self._opensky_base_url if "opensky" in endpoint else self._nominatim_base_url
        self._connect(base_url)

        response = self._session.get(f"{base_url}{endpoint}", params=params)
        response.raise_for_status()

        return response.json()