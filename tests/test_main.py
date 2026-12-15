"""Тесты интерфейса командной строки."""
import subprocess
import sys
import tomllib
from pathlib import Path

ARGPARSE_ERROR_EXIT_CODE = 2


PROJECT_ROOT = Path(__file__).resolve().parents[1]


def run_translator(source, output_path):
    """Запускает транслятор с переданным исходным текстом."""
    return subprocess.run(
        [
            sys.executable,
            "-m",
            "src.translator.main",
            "-o",
            str(output_path),
        ],
        input=source,
        text=True,
        capture_output=True,
        cwd=PROJECT_ROOT,
        check=False,
    )


def test_main_creates_toml_file(tmp_path):
    """Проверяет создание TOML-файла."""
    output_path = tmp_path / "result.toml"
    source = "PORT is 0o1750\nDEBUG is 0o1"

    result = run_translator(source, output_path)

    assert result.returncode == 0
    assert output_path.exists()
    assert tomllib.loads(output_path.read_text()) == {
        "PORT": 1000,
        "DEBUG": 1,
    }


def test_main_reports_syntax_error(tmp_path):
    """Проверяет обработку синтаксической ошибки."""
    output_path = tmp_path / "result.toml"

    result = run_translator("PORT = 0o10", output_path)

    assert result.returncode == 1
    assert "Синтаксическая ошибка" in result.stderr
    assert not output_path.exists()


def test_main_reports_evaluation_error(tmp_path):
    """Проверяет обработку ошибки вычисления."""
    output_path = tmp_path / "result.toml"

    result = run_translator("PORT is UNKNOWN", output_path)

    assert result.returncode == 1
    assert "Ошибка вычисления" in result.stderr
    assert not output_path.exists()


def test_main_reports_missing_output_argument():
    """Проверяет обязательность аргумента выходного файла."""
    result = subprocess.run(
        [sys.executable, "-m", "src.translator.main"],
        input="PORT is 0o10",
        text=True,
        capture_output=True,
        cwd=PROJECT_ROOT,
        check=False,
    )

    assert result.returncode == ARGPARSE_ERROR_EXIT_CODE
    assert "--output" in result.stderr
