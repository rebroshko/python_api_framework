from typing import Any

import requests
from typing import TypeVar, Type
from jsonpath_ng.ext import parse as jsonpath_parse
from pydantic.v1 import BaseModel

T = TypeVar('T', bound=BaseModel)


class ApiResponse:
    """
    Обёртка над Response с разными способами доступа к телу:
    - .raw — исходный Response
    - .json() — dict/list
    - .as_model(Model) — парсинг в Pydantic-модель
    - .jsonpath(expr) — извлечение по JSONPath
    """

    def __init__(self, response: requests.Response) -> None:
        self._response = response

    @property
    def raw(self) -> requests.Response:
        """Исходный объект Response"""
        return self._response

    @property
    def status_code(self) -> int:
        return self._response.status_code

    @property
    def headers(self) -> requests.structures.CaseInsensitiveDict:
        return self._response.headers

    def as_model(self, model_class: Type[T]) -> T | list[T]:
        """Десериализовать тело ответа в Pydantic-модель."""
        data = self.json()

        if isinstance(data, list):
            return [model_class.parse_obj(item) for item in data]
        else:
            return model_class.parse_obj(data)

    def json(self, **kwargs: Any) -> Any:
        return self._response.json(**kwargs)

    # todo полноценная работа с jsonpath как в Java
    def jsonpath(self, expr: str) -> Any | list[Any] | None:
        """
        Извлечь данные по JSONPath.
        "$.id", "$.data[*].name".
        """
        data = self.json()
        path = jsonpath_parse(expr)
        matches = path.find(data)
        if not matches:
            return None
        values = [m.value for m in matches]
        return values[0] if len(values) == 1 else values

    def __getattr__(self, name):
        """Делегируем все атрибуты к оригинальному response"""
        return getattr(self._response, name)
