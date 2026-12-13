"""Преобразование дерева разбора в Python-объекты."""
from lark import Transformer


class ValueTransformer(Transformer):
    """Преобразует дерево разбора в Python-объекты."""

    def number(self, items):
        """Преобразует восьмеричное число в int."""
        return int(str(items[0]), 8)

    def reference(self, items):
        """Сохраняет ссылку на имя константы."""
        return str(items[0])

    def value_list(self, items):
        """Преобразует список значений в Python-список."""
        return list(items)

    def array(self, items):
        """Преобразует массив языка в Python-список."""
        if not items or items[0] is None:
            return []
        return items[0]

    def pair(self, items):
        """Преобразует пару словаря в кортеж."""
        return str(items[0]), items[1]

    def pair_list(self, items):
        """Преобразует пары словаря в список."""
        return list(items)

    def dictionary(self, items):
        """Преобразует словарь языка в Python-словарь."""
        if not items or items[0] is None:
            return {}
        return dict(items[0])
