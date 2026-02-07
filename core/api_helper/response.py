from typing import Any

import requests
from jsonpath_ng.ext import parse as jsonpath_parse
from pydantic import BaseModel


class ApiResponse:
    """
    Обёртка над Response с разными способами доступа к телу:
    - .raw — исходный Response
    - .json() — dict/list (делегирует к raw)
    - .as_model(Model) — парсинг в Pydantic-модель
    - .jsonpath(expr) — извлечение по JSONPath (один результат или список)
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

    def json(self, **kwargs: Any) -> Any:
        """Тело ответа как JSON"""
        return self._response.json(**kwargs)

    def as_model(self, model_class: type[BaseModel]) -> BaseModel:
        """Десериализовать тело ответа в Pydantic-модель."""
        data = self.json()
        return model_class.model_validate(data)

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
