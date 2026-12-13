"""Тесты синтаксического анализатора."""
import pytest
from lark.exceptions import UnexpectedInput

from src.translator.parser import parse_text


@pytest.mark.parametrize(
    "source",
    [
        "PORT is 0o1750",
        "DEBUG is 0o1",
        "VALUES is ({ 0o1, 0o2, 0o3 })",
        "EMPTY is ({})",
        "CONFIG is table(SERVER => 0o10)",
        "EMPTY is table()",
        "RESULT is |+ 0o10 0o2|",
        "ROOT is sqrt(0o100)",
        "MINIMUM is min(0o10, 0o5, 0o3)",
    ],
)
def test_valid_syntax(source):
    """Проверяет корректные конструкции языка."""
    assert parse_text(source) is not None


@pytest.mark.parametrize(
    "source",
    [
        "port is 0o10",
        "PORT = 0o10",
        "PORT is 0o8",
        "PORT is ({ 0o1, })",
        "PORT is table(SERVER 0o10)",
        "PORT is sqrt()",
        "PORT is min()",
        "PORT is |+ 0o1|",
        "PORT is min(0o10)",
    ],
)
def test_invalid_syntax(source):
    """Проверяет обнаружение синтаксических ошибок."""
    with pytest.raises(UnexpectedInput):
        parse_text(source)
