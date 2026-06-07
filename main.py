"""Главный модуль — взаимодействие с пользователем."""

from src.aeroplane import Aeroplane
from src.api import AeroplanesAPI
from src.saver import JSONSaver
from src.utils import (
    filter_aeroplanes,
    get_aeroplanes_by_altitude,
    get_top_aeroplanes,
    print_aeroplanes,
    sort_aeroplanes,
)


def _fetch_aeroplanes(api: AeroplanesAPI, country: str) -> list[Aeroplane]:
    """Получает и преобразует самолёты по стране."""
    raw_data = api.get_aeroplanes(country)
    return Aeroplane.cast_to_object_list(raw_data)


def _action_get_by_country(api: AeroplanesAPI, saver: JSONSaver) -> None:
    """Получить самолёты по стране и при желании сохранить."""
    country = input("Введите название страны: ")
    try:
        print(f"Запрос данных для страны '{country}'...")
        aeroplanes = _fetch_aeroplanes(api, country)
        print(f"Найдено самолётов: {len(aeroplanes)}")
        print_aeroplanes(aeroplanes[:20])

        save = input("\nСохранить результаты в файл? (y/n): ").strip().lower()
        if save == "y":
            for a in aeroplanes:
                saver.add_aeroplane(a)
            print(f"Сохранено {len(aeroplanes)} самолётов.")
    except (ValueError, ConnectionError) as e:
        print(f"Ошибка: {e}")


def _action_top_n(api: AeroplanesAPI) -> None:
    """Получить топ-N самолётов по высоте."""
    country = input("Введите название страны: ")
    top_n = int(input("Введите количество самолетов для вывода в топ N: "))
    try:
        aeroplanes = _fetch_aeroplanes(api, country)
        sorted_aeroplanes = sort_aeroplanes(aeroplanes)
        top = get_top_aeroplanes(sorted_aeroplanes, top_n)
        print(f"\nТоп-{top_n} самолётов по высоте:")
        print_aeroplanes(top)
    except (ValueError, ConnectionError) as e:
        print(f"Ошибка: {e}")


def _action_filter_by_country(api: AeroplanesAPI) -> None:
    """Фильтрация по стране регистрации."""
    country = input("Введите название страны: ")
    filter_words = input("Введите названия стран для фильтрации по стране регистрации: ").split()
    try:
        aeroplanes = _fetch_aeroplanes(api, country)
        filtered = filter_aeroplanes(aeroplanes, filter_words)
        sorted_filtered = sort_aeroplanes(filtered)
        print(f"\nНайдено {len(sorted_filtered)} самолётов:")
        print_aeroplanes(sorted_filtered)
    except (ValueError, ConnectionError) as e:
        print(f"Ошибка: {e}")


def _action_filter_by_altitude(api: AeroplanesAPI) -> None:
    """Фильтрация по диапазону высот."""
    country = input("Введите название страны: ")
    altitude_range = input("Введите диапазон высот полета (например, 1000 - 5000): ")
    try:
        aeroplanes = _fetch_aeroplanes(api, country)
        ranged = get_aeroplanes_by_altitude(aeroplanes, altitude_range)
        sorted_ranged = sort_aeroplanes(ranged)
        print(f"\nНайдено {len(sorted_ranged)} самолётов в диапазоне высот:")
        print_aeroplanes(sorted_ranged)
    except (ValueError, ConnectionError) as e:
        print(f"Ошибка: {e}")


def user_interaction() -> None:
    """Функция для взаимодействия с пользователем через консоль."""
    api = AeroplanesAPI()
    json_saver = JSONSaver()

    while True:
        print("\n--- Информация о самолётах ---")
        print("1. Получить самолёты по стране")
        print("2. Показать топ-N самолётов по высоте")
        print("3. Фильтрация по стране регистрации")
        print("4. Фильтрация по диапазону высот")
        print("5. Показать сохранённые самолёты")
        print("0. Выход")

        choice = input("\nВыберите действие: ").strip()

        if choice == "1":
            _action_get_by_country(api, json_saver)
        elif choice == "2":
            _action_top_n(api)
        elif choice == "3":
            _action_filter_by_country(api)
        elif choice == "4":
            _action_filter_by_altitude(api)
        elif choice == "5":
            saved = json_saver.get_aeroplanes()
            print(f"\nСохранённых самолётов: {len(saved)}")
            print_aeroplanes(saved[:20])
        elif choice == "0":
            print("До свидания!")
            break
        else:
            print("Неверный выбор. Попробуйте снова.")


if __name__ == "__main__":
    user_interaction()
