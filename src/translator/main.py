"""Точка входа CLI-приложения транслятора."""
import argparse
import sys
from pathlib import Path

from lark.exceptions import UnexpectedInput

from src.translator.evaluator import EvaluationError, Evaluator
from src.translator.parser import parse_text
from src.translator.serializer import serialize_to_toml


def create_argument_parser() -> argparse.ArgumentParser:
    """Создаёт парсер аргументов командной строки."""
    parser = argparse.ArgumentParser(
        description="Транслятор учебного конфигурационного языка в TOML."
    )
    parser.add_argument(
        "-o",
        "--output",
        required=True,
        help="Путь к выходному TOML-файлу.",
    )
    return parser


def main() -> int:
    """Выполняет трансляцию входной конфигурации в TOML."""
    parser = create_argument_parser()
    args = parser.parse_args()
    source = sys.stdin.read()

    try:
        tree = parse_text(source)
        data = Evaluator().evaluate_program(tree)
        result = serialize_to_toml(data)
        Path(args.output).write_text(result, encoding="utf-8")
    except UnexpectedInput as error:
        print(
            f"Синтаксическая ошибка: строка {error.line}, "
            f"столбец {error.column}.",
            file=sys.stderr,
        )
        print(error.get_context(source), file=sys.stderr)
        return 1
    except EvaluationError as error:
        print(f"Ошибка вычисления: {error}", file=sys.stderr)
        return 1
    except OSError as error:
        print(f"Ошибка работы с файлом: {error}", file=sys.stderr)
        return 1

    print(f"Результат сохранён в файл: {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
