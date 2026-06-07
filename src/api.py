"""Модуль для работы с внешними API (nominatim и opensky-network)."""

from abc import ABC, abstractmethod
from typing import Any

import requests


class BaseAPI(ABC):
    """Абстрактный базовый класс для работы с API сервисов."""

    @abstractmethod
    def get_country_bbox(self, country: str) -> list[float]:
        """Получает географические координаты (bounding box) страны.

        Args:
            country: Название страны на английском.

        Returns:
            Список [south_lat, north_lat, west_lon, east_lon].
        """
        pass

    @abstractmethod
    def get_aeroplanes(self, country: str) -> list[list[Any]]:
        """Получает информацию о самолётах в воздушном пространстве страны.

        Args:
            country: Название страны на английском.

        Returns:
            Список состояний самолётов (state vectors).
        """
        pass


class AeroplanesAPI(BaseAPI):
    """Класс для работы с API nominatim.openstreetmap.org и opensky-network.org."""

    NOMINATIM_URL = "https://nominatim.openstreetmap.org/search"
    OPENSKY_URL = "https://opensky-network.org/api/states/all"

    def get_country_bbox(self, country: str) -> list[float]:
        """Получает bounding box страны через Nominatim API.

        Args:
            country: Название страны (например, 'Spain').

        Returns:
            Список [south_lat, north_lat, west_lon, east_lon].

        Raises:
            ValueError: Если страна не найдена.
            ConnectionError: Если не удалось подключиться к API.
        """
        try:
            response = requests.get(
                self.NOMINATIM_URL,
                params={"q": country, "format": "json", "limit": "1"},
                headers={"User-Agent": "AeroplanesApp/1.0"},
                timeout=10,
            )
            response.raise_for_status()
        except requests.RequestException as e:
            raise ConnectionError(f"Ошибка подключения к Nominatim API: {e}")

        data = response.json()
        if not data:
            raise ValueError(f"Страна '{country}' не найдена")

        bbox = data[0].get("boundingbox", [])
        return [float(x) for x in bbox]

    def get_aeroplanes(self, country: str) -> list[list[Any]]:
        """Получает список самолётов в воздушном пространстве страны.

        Сначала получает bounding box страны через Nominatim,
        затем запрашивает самолёты через OpenSky Network API.

        Args:
            country: Название страны (например, 'Spain').

        Returns:
            Список state vectors самолётов.

        Raises:
            ConnectionError: Если не удалось подключиться к API.
        """
        bbox = self.get_country_bbox(country)
        south_lat, north_lat, west_lon, east_lon = bbox

        try:
            response = requests.get(
                self.OPENSKY_URL,
                params={
                    "lamin": str(south_lat),
                    "lamax": str(north_lat),
                    "lomin": str(west_lon),
                    "lomax": str(east_lon),
                },
                timeout=15,
            )
            response.raise_for_status()
        except requests.RequestException as e:
            raise ConnectionError(f"Ошибка подключения к OpenSky API: {e}")

        data = response.json()
        states: list[list[Any]] = data.get("states", [])
        if states is None:
            return []
        return states
