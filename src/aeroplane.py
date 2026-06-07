"""Модуль с классом Aeroplane для работы с информацией о самолётах."""

from typing import Any


class Aeroplane:
    """Класс для работы с информацией о самолёте.

    Attributes:
        callsign: Позывной самолёта.
        origin_country: Страна регистрации.
        __velocity: Скорость полёта (м/с), приватный атрибут.
        __altitude: Высота полёта (м), приватный атрибут.
        icao24: Уникальный ICAO24-идентификатор.
        longitude: Долгота.
        latitude: Широта.
        on_ground: Находится ли на земле.
    """

    def __init__(
        self,
        callsign: str,
        origin_country: str,
        velocity: float,
        altitude: float,
        icao24: str = "",
        longitude: float = 0.0,
        latitude: float = 0.0,
        on_ground: bool = False,
    ) -> None:
        """Инициализирует объект самолёта.

        Args:
            callsign: Позывной.
            origin_country: Страна регистрации.
            velocity: Скорость (м/с).
            altitude: Высота (м).
            icao24: ICAO24-идентификатор.
            longitude: Долгота.
            latitude: Широта.
            on_ground: На земле или в воздухе.
        """
        self.callsign = callsign.strip() if callsign else ""
        self.origin_country = origin_country
        self.__velocity = velocity if velocity is not None else 0.0
        self.__altitude = altitude if altitude is not None else 0.0
        self.icao24 = icao24
        self.longitude = longitude
        self.latitude = latitude
        self.on_ground = on_ground

    @classmethod
    def cast_to_object_list(cls, states: list[list[Any]]) -> list["Aeroplane"]:
        """Преобразует список state vectors в список объектов Aeroplane.

        Формат state vector (OpenSky Network API):
        [0] icao24, [1] callsign, [2] origin_country,
        [5] longitude, [6] latitude, [7] baro_altitude,
        [8] on_ground, [9] velocity

        Args:
            states: Список state vectors из OpenSky API.

        Returns:
            Список объектов Aeroplane.
        """
        aeroplanes = []
        for state in states:
            try:
                aeroplane = cls(
                    callsign=state[1] if state[1] else "",
                    origin_country=state[2] if state[2] else "",
                    velocity=float(state[9]) if state[9] is not None else 0.0,
                    altitude=float(state[7]) if state[7] is not None else 0.0,
                    icao24=state[0] if state[0] else "",
                    longitude=float(state[5]) if state[5] is not None else 0.0,
                    latitude=float(state[6]) if state[6] is not None else 0.0,
                    on_ground=bool(state[8]),
                )
                aeroplanes.append(aeroplane)
            except (IndexError, TypeError, ValueError):
                continue
        return aeroplanes

    @property
    def velocity(self) -> float:
        """Возвращает скорость самолёта (м/с)."""
        return self.__velocity

    @velocity.setter
    def velocity(self, value: float) -> None:
        """Устанавливает скорость с валидацией."""
        if value < 0:
            raise ValueError("Скорость не может быть отрицательной")
        self.__velocity = value

    @property
    def altitude(self) -> float:
        """Возвращает высоту полёта (м)."""
        return self.__altitude

    @altitude.setter
    def altitude(self, value: float) -> None:
        """Устанавливает высоту с валидацией."""
        if value < 0:
            raise ValueError("Высота не может быть отрицательной")
        self.__altitude = value

    def __str__(self) -> str:
        """Строковое представление самолёта."""
        return (
            f"Самолёт {self.callsign} | Страна: {self.origin_country} | "
            f"Скорость: {self.__velocity:.1f} м/с | Высота: {self.__altitude:.1f} м"
        )

    def __repr__(self) -> str:
        """Repr для отладки."""
        return f"Aeroplane('{self.callsign}', '{self.origin_country}', {self.__velocity}, {self.__altitude})"

    def __lt__(self, other: "Aeroplane") -> bool:
        """Сравнение по высоте (меньше)."""
        return self.__altitude < other.__altitude

    def __le__(self, other: "Aeroplane") -> bool:
        """Сравнение по высоте (меньше или равно)."""
        return self.__altitude <= other.__altitude

    def __gt__(self, other: "Aeroplane") -> bool:
        """Сравнение по высоте (больше)."""
        return self.__altitude > other.__altitude

    def __ge__(self, other: "Aeroplane") -> bool:
        """Сравнение по высоте (больше или равно)."""
        return self.__altitude >= other.__altitude

    def __eq__(self, other: object) -> bool:
        """Сравнение по высоте (равно)."""
        if not isinstance(other, Aeroplane):
            return NotImplemented
        return self.__altitude == other.__altitude

    def compare_by_velocity(self, other: "Aeroplane") -> int:
        """Сравнивает два самолёта по скорости.

        Returns:
            1 если self быстрее, -1 если other быстрее, 0 если равны.
        """
        if self.__velocity > other.__velocity:
            return 1
        elif self.__velocity < other.__velocity:
            return -1
        return 0

    def to_dict(self) -> dict[str, Any]:
        """Преобразует объект в словарь для сериализации в JSON."""
        return {
            "callsign": self.callsign,
            "origin_country": self.origin_country,
            "velocity": self.__velocity,
            "altitude": self.__altitude,
            "icao24": self.icao24,
            "longitude": self.longitude,
            "latitude": self.latitude,
            "on_ground": self.on_ground,
        }

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "Aeroplane":
        """Создаёт объект Aeroplane из словаря.

        Args:
            data: Словарь с данными самолёта.

        Returns:
            Объект Aeroplane.
        """
        return cls(
            callsign=data.get("callsign", ""),
            origin_country=data.get("origin_country", ""),
            velocity=data.get("velocity", 0.0),
            altitude=data.get("altitude", 0.0),
            icao24=data.get("icao24", ""),
            longitude=data.get("longitude", 0.0),
            latitude=data.get("latitude", 0.0),
            on_ground=data.get("on_ground", False),
        )
