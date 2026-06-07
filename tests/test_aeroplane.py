"""Тесты класса Aeroplane."""

import pytest

from src.aeroplane import Aeroplane


class TestAeroplaneInit:
    """Тесты инициализации."""

    def test_basic_init(self) -> None:
        a = Aeroplane("UAL1621", "United States", 268.79, 10203.18)
        assert a.callsign == "UAL1621"
        assert a.origin_country == "United States"
        assert a.velocity == 268.79
        assert a.altitude == 10203.18

    def test_full_init(self) -> None:
        a = Aeroplane("SWR123", "Switzerland", 200.0, 9000.0, "abc123", 8.5, 47.3, False)
        assert a.icao24 == "abc123"
        assert a.longitude == 8.5
        assert a.latitude == 47.3
        assert a.on_ground is False

    def test_callsign_strip(self) -> None:
        a = Aeroplane("  UAL  ", "US", 100.0, 5000.0)
        assert a.callsign == "UAL"

    def test_none_velocity_defaults_zero(self) -> None:
        a = Aeroplane("X", "US", None, 5000.0)  # type: ignore[arg-type]
        assert a.velocity == 0.0

    def test_none_altitude_defaults_zero(self) -> None:
        a = Aeroplane("X", "US", 100.0, None)  # type: ignore[arg-type]
        assert a.altitude == 0.0


class TestAeroplaneProperties:
    """Тесты приватности и свойств."""

    def test_velocity_getter(self) -> None:
        a = Aeroplane("X", "US", 250.0, 5000.0)
        assert a.velocity == 250.0

    def test_velocity_setter(self) -> None:
        a = Aeroplane("X", "US", 250.0, 5000.0)
        a.velocity = 300.0
        assert a.velocity == 300.0

    def test_velocity_negative_raises(self) -> None:
        a = Aeroplane("X", "US", 250.0, 5000.0)
        with pytest.raises(ValueError):
            a.velocity = -10.0

    def test_altitude_getter(self) -> None:
        a = Aeroplane("X", "US", 250.0, 5000.0)
        assert a.altitude == 5000.0

    def test_altitude_setter(self) -> None:
        a = Aeroplane("X", "US", 250.0, 5000.0)
        a.altitude = 8000.0
        assert a.altitude == 8000.0

    def test_altitude_negative_raises(self) -> None:
        a = Aeroplane("X", "US", 250.0, 5000.0)
        with pytest.raises(ValueError):
            a.altitude = -100.0

    def test_velocity_is_private(self) -> None:
        a = Aeroplane("X", "US", 250.0, 5000.0)
        with pytest.raises(AttributeError):
            _ = a.__velocity  # type: ignore[attr-defined]

    def test_altitude_is_private(self) -> None:
        a = Aeroplane("X", "US", 250.0, 5000.0)
        with pytest.raises(AttributeError):
            _ = a.__altitude  # type: ignore[attr-defined]


class TestAeroplaneComparison:
    """Тесты сравнения по высоте."""

    def test_lt(self) -> None:
        a = Aeroplane("A", "US", 100.0, 5000.0)
        b = Aeroplane("B", "US", 100.0, 10000.0)
        assert a < b

    def test_gt(self) -> None:
        a = Aeroplane("A", "US", 100.0, 10000.0)
        b = Aeroplane("B", "US", 100.0, 5000.0)
        assert a > b

    def test_eq(self) -> None:
        a = Aeroplane("A", "US", 100.0, 5000.0)
        b = Aeroplane("B", "US", 200.0, 5000.0)
        assert a == b

    def test_le(self) -> None:
        a = Aeroplane("A", "US", 100.0, 5000.0)
        b = Aeroplane("B", "US", 100.0, 5000.0)
        assert a <= b

    def test_ge(self) -> None:
        a = Aeroplane("A", "US", 100.0, 10000.0)
        b = Aeroplane("B", "US", 100.0, 5000.0)
        assert a >= b

    def test_compare_by_velocity(self) -> None:
        a = Aeroplane("A", "US", 300.0, 5000.0)
        b = Aeroplane("B", "US", 200.0, 5000.0)
        assert a.compare_by_velocity(b) == 1
        assert b.compare_by_velocity(a) == -1

    def test_compare_by_velocity_equal(self) -> None:
        a = Aeroplane("A", "US", 250.0, 5000.0)
        b = Aeroplane("B", "US", 250.0, 5000.0)
        assert a.compare_by_velocity(b) == 0


class TestAeroplaneStr:
    """Тесты строкового представления."""

    def test_str(self) -> None:
        a = Aeroplane("UAL1621", "United States", 268.79, 10203.18)
        result = str(a)
        assert "UAL1621" in result
        assert "United States" in result
        assert "268.8" in result
        assert "10203.2" in result

    def test_repr(self) -> None:
        a = Aeroplane("UAL1621", "United States", 268.79, 10203.18)
        result = repr(a)
        assert "Aeroplane(" in result
        assert "UAL1621" in result


class TestCastToObjectList:
    """Тесты преобразования state vectors в список объектов."""

    def test_basic_cast(self) -> None:
        states = [
            ["abc123", "UAL1621 ", "United States", None, None, -73.78, 40.64, 10203.18, False, 268.79,
             None, None, None, None, None, None, None],
        ]
        result = Aeroplane.cast_to_object_list(states)
        assert len(result) == 1
        assert result[0].callsign == "UAL1621"
        assert result[0].origin_country == "United States"
        assert result[0].velocity == 268.79
        assert result[0].altitude == 10203.18

    def test_cast_multiple(self) -> None:
        states = [
            ["a1", "FL1 ", "Spain", None, None, 1.0, 41.0, 5000.0, False, 200.0,
             None, None, None, None, None, None, None],
            ["a2", "FL2 ", "France", None, None, 2.0, 48.0, 8000.0, False, 300.0,
             None, None, None, None, None, None, None],
        ]
        result = Aeroplane.cast_to_object_list(states)
        assert len(result) == 2

    def test_cast_with_none_values(self) -> None:
        states = [
            ["a1", None, "Spain", None, None, None, None, None, False, None,
             None, None, None, None, None, None, None],
        ]
        result = Aeroplane.cast_to_object_list(states)
        assert len(result) == 1
        assert result[0].callsign == ""
        assert result[0].velocity == 0.0
        assert result[0].altitude == 0.0

    def test_cast_invalid_skipped(self) -> None:
        states = [
            ["too", "short"],
        ]
        result = Aeroplane.cast_to_object_list(states)
        assert len(result) == 0

    def test_empty_states(self) -> None:
        result = Aeroplane.cast_to_object_list([])
        assert result == []


class TestAeroplaneDict:
    """Тесты сериализации/десериализации."""

    def test_to_dict(self) -> None:
        a = Aeroplane("UAL1621", "United States", 268.79, 10203.18)
        d = a.to_dict()
        assert d["callsign"] == "UAL1621"
        assert d["velocity"] == 268.79
        assert d["altitude"] == 10203.18

    def test_from_dict(self) -> None:
        d = {"callsign": "UAL1621", "origin_country": "United States", "velocity": 268.79, "altitude": 10203.18}
        a = Aeroplane.from_dict(d)
        assert a.callsign == "UAL1621"
        assert a.velocity == 268.79

    def test_roundtrip(self) -> None:
        a = Aeroplane("UAL1621", "United States", 268.79, 10203.18, "abc123", -73.78, 40.64, False)
        d = a.to_dict()
        b = Aeroplane.from_dict(d)
        assert a.callsign == b.callsign
        assert a.velocity == b.velocity
        assert a.altitude == b.altitude
        assert a.icao24 == b.icao24
