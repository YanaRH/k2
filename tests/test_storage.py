"""Тесты для модуля работы с файлами."""

import json
import os
import pytest
import tempfile
from typing import Any, Dict, List

from src.storage.base_saver import BaseSaver
from src.storage.json_saver import JSONSaver


class TestBaseSaver:
    """Тесты для абстрактного класса BaseSaver."""

    def test_cannot_instantiate_base_saver(self) -> None:
        """Тест, что BaseSaver нельзя инстанцировать напрямую."""
        with pytest.raises(TypeError):
            BaseSaver()


class TestJSONSaver:
    """Тесты для класса JSONSaver."""

    # Аннотации типов для атрибутов
    _filename: str

    @pytest.fixture
    def temp_file(self) -> str:
        """Фикстура для временного файла."""
        fd, path = tempfile.mkstemp(suffix=".json")
        os.close(fd)
        yield path
        if os.path.exists(path):
            os.remove(path)

    @pytest.fixture
    def saver(self, temp_file: str) -> JSONSaver:
        """Фикстура для создания JSONSaver."""
        return JSONSaver(temp_file)

    def test_init(self, temp_file: str) -> None:
        """Тест инициализации."""
        saver: JSONSaver = JSONSaver(temp_file)

        assert saver.filename == temp_file
        assert os.path.exists(temp_file)

    def test_init_default_filename(self) -> None:
        """Тест инициализации с именем по умолчанию."""
        saver: JSONSaver = JSONSaver()

        assert saver.filename == "aeroplanes.json"

    def test_add_data(self, saver: JSONSaver) -> None:
        """Тест добавления данных."""
        data: Dict[str, Any] = {
            "callsign": "CALL1",
            "origin_country": "USA",
            "velocity": 100.0,
            "altitude": 5000.0
        }

        saver.add_data(data)

        with open(saver.filename, "r", encoding="utf-8") as f:
            result: List[Dict[str, Any]] = json.load(f)

        assert len(result) == 1
        assert result[0]["callsign"] == "CALL1"
        assert result[0]["origin_country"] == "USA"

    def test_add_data_no_duplicates(self, saver: JSONSaver) -> None:
        """Тест, что дубликаты не добавляются."""
        data: Dict[str, Any] = {
            "callsign": "CALL1",
            "origin_country": "USA",
            "velocity": 100.0,
            "altitude": 5000.0
        }

        saver.add_data(data)
        saver.add_data(data)
        saver.add_data(data)

        with open(saver.filename, "r", encoding="utf-8") as f:
            result: List[Dict[str, Any]] = json.load(f)

        assert len(result) == 1

    def test_add_data_different_callsigns(self, saver: JSONSaver) -> None:
        """Тест добавления данных с разными callsign."""
        data1: Dict[str, Any] = {
            "callsign": "CALL1",
            "origin_country": "USA",
            "velocity": 100.0,
            "altitude": 5000.0
        }
        data2: Dict[str, Any] = {
            "callsign": "CALL2",
            "origin_country": "UK",
            "velocity": 200.0,
            "altitude": 6000.0
        }

        saver.add_data(data1)
        saver.add_data(data2)

        with open(saver.filename, "r", encoding="utf-8") as f:
            result: List[Dict[str, Any]] = json.load(f)

        assert len(result) == 2

    def test_get_data(self, saver: JSONSaver) -> None:
        """Тест получения данных."""
        saver.add_data({
            "callsign": "CALL1",
            "origin_country": "USA",
            "velocity": 100.0,
            "altitude": 5000.0
        })
        saver.add_data({
            "callsign": "CALL2",
            "origin_country": "UK",
            "velocity": 200.0,
            "altitude": 6000.0
        })

        result: List[Dict[str, Any]] = saver.get_data()

        assert len(result) == 2

    def test_get_data_with_filter(self, saver: JSONSaver) -> None:
        """Тест получения данных с фильтрацией."""
        saver.add_data({
            "callsign": "CALL1",
            "origin_country": "USA",
            "velocity": 100.0,
            "altitude": 5000.0
        })
        saver.add_data({
            "callsign": "CALL2",
            "origin_country": "UK",
            "velocity": 200.0,
            "altitude": 6000.0
        })

        result: List[Dict[str, Any]] = saver.get_data({"origin_country": "USA"})

        assert len(result) == 1
        assert result[0]["callsign"] == "CALL1"

    def test_get_data_with_multiple_filters(self, saver: JSONSaver) -> None:
        """Тест получения данных с несколькими фильтрами."""
        saver.add_data({
            "callsign": "CALL1",
            "origin_country": "USA",
            "velocity": 100.0,
            "altitude": 5000.0
        })
        saver.add_data({
            "callsign": "CALL2",
            "origin_country": "USA",
            "velocity": 150.0,
            "altitude": 5500.0
        })
        saver.add_data({
            "callsign": "CALL3",
            "origin_country": "UK",
            "velocity": 200.0,
            "altitude": 6000.0
        })

        result: List[Dict[str, Any]] = saver.get_data({"origin_country": "USA", "velocity": 100.0})

        assert len(result) == 1
        assert result[0]["callsign"] == "CALL1"

    def test_get_data_no_match(self, saver: JSONSaver) -> None:
        """Тест получения данных без совпадений."""
        saver.add_data({
            "callsign": "CALL1",
            "origin_country": "USA",
            "velocity": 100.0,
            "altitude": 5000.0
        })

        result: List[Dict[str, Any]] = saver.get_data({"origin_country": "Germany"})

        assert len(result) == 0

    def test_delete_data(self, saver: JSONSaver) -> None:
        """Тест удаления данных."""
        saver.add_data({
            "callsign": "CALL1",
            "origin_country": "USA",
            "velocity": 100.0,
            "altitude": 5000.0
        })
        saver.add_data({
            "callsign": "CALL2",
            "origin_country": "UK",
            "velocity": 200.0,
            "altitude": 6000.0
        })

        deleted: int = saver.delete_data({"callsign": "CALL1"})

        assert deleted == 1

        result: List[Dict[str, Any]] = saver.get_data()
        assert len(result) == 1
        assert result[0]["callsign"] == "CALL2"

    def test_delete_data_not_found(self, saver: JSONSaver) -> None:
        """Тест удаления несуществующих данных."""
        saver.add_data({
            "callsign": "CALL1",
            "origin_country": "USA",
            "velocity": 100.0,
            "altitude": 5000.0
        })

        deleted: int = saver.delete_data({"callsign": "NONEXISTENT"})

        assert deleted == 0

        result: List[Dict[str, Any]] = saver.get_data()
        assert len(result) == 1

    def test_delete_data_multiple(self, saver: JSONSaver) -> None:
        """Тест удаления нескольких записей."""
        saver.add_data({
            "callsign": "CALL1",
            "origin_country": "USA",
            "velocity": 100.0,
            "altitude": 5000.0
        })
        saver.add_data({
            "callsign": "CALL2",
            "origin_country": "USA",
            "velocity": 200.0,
            "altitude": 6000.0
        })
        saver.add_data({
            "callsign": "CALL3",
            "origin_country": "UK",
            "velocity": 150.0,
            "altitude": 5500.0
        })

        deleted: int = saver.delete_data({"origin_country": "USA"})

        assert deleted == 2

        result: List[Dict[str, Any]] = saver.get_data()
        assert len(result) == 1
        assert result[0]["callsign"] == "CALL3"

    def test_ensure_file_exists_creates_file(self, temp_file: str) -> None:
        """Тест, что файл создаётся при инициализации."""
        if os.path.exists(temp_file):
            os.remove(temp_file)

        saver: JSONSaver = JSONSaver(temp_file)

        assert os.path.exists(temp_file)

        with open(temp_file, "r", encoding="utf-8") as f:
            result: List[Any] = json.load(f)

        assert result == []

    def test_filename_property(self, temp_file: str) -> None:
        """Тест свойства filename."""
        saver: JSONSaver = JSONSaver(temp_file)

        assert saver.filename == temp_file