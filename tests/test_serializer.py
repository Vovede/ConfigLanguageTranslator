"""Тесты сериализации данных в TOML."""
import tomllib

import toml

from src.translator.serializer import serialize_to_toml


def test_serialize_simple_values():
    """Проверяет сериализацию числовых значений."""
    data = {"PORT": 8080, "DEBUG": 1}

    result = serialize_to_toml(data)

    assert toml.loads(result) == data


def test_serialize_array():
    """Проверяет сериализацию массива."""
    data = {"PORTS": [8000, 8080, 9000]}

    result = serialize_to_toml(data)

    assert toml.loads(result) == data


def test_serialize_nested_dictionary():
    """Проверяет сериализацию вложенного словаря."""
    data = {
        "SERVER": {
            "HOST": "localhost",
            "PORT": 8080,
        }
    }

    result = serialize_to_toml(data)

    assert toml.loads(result) == data


def test_serialize_nested_array():
    """Проверяет сериализацию вложенных массивов."""
    data = {"MATRIX": [[1, 2], [3, 4]]}

    result = serialize_to_toml(data)

    assert toml.loads(result) == data


def test_serialize_float():
    """Проверяет сериализацию вещественных чисел."""
    data = {"ROOT": 10.0}

    result = serialize_to_toml(data)

    assert toml.loads(result) == data


def test_serialize_empty_dictionary():
    """Проверяет сериализацию пустого словаря."""
    data = {}

    result = serialize_to_toml(data)

    assert result == ""
    assert tomllib.loads(result) == data
