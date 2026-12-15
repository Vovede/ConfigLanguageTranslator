"""Тесты вычисления выражений и констант."""
import pytest

from src.translator.evaluator import EvaluationError, Evaluator
from src.translator.parser import parse_text


@pytest.mark.parametrize(
    ("source", "expected"),
    [
        ("VALUE is 0o10", {"VALUE": 8}),
        ("VALUE is |+ 0o10 0o2|", {"VALUE": 10}),
        (
            ("BASE is 0o10\nOFFSET is 0o2\n"
            "RESULT is |+ BASE OFFSET|"),
            {"BASE": 8, "OFFSET": 2, "RESULT": 10},
        ),
        ("VALUE is sqrt(0o100)", {"VALUE": 8.0}),
        ("VALUE is min(0o10, 0o5, 0o3)", {"VALUE": 3}),
        (
            ("BASE is 0o10\n"
            "VALUES is ({ BASE, 0o2 })"),
            {"BASE": 8, "VALUES": [8, 2]},
        ),
        (
            "CONFIG is table(A => 0o1, B => 0o2)",
            {"CONFIG": {"A": 1, "B": 2}},
        ),
        (
                ("CONFIG is table("
            "SERVER => table(PORT => 0o1750), "
            "VALUES => ({ 0o1, 0o2 }))"),
            {
                "CONFIG": {
                    "SERVER": {"PORT": 1000},
                    "VALUES": [1, 2],
                }
            },
        ),
        ("EMPTY is ({})", {"EMPTY": []}),
        ("EMPTY is table()", {"EMPTY": {}}),
    ],
)
def test_evaluate_valid_program(source, expected):
    """Проверяет вычисление корректных программ."""
    tree = parse_text(source)
    result = Evaluator().evaluate_program(tree)

    assert result == expected


@pytest.mark.parametrize(
    ("source", "message"),
    [
        (
            "VALUE is UNKNOWN",
            "Неизвестная константа: UNKNOWN",
        ),
        (
            "VALUE is 0o1\nVALUE is 0o2",
            "Повторное объявление константы: VALUE",
        ),
        (
            "FIRST is SECOND\nSECOND is 0o1",
            "Неизвестная константа: SECOND",
        ),
        (
            "VALUE is table(A => 0o1, A => 0o2)",
            "Повторяющийся ключ словаря",
        ),(
            "VALUE is |+ ({}) 0o1|",
            "Операция сложения поддерживает только числа",
        ),
        (
            "VALUE is min(0o1, ({ 0o2 }))",
            "Некорректные аргументы min",
        ),
    ],
)
def test_evaluate_invalid_program(source, message):
    """Проверяет обнаружение ошибок вычисления."""
    tree = parse_text(source)

    with pytest.raises(EvaluationError, match=message):
        Evaluator().evaluate_program(tree)
