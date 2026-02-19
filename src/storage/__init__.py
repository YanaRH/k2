"""Модуль для работы с файлами."""

from src.storage.base_saver import BaseSaver
from src.storage.json_saver import JSONSaver

__all__ = ["BaseSaver", "JSONSaver"]