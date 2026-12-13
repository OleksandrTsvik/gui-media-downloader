from typing import Any, Generator, Iterable


def one(iterable: Iterable[object]) -> bool:
    iterator = iter(iterable)

    return any(iterator) and not any(iterator)


def chunk(source: list[Any], size: int) -> Generator[list[Any], Any, None]:
    for i in range(0, len(source), size):
        yield source[i : i + size]


def deep_get(data: Any, path: list[str | int], default: Any = None) -> Any:
    current = data

    for key in path:
        try:
            current = current[key]
        except (KeyError, IndexError, TypeError):
            return default

    return current


def deep_find(data: dict | list, key: str) -> Any:
    if isinstance(data, dict):
        if key in data:
            return data[key]

        children = data.values()
    elif isinstance(data, list):
        children = data
    else:
        return None

    for child in children:
        result = deep_find(child, key)

        if result is not None:
            return result

    return None


def deep_find_all(data: dict | list, key: str) -> Generator[Any, Any, None]:
    if isinstance(data, dict):
        for k, value in data.items():
            if k == key:
                yield value

            yield from deep_find_all(value, key)
    elif isinstance(data, list):
        for node in data:
            yield from deep_find_all(node, key)
