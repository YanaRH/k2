"""Точка входа в приложение."""

from typing import List, Optional

from src.api import AeroplanesAPI
from src.models import Aeroplane
from src.storage import JSONSaver
from src.utils import (
    filter_aeroplanes,
    get_aeroplanes_by_altitude,
    sort_aeroplanes,
    get_top_aeroplanes,
    print_aeroplanes,
    parse_altitude_range
)


def user_interaction() -> None:
    """Функция взаимодействия с пользователем через консоль."""
    print("=" * 60)
    print("Добро пожаловать в систему отслеживания самолетов!")
    print("=" * 60)

    # Создание экземпляров классов
    api = AeroplanesAPI()
    saver = JSONSaver()

    # Ввод названия страны
    country = input("\nВведите название страны для запроса: ").strip()
    if not country:
        print("Название страны не может быть пустым.")
        return

    print(f"\nЗапрос информации о самолетах в {country}...")

    try:
        # Получение данных от API
        aeroplanes_data = api.get_aeroplanes(country)

        if not aeroplanes_data:
            print("Самолеты не найдены в указанном регионе.")
            return

        # Преобразование в объекты
        aeroplanes = Aeroplane.cast_to_object_list(aeroplanes_data)

        print(f"Найдено {len(aeroplanes)} самолетов.")

        # Сохранение в файл
        for aero in aeroplanes:
            saver.add_data(aero.to_dict())
        print(f"Данные сохранены в файл {saver.filename}.")

    except Exception as e:
        print(f"Ошибка при получении данных: {e}")
        return

    # Топ N самолетов по высоте
    while True:
        try:
            top_n_input = input("\nВведите количество самолетов для топ N (или 'выход'): ").strip()
            if top_n_input.lower() == "выход" or top_n_input.lower() == "exit":
                print("До свидания!")
                return

            top_n = int(top_n_input)
            if top_n <= 0:
                print("Число должно быть положительным.")
                continue
            break
        except ValueError:
            print("Введите целое число.")

    # Получение топ N
    sorted_aeroplanes = sort_aeroplanes(aeroplanes)
    top_aeroplanes = get_top_aeroplanes(sorted_aeroplanes, top_n)

    print(f"\nТоп {top_n} самолетов по высоте:")
    print_aeroplanes(top_aeroplanes)

    # Фильтрация по стране регистрации
    filter_input = input("Введите названия стран для фильтрации через пробел (или Enter для пропуска): ").strip()
    if filter_input:
        filter_countries = filter_input.split()
        filtered = filter_aeroplanes(aeroplanes, filter_countries)
        print(f"\nОтфильтровано по странам {filter_countries}:")
        print_aeroplanes(filtered)

    # Фильтрация по высоте
    altitude_input = input("Введите диапазон высот (например, 10000-20000) или Enter для пропуска: ").strip()
    if altitude_input:
        altitude_range = parse_altitude_range(altitude_input)
        if altitude_range:
            ranged = get_aeroplanes_by_altitude(aeroplanes, altitude_range)
            print(f"\nСамолеты в диапазоне высот {altitude_range}:")
            print_aeroplanes(ranged)
        else:
            print("Неверный формат диапазона. Используйте формат: число-число")


if __name__ == "__main__":
    user_interaction()