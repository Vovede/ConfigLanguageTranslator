
import toml


def serialize_to_toml(data: dict) -> str:
    """Преобразует словарь с результатами вычислений в TOML."""
    return toml.dumps(data)
