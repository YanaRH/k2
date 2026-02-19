"""Вспомогательные функции для работы с самолетами."""

from typing import List, Optional, Tuple

from src.models.aeroplane import Aeroplane


def filter_aeroplanes(
        aeroplanes: List[Aeroplane],
        countries: List[str]
) -> List[Aeroplane]:
    """Фильтрация самолетов по странам регистрации.

    Args:
        aeroplanes: Список самолетов.
        countries: Список стран для фильтрации.

    Returns:
        Отфильтрованный список самолетов.
    """
    return [
        aero for aero in aeroplanes
        if any(country.lower() in aero.origin_country.lower() for country in countries)
    ]


def get_aeroplanes_by_altitude(
        aeroplanes: List[Aeroplane],
        altitude_range: Tuple[float, float]
) -> List[Aeroplane]:
    """Получение самолетов по диапазону высот.

    Args:
        aeroplanes: Список самолетов.
        altitude_range: Диапазон высот (мин, макс).

    Returns:
        Отфильтрованный список самолетов.
    """
    min_alt, max_alt = altitude_range
    return [
        aero for aero in aeroplanes
        if min_alt <= aero.altitude <= max_alt
    ]


def sort_aeroplanes(aeroplanes: List[Aeroplane]) -> List[Aeroplane]:
    """Сортировка самолетов по высоте (по убыванию).

    Args:
        aeroplanes: Список самолетов.

    Returns:
        Отсортированный список самолетов.
    """
    return sorted(aeroplanes, key=lambda x: x.altitude, reverse=True)


def get_top_aeroplanes(
        aeroplanes: List[Aeroplane],
        top_n: int
) -> List[Aeroplane]:
    """Получение топ N самолетов по высоте.

    Args:
        aeroplanes: Список самолетов.
        top_n: Количество самолетов в топе.

    Returns:
        Список топ самолетов.
    """
    return aeroplanes[:top_n]


def print_aeroplanes(aeroplanes: List[Aeroplane]) -> None:
    """Вывод списка самолетов в читабельном формате.

    Args:
        aeroplanes: Список самолетов для вывода.
    """
    if not aeroplanes:
        print("Самолеты не найдены.")
        return

    print(f"\n{'=' * 80}")
    print(f"{'Позывной':<15} | {'Страна':<20} | {'Скорость (м/с)':<15} | {'Высота (м)':<10}")
    print(f"{'=' * 80}")

    for aero in aeroplanes:
        print(f"{aero.callsign:<15} | {aero.origin_country:<20} | {aero.velocity:<15.2f} | {aero.altitude:<10.0f}")

    print(f"{'=' * 80}")
    print(f"Всего найдено: {len(aeroplanes)} самолетов\n")


def parse_altitude_range(altitude_str: str) -> Optional[Tuple[float, float]]:
    """Парсинг строки с диапазоном высот.

    Args:
        altitude_str: Строка вида "10000-20000".

    Returns:
        Кортеж (мин, макс) или None при ошибке.
    """
    try:
        parts = altitude_str.split("-")
        if len(parts) != 2:
            return None
        return (float(parts[0].strip()), float(parts[1].strip()))
    except (ValueError, AttributeError):
        return None