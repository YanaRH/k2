"""Абстрактный класс для работы с файлами."""

from abc import ABC, abstractmethod
from typing import Any, Dict, List, Optional


class BaseSaver(ABC):
    """Абстрактный класс для сохранения и чтения данных.

    Определяет интерфейс для работы с различными форматами файлов.
    """

    def __init__(self, filename: str = "aeroplanes.json") -> None:
        """Инициализация saver.

        Args:
            filename: Имя файла для сохранения данных.
        """
        self._filename: str = filename

    @property
    def filename(self) -> str:
        """Получить имя файла."""
        return self._filename

    @abstractmethod
    def add_data(self, data: Dict[str, Any]) -> None:
        """Добавление данных в файл.

        Args:
            data: Данные для добавления.
        """
        pass

    @abstractmethod
    def get_data(self, filter_criteria: Optional[Dict[str, Any]] = None) -> List[Dict[str, Any]]:
        """Получение данных из файла.

        Args:
            filter_criteria: Критерии фильтрации.

        Returns:
            Список данных.
        """
        pass

    @abstractmethod
    def delete_data(self, filter_criteria: Dict[str, Any]) -> int:
        """Удаление данных из файла.

        Args:
            filter_criteria: Критерии удаления.

        Returns:
            Количество удаленных записей.
        """
        pass