"""Тесты JSONSaver."""

import json
import os
from abc import ABC
from typing import Any

import pytest

from src.aeroplane import Aeroplane
from src.saver import BaseSaver, JSONSaver


class TestBaseSaver:
    def test_is_abstract(self) -> None:
        assert issubclass(BaseSaver, ABC)

    def test_cannot_instantiate(self) -> None:
        with pytest.raises(TypeError):
            BaseSaver()  # type: ignore[abstract]

    def test_jsonsaver_inherits(self) -> None:
        assert issubclass(JSONSaver, BaseSaver)


class TestJSONSaver:
    """Тесты JSONSaver."""

    @pytest.fixture()
    def saver(self, tmp_path: Any) -> JSONSaver:
        path = str(tmp_path / "test_aeroplanes.json")
        return JSONSaver(file_path=path)

    @pytest.fixture()
    def sample_aeroplane(self) -> Aeroplane:
        return Aeroplane("UAL1621", "United States", 268.79, 10203.18, "abc123")

    def test_file_created(self, saver: JSONSaver) -> None:
        """Файл создаётся при инициализации."""
        assert os.path.exists(saver._file_path)

    def test_add_aeroplane(self, saver: JSONSaver, sample_aeroplane: Aeroplane) -> None:
        """Добавление самолёта."""
        saver.add_aeroplane(sample_aeroplane)
        with open(saver._file_path, "r") as f:
            data = json.load(f)
        assert len(data) == 1
        assert data[0]["callsign"] == "UAL1621"

    def test_add_multiple(self, saver: JSONSaver) -> None:
        """Добавление нескольких самолётов."""
        a1 = Aeroplane("FL1", "Spain", 200.0, 5000.0)
        a2 = Aeroplane("FL2", "France", 300.0, 8000.0)
        saver.add_aeroplane(a1)
        saver.add_aeroplane(a2)
        result = saver.get_aeroplanes()
        assert len(result) == 2

    def test_get_aeroplanes(self, saver: JSONSaver, sample_aeroplane: Aeroplane) -> None:
        """Получение всех самолётов."""
        saver.add_aeroplane(sample_aeroplane)
        result = saver.get_aeroplanes()
        assert len(result) == 1
        assert result[0].callsign == "UAL1621"

    def test_get_aeroplanes_by_country(self, saver: JSONSaver) -> None:
        """Фильтрация по стране."""
        saver.add_aeroplane(Aeroplane("FL1", "Spain", 200.0, 5000.0))
        saver.add_aeroplane(Aeroplane("FL2", "France", 300.0, 8000.0))
        result = saver.get_aeroplanes(origin_country="Spain")
        assert len(result) == 1
        assert result[0].origin_country == "Spain"

    def test_delete_aeroplane(self, saver: JSONSaver, sample_aeroplane: Aeroplane) -> None:
        """Удаление самолёта."""
        saver.add_aeroplane(sample_aeroplane)
        saver.delete_aeroplane(sample_aeroplane)
        result = saver.get_aeroplanes()
        assert len(result) == 0

    def test_delete_nonexistent(self, saver: JSONSaver) -> None:
        """Удаление несуществующего самолёта — без ошибки."""
        a = Aeroplane("NONE", "Nowhere", 0.0, 0.0)
        saver.delete_aeroplane(a)
        assert saver.get_aeroplanes() == []

    def test_get_empty(self, saver: JSONSaver) -> None:
        """Пустой файл — пустой список."""
        result = saver.get_aeroplanes()
        assert result == []
