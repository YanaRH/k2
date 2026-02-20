"""Тесты для вспомогательных функций."""

import pytest
from typing import List

from src.models.aeroplane import Aeroplane
from src.utils.helpers import (
    filter_aeroplanes,
    get_aeroplanes_by_altitude,
    sort_aeroplanes,
    get_top_aeroplanes,
    print_aeroplanes,
    parse_altitude_range
)


class TestHelpers:
    """Тесты для вспомогательных функций."""

    @pytest.fixture
    def aeroplanes(self) -> List[Aeroplane]:
        """Фикстура для создания списка самолетов."""
        return [
            Aeroplane("CALL1", "USA", 100.0, 5000.0),
            Aeroplane("CALL2", "UK", 150.0, 10000.0),
            Aeroplane("CALL3", "France", 200.0, 15000.0),
            Aeroplane("CALL4", "Germany", 120.0, 8000.0),
            Aeroplane("CALL5", "Spain", 180.0, 12000.0),
        ]

    def test_filter_aeroplanes(self, aeroplanes: List[Aeroplane]) -> None:
        """Тест фильтрации по странам."""
        result = filter_aeroplanes(aeroplanes, ["USA", "UK"])

        assert len(result) == 2
        assert result[0].origin_country == "USA"
        assert result[1].origin_country == "UK"

    def test_filter_aeroplanes_no_match(self, aeroplanes: List[Aeroplane]) -> None:
        """Тест фильтрации без совпадений."""
        result = filter_aeroplanes(aeroplanes, ["Japan"])

        assert len(result) == 0

    def test_filter_aeroplanes_empty_list(self) -> None:
        """Тест фильтрации пустого списка."""
        result = filter_aeroplanes([], ["USA"])

        assert len(result) == 0

    def test_get_aeroplanes_by_altitude(self, aeroplanes: List[Aeroplane]) -> None:
        """Тест фильтрации по высоте."""
        result = get_aeroplanes_by_altitude(aeroplanes, (5000, 10000))

        assert len(result) == 3

    def test_get_aeroplanes_by_altitude_no_match(self, aeroplanes: List[Aeroplane]) -> None:
        """Тест фильтрации по высоте без совпадений."""
        result = get_aeroplanes_by_altitude(aeroplanes, (20000, 30000))

        assert len(result) == 0

    def test_sort_aeroplanes(self, aeroplanes: List[Aeroplane]) -> None:
        """Тест сортировки по высоте (по убыванию)."""
        result = sort_aeroplanes(aeroplanes)

        # Сортировка по убыванию (сначала самые высокие)
        assert result[0].altitude == 15000.0
        assert result[-1].altitude == 5000.0

    def test_sort_aeroplanes_empty(self) -> None:
        """Тест сортировки пустого списка."""
        result = sort_aeroplanes([])

        assert result == []

    def test_get_top_aeroplanes(self, aeroplanes: List[Aeroplane]) -> None:
        """Тест получения топ N."""
        sorted_aeroplanes = sort_aeroplanes(aeroplanes)
        result = get_top_aeroplanes(sorted_aeroplanes, 3)

        assert len(result) == 3
        assert result[0].altitude == 15000.0

    def test_get_top_aeroplanes_more_than_available(self, aeroplanes: List[Aeroplane]) -> None:
        """Тест когда N больше количества."""
        sorted_aeroplanes = sort_aeroplanes(aeroplanes)
        result = get_top_aeroplanes(sorted_aeroplanes, 100)

        assert len(result) == 5

    def test_parse_altitude_range_valid(self) -> None:
        """Тест парсинга диапазона."""
        result = parse_altitude_range("10000-20000")

        assert result == (10000, 20000)

    def test_parse_altitude_range_invalid(self) -> None:
        """Тест парсинга некорректного диапазона."""
        result = parse_altitude_range("invalid")

        assert result is None

    def test_parse_altitude_range_single_number(self) -> None:
        """Тест парсинга одиночного числа."""
        result = parse_altitude_range("10000")

        assert result is None

    def test_print_aeroplanes_empty(self, capsys) -> None:
        """Тест вывода пустого списка."""
        print_aeroplanes([])
        captured = capsys.readouterr()

        assert "не найдены" in captured.out

    def test_print_aeroplanes_with_data(self, aeroplanes: List[Aeroplane], capsys) -> None:
        """Тест вывода списка."""
        print_aeroplanes(aeroplanes[:2])
        captured = capsys.readouterr()

        assert "CALL1" in captured.out
        assert "CALL2" in captured.out