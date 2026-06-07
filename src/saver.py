"""Модуль с классами для сохранения информации о самолётах в файлы."""

import json
import os
from abc import ABC, abstractmethod
from typing import Any

from src.aeroplane import Aeroplane


class BaseSaver(ABC):
    """Абстрактный базовый класс для сохранения данных о самолётах."""

    @abstractmethod
    def add_aeroplane(self, aeroplane: Aeroplane) -> None:
        """Добавляет информацию о самолёте в хранилище.

        Args:
            aeroplane: Объект Aeroplane для сохранения.
        """
        pass

    @abstractmethod
    def get_aeroplanes(self, **criteria: Any) -> list[Aeroplane]:
        """Получает список самолётов из хранилища по критериям.

        Args:
            **criteria: Критерии фильтрации.

        Returns:
            Список объектов Aeroplane.
        """
        pass

    @abstractmethod
    def delete_aeroplane(self, aeroplane: Aeroplane) -> None:
        """Удаляет информацию о самолёте из хранилища.

        Args:
            aeroplane: Объект Aeroplane для удаления.
        """
        pass


class JSONSaver(BaseSaver):
    """Класс для сохранения информации о самолётах в JSON-файл."""

    def __init__(self, file_path: str = "data/aeroplanes.json") -> None:
        """Инициализирует JSONSaver.

        Args:
            file_path: Путь до JSON-файла.
        """
        self._file_path = file_path
        self._ensure_file_exists()

    def _ensure_file_exists(self) -> None:
        """Создаёт файл и директорию, если не существуют."""
        directory = os.path.dirname(self._file_path)
        if directory and not os.path.exists(directory):
            os.makedirs(directory, exist_ok=True)
        if not os.path.exists(self._file_path):
            with open(self._file_path, "w", encoding="utf-8") as f:
                json.dump([], f)

    def _read_data(self) -> list[dict[str, Any]]:
        """Читает данные из JSON-файла."""
        try:
            with open(self._file_path, "r", encoding="utf-8") as f:
                data = json.load(f)
            if not isinstance(data, list):
                return []
            return data
        except (json.JSONDecodeError, FileNotFoundError):
            return []

    def _write_data(self, data: list[dict[str, Any]]) -> None:
        """Записывает данные в JSON-файл."""
        with open(self._file_path, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

    def add_aeroplane(self, aeroplane: Aeroplane) -> None:
        """Добавляет самолёт в JSON-файл.

        Args:
            aeroplane: Объект Aeroplane для сохранения.
        """
        data = self._read_data()
        data.append(aeroplane.to_dict())
        self._write_data(data)

    def get_aeroplanes(self, **criteria: Any) -> list[Aeroplane]:
        """Получает самолёты из JSON-файла с фильтрацией по критериям.

        Поддерживаемые критерии: origin_country, callsign.

        Args:
            **criteria: Критерии фильтрации (например, origin_country="Spain").

        Returns:
            Список объектов Aeroplane.
        """
        data = self._read_data()
        aeroplanes = [Aeroplane.from_dict(item) for item in data]

        if "origin_country" in criteria:
            country = criteria["origin_country"].lower()
            aeroplanes = [a for a in aeroplanes if a.origin_country.lower() == country]

        if "callsign" in criteria:
            callsign = criteria["callsign"].lower()
            aeroplanes = [a for a in aeroplanes if callsign in a.callsign.lower()]

        return aeroplanes

    def delete_aeroplane(self, aeroplane: Aeroplane) -> None:
        """Удаляет самолёт из JSON-файла по позывному.

        Args:
            aeroplane: Объект Aeroplane для удаления.
        """
        data = self._read_data()
        data = [item for item in data if item.get("callsign") != aeroplane.callsign]
        self._write_data(data)
