"""Реализация сохранения данных в JSON-файл."""

import json
import os
from typing import Any, Dict, List, Optional

from src.storage.base_saver import BaseSaver


class JSONSaver(BaseSaver):
    """Класс для сохранения данных о самолетах в JSON-файл.

    Наследуется от BaseSaver и реализует методы для работы с JSON.
    """

    def __init__(self, filename: str = "aeroplanes.json") -> None:
        """Инициализация JSONSaver.

        Args:
            filename: Имя файла для сохранения.
        """
        super().__init__(filename)
        self._ensure_file_exists()

    def _ensure_file_exists(self) -> None:
        """Создание файла, если он не существует."""
        if not os.path.exists(self._filename):
            os.makedirs(os.path.dirname(self._filename) or ".", exist_ok=True)
            with open(self._filename, "w", encoding="utf-8") as f:
                json.dump([], f, ensure_ascii=False, indent=4)

    def _read_file(self) -> List[Dict[str, Any]]:
        """Чтение данных из файла.

        Returns:
            Список данных из файла.
        """
        try:
            with open(self._filename, "r", encoding="utf-8") as f:
                return json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            return []

    def _write_file(self, data: List[Dict[str, Any]]) -> None:
        """Запись данных в файл.

        Args:
            data: Список данных для записи.
        """
        with open(self._filename, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=4)

    def add_data(self, data: Dict[str, Any]) -> None:
        """Добавление данных в файл (без дубликатов).

        Args:
            data: Данные для добавления.
        """
        existing_data = self._read_file()

        # Проверка на дубликаты по callsign
        callsign = data.get("callsign")
        for item in existing_data:
            if item.get("callsign") == callsign:
                return  # Дубликат - не добавляем

        existing_data.append(data)
        self._write_file(existing_data)

    def get_data(self, filter_criteria: Optional[Dict[str, Any]] = None) -> List[Dict[str, Any]]:
        """Получение данных из файла с фильтрацией.

        Args:
            filter_criteria: Критерии фильтрации.

        Returns:
            Отфильтрованный список данных.
        """
        data = self._read_file()

        if not filter_criteria:
            return data

        filtered = []
        for item in data:
            match = True
            for key, value in filter_criteria.items():
                if item.get(key) != value:
                    match = False
                    break
            if match:
                filtered.append(item)

        return filtered

    def delete_data(self, filter_criteria: Dict[str, Any]) -> int:
        """Удаление данных из файла.

        Args:
            filter_criteria: Критерии удаления.

        Returns:
            Количество удаленных записей.
        """
        data = self._read_file()
        original_count = len(data)

        filtered = []
        for item in data:
            match = True
            for key, value in filter_criteria.items():
                if item.get(key) == value:
                    match = False
                    break
            if match:
                filtered.append(item)

        self._write_file(filtered)
        return original_count - len(filtered)