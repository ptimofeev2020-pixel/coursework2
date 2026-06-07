"""Утилиты для фильтрации, сортировки и отображения самолётов."""

from src.aeroplane import Aeroplane


def filter_aeroplanes(aeroplanes: list[Aeroplane], filter_words: list[str]) -> list[Aeroplane]:
    """Фильтрует самолёты по стране регистрации.

    Args:
        aeroplanes: Список самолётов.
        filter_words: Список названий стран для фильтрации.

    Returns:
        Отфильтрованный список самолётов.
    """
    if not filter_words:
        return aeroplanes
    filter_lower = [w.lower() for w in filter_words]
    return [a for a in aeroplanes if a.origin_country.lower() in filter_lower]


def get_aeroplanes_by_altitude(aeroplanes: list[Aeroplane], altitude_range: str) -> list[Aeroplane]:
    """Фильтрует самолёты по диапазону высот.

    Args:
        aeroplanes: Список самолётов.
        altitude_range: Строка вида "1000 - 5000" (в метрах).

    Returns:
        Список самолётов в заданном диапазоне высот.
    """
    try:
        parts = altitude_range.replace(" ", "").split("-")
        min_alt = float(parts[0])
        max_alt = float(parts[1])
    except (ValueError, IndexError):
        print("Некорректный формат диапазона высот. Используйте формат: 1000 - 5000")
        return aeroplanes

    return [a for a in aeroplanes if min_alt <= a.altitude <= max_alt]


def sort_aeroplanes(aeroplanes: list[Aeroplane], by: str = "altitude", reverse: bool = True) -> list[Aeroplane]:
    """Сортирует самолёты по указанному критерию.

    Args:
        aeroplanes: Список самолётов.
        by: Критерий сортировки ("altitude" или "velocity").
        reverse: Если True — по убыванию.

    Returns:
        Отсортированный список самолётов.
    """
    if by == "velocity":
        return sorted(aeroplanes, key=lambda a: a.velocity, reverse=reverse)
    return sorted(aeroplanes, key=lambda a: a.altitude, reverse=reverse)


def get_top_aeroplanes(aeroplanes: list[Aeroplane], top_n: int) -> list[Aeroplane]:
    """Возвращает топ-N самолётов из списка.

    Args:
        aeroplanes: Список самолётов (предполагается отсортированный).
        top_n: Количество самолётов для вывода.

    Returns:
        Список из top_n первых самолётов.
    """
    return aeroplanes[:top_n]


def print_aeroplanes(aeroplanes: list[Aeroplane]) -> None:
    """Выводит список самолётов в консоль.

    Args:
        aeroplanes: Список самолётов для отображения.
    """
    if not aeroplanes:
        print("Самолёты не найдены.")
        return
    for i, aeroplane in enumerate(aeroplanes, 1):
        print(f"{i}. {aeroplane}")
