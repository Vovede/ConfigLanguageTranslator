"""Разбор исходного текста конфигурационного языка."""
from pathlib import Path

from lark import Lark, Tree


GRAMMAR_PATH = Path(__file__).parent / "grammar.lark"


def create_parser() -> Lark:
    """Создаёт парсер на основе грамматики языка."""
    grammar = GRAMMAR_PATH.read_text(encoding="utf-8")
    return Lark(
        grammar,
        start="start",
        parser="lalr",
        propagate_positions=True,
    )


def parse_text(source: str) -> Tree:
    """Проверяет исходный текст и возвращает дерево разбора."""
    parser = create_parser()
    return parser.parse(source)
