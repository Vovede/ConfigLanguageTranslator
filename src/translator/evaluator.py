"""Вычисление выражений и констант конфигурационного языка."""
import math

from lark import Tree

MIN_FUNCTION_ARGUMENTS = 2


class EvaluationError(Exception):
    """Ошибка вычисления конфигурационного выражения."""


class Evaluator:
    """Вычисляет значения и управляет константами."""

    def __init__(self):
        """Инициализирует хранилище объявленных констант."""
        self.constants = {}

    def evaluate_program(self, tree):
        """Последовательно вычисляет объявления программы."""
        results = {}
        for declaration in tree.children:
            name, value = declaration.children
            name = str(name)
            if name in self.constants:
                raise EvaluationError(
                    f"Повторное объявление константы: {name}"
                )
            results[name] = self.evaluate(value)
            self.constants[name] = results[name]
        return results

    def evaluate(self, node):
        """Вычисляет значение узла дерева."""
        if not isinstance(node, Tree):
            return node
        method = getattr(self, f"eval_{node.data}", None)
        if method is None:
            raise EvaluationError(f"Неизвестная конструкция: {node.data}")
        return method(node.children)

    def eval_number(self, items):
        """Преобразует восьмеричное число."""
        return int(str(items[0]), 8)

    def eval_reference(self, items):
        """Получает значение ранее объявленной константы."""
        name = str(items[0])
        if name not in self.constants:
            raise EvaluationError(f"Неизвестная константа: {name}")
        return self.constants[name]

    def eval_value_list(self, items):
        """Вычисляет элементы списка."""
        return [self.evaluate(item) for item in items]

    def eval_array(self, items):
        """Вычисляет массив."""
        if not items or items[0] is None:
            return []
        return self.evaluate(items[0])

    def eval_pair(self, items):
        """Вычисляет пару словаря."""
        return str(items[0]), self.evaluate(items[1])

    def eval_pair_list(self, items):
        """Вычисляет пары словаря."""
        return [self.evaluate(item) for item in items]

    def eval_dictionary(self, items):
        """Вычисляет словарь."""
        if not items or items[0] is None:
            return {}
        pairs = self.evaluate(items[0])
        result = dict(pairs)
        if len(result) != len(pairs):
            raise EvaluationError("Повторяющийся ключ словаря")
        return result

    def eval_addition(self, items):
        """Выполняет сложение двух чисел."""
        left = self.evaluate(items[0])
        right = self.evaluate(items[1])
        if not self.is_number(left) or not self.is_number(right):
            raise EvaluationError(
                "Операция сложения поддерживает только числа"
            )
        return left + right

    def eval_sqrt_call(self, items):
        """Вычисляет квадратный корень."""
        value = self.evaluate(items[0])
        if not self.is_number(value) or value < 0:
            raise EvaluationError("Некорректный аргумент sqrt")
        return math.sqrt(value)

    def eval_min_call(self, items):
        """Находит минимальное из двух или более чисел."""
        values = [self.evaluate(item) for item in items]
        if len(values) < MIN_FUNCTION_ARGUMENTS or not all(
            self.is_number(value) for value in values
        ):
            raise EvaluationError("Некорректные аргументы min")
        return min(values)

    @staticmethod
    def is_number(value):
        """Проверяет, является ли значение числом."""
        return isinstance(value, (int, float)) and not isinstance(
            value, bool
        )
