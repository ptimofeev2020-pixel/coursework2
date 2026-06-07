"""Тесты утилит фильтрации, сортировки и отображения."""

import pytest

from src.aeroplane import Aeroplane
from src.utils import (
    filter_aeroplanes,
    get_aeroplanes_by_altitude,
    get_top_aeroplanes,
    print_aeroplanes,
    sort_aeroplanes,
)


@pytest.fixture()
def sample_aeroplanes() -> list[Aeroplane]:
    return [
        Aeroplane("FL1", "Spain", 200.0, 5000.0),
        Aeroplane("FL2", "France", 300.0, 8000.0),
        Aeroplane("FL3", "Spain", 150.0, 3000.0),
        Aeroplane("FL4", "Germany", 250.0, 12000.0),
        Aeroplane("FL5", "United States", 350.0, 10000.0),
    ]


class TestFilterAeroplanes:
    def test_filter_by_country(self, sample_aeroplanes: list[Aeroplane]) -> None:
        result = filter_aeroplanes(sample_aeroplanes, ["Spain"])
        assert len(result) == 2
        assert all(a.origin_country == "Spain" for a in result)

    def test_filter_multiple_countries(self, sample_aeroplanes: list[Aeroplane]) -> None:
        result = filter_aeroplanes(sample_aeroplanes, ["Spain", "France"])
        assert len(result) == 3

    def test_filter_empty_words(self, sample_aeroplanes: list[Aeroplane]) -> None:
        result = filter_aeroplanes(sample_aeroplanes, [])
        assert len(result) == 5

    def test_filter_no_match(self, sample_aeroplanes: list[Aeroplane]) -> None:
        result = filter_aeroplanes(sample_aeroplanes, ["Japan"])
        assert len(result) == 0

    def test_filter_case_insensitive(self, sample_aeroplanes: list[Aeroplane]) -> None:
        result = filter_aeroplanes(sample_aeroplanes, ["spain"])
        assert len(result) == 2


class TestGetAeroplanesByAltitude:
    def test_altitude_range(self, sample_aeroplanes: list[Aeroplane]) -> None:
        result = get_aeroplanes_by_altitude(sample_aeroplanes, "4000 - 9000")
        assert len(result) == 2
        assert all(4000 <= a.altitude <= 9000 for a in result)

    def test_wide_range(self, sample_aeroplanes: list[Aeroplane]) -> None:
        result = get_aeroplanes_by_altitude(sample_aeroplanes, "0 - 15000")
        assert len(result) == 5

    def test_narrow_range(self, sample_aeroplanes: list[Aeroplane]) -> None:
        result = get_aeroplanes_by_altitude(sample_aeroplanes, "4999 - 5001")
        assert len(result) == 1

    def test_invalid_format(self, sample_aeroplanes: list[Aeroplane]) -> None:
        result = get_aeroplanes_by_altitude(sample_aeroplanes, "invalid")
        assert len(result) == 5  # возвращает без фильтрации


class TestSortAeroplanes:
    def test_sort_by_altitude_desc(self, sample_aeroplanes: list[Aeroplane]) -> None:
        result = sort_aeroplanes(sample_aeroplanes)
        assert result[0].altitude == 12000.0
        assert result[-1].altitude == 3000.0

    def test_sort_by_altitude_asc(self, sample_aeroplanes: list[Aeroplane]) -> None:
        result = sort_aeroplanes(sample_aeroplanes, reverse=False)
        assert result[0].altitude == 3000.0

    def test_sort_by_velocity(self, sample_aeroplanes: list[Aeroplane]) -> None:
        result = sort_aeroplanes(sample_aeroplanes, by="velocity")
        assert result[0].velocity == 350.0


class TestGetTopAeroplanes:
    def test_top_3(self, sample_aeroplanes: list[Aeroplane]) -> None:
        sorted_a = sort_aeroplanes(sample_aeroplanes)
        result = get_top_aeroplanes(sorted_a, 3)
        assert len(result) == 3
        assert result[0].altitude == 12000.0

    def test_top_exceeds_list(self, sample_aeroplanes: list[Aeroplane]) -> None:
        result = get_top_aeroplanes(sample_aeroplanes, 100)
        assert len(result) == 5

    def test_top_zero(self, sample_aeroplanes: list[Aeroplane]) -> None:
        result = get_top_aeroplanes(sample_aeroplanes, 0)
        assert len(result) == 0


class TestPrintAeroplanes:
    def test_print_aeroplanes(self, sample_aeroplanes: list[Aeroplane], capsys: pytest.CaptureFixture[str]) -> None:
        print_aeroplanes(sample_aeroplanes[:2])
        captured = capsys.readouterr()
        assert "FL1" in captured.out
        assert "FL2" in captured.out

    def test_print_empty(self, capsys: pytest.CaptureFixture[str]) -> None:
        print_aeroplanes([])
        captured = capsys.readouterr()
        assert "не найдены" in captured.out
