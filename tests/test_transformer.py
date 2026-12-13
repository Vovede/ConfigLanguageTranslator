"""Тесты преобразования дерева разбора."""
import pytest

from src.translator.parser import parse_text
from src.translator.transformer import ValueTransformer


@pytest.mark.parametrize(
    ("source", "expected"),
    [
        ("VALUE is 0o10", 8),
        ("VALUE is 0o17", 15),
        ("VALUE is 0o100", 64),
        ("VALUE is ({})", []),
        ("VALUE is ({ 0o1, 0o2, 0o3 })", [1, 2, 3]),
        ("VALUE is table()", {}),
        ("VALUE is table(A => 0o10)", {"A": 8}),
        (
            "VALUE is table(A => 0o1, B => 0o2)",
            {"A": 1, "B": 2},
        ),
    ],
)
def test_value_transformation(source, expected):
    """Проверяет преобразование значений в Python-объекты."""
    tree = parse_text(source)
    result = ValueTransformer().transform(tree)

    declaration = result.children[0]
    assert declaration.children[1] == expected
