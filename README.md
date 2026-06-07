# Курсовая работа: Сбор данных о самолётах

Программа собирает данные о самолётах в воздушном пространстве выбранных стран
через API nominatim.openstreetmap.org и opensky-network.org.

## Структура проекта

```
project_folder
├── data/                     # Сохранённые данные (JSON)
├── src/
│   ├── __init__.py
│   ├── api.py                # BaseAPI (ABC) + AeroplanesAPI
│   ├── aeroplane.py          # Класс Aeroplane (инкапсуляция, сравнение)
│   ├── saver.py              # BaseSaver (ABC) + JSONSaver
│   └── utils.py              # Фильтрация, сортировка, топ-N
├── tests/
│   ├── __init__.py
│   ├── test_aeroplane.py
│   ├── test_api.py
│   ├── test_saver.py
│   └── test_utils.py
├── main.py                   # Точка входа (user_interaction)
├── pyproject.toml
└── .flake8
```

## Функциональность

- Получение координат страны через Nominatim API
- Получение самолётов в воздушном пространстве через OpenSky Network API
- Фильтрация по стране регистрации и диапазону высот
- Сортировка по высоте и скорости
- Топ-N самолётов по высоте
- Сохранение, получение и удаление из JSON-файла
- Сравнение самолётов по скорости и высоте

## Установка

```bash
poetry install
```

## Запуск

```bash
python main.py
```

## Тестирование

```bash
pytest --cov=src --cov-report=term-missing
```

## Результаты

- **Тесты:** 67 passed
- **Покрытие:** 93%
- **flake8:** OK
- **mypy:** OK (strict)
- **isort:** OK
