from typing import Any

import allure
import requests
from pydantic.v1 import BaseModel
from requests import Response

from core.allure.assertions import assert_equal
from core.decorators.allure_step import allure_step_template
from core.api_helper.response import ApiResponse


class ApiClient:
    """ HTTP-клиент с поддержкой токенов Bearer """

    def __init__(
            self,
            base_uri: str,
            default_headers: dict[str, str] | None = None,
            timeout: float = 10.0,
            verify_ssl: bool = True,
            auth_token: str | None = None,
    ) -> None:
        self.base_uri = base_uri.rstrip("/")
        self.session = requests.Session()
        self.timeout = timeout
        self.verify_ssl = verify_ssl

        self.session.headers.update(default_headers or {"Accept": "application/json"})

        if auth_token:
            self.session.headers["Authorization"] = f"Bearer {auth_token}"

    @allure_step_template("Add header: {key} = {value}")
    def add_header(self, key: str, value: str) -> None:
        """Дополнить хедер к сессии"""
        self.session.headers[key] = value

    @allure_step_template("Remove header: {key}")
    def remove_header(self, key: str) -> None:
        """Удалить хедер из сессии"""
        self.session.headers.pop(key, None)

    def _attach_request_response(self, response: Response, body: Any) -> None:
        """Добавить request/response к аллюр отчету"""
        # Request
        req = response.request
        allure.attach(
            f"{req.method} {req.url}\nHeaders: {dict(req.headers)}",
            name="Request",
            attachment_type=allure.attachment_type.TEXT,
        )

        if body is not None:
            allure.attach(
                str(body),
                name="Request body",
                attachment_type=allure.attachment_type.TEXT,
            )

        # Response
        allure.attach(
            f"Status: {response.status_code}\nHeaders: {dict(response.headers)}",
            name="Response meta",
        )

        text = response.text[:5000]
        allure.attach(text, name="Response body", attachment_type=allure.attachment_type.TEXT)

    def _validate_status(self, actual: int, expected: int) -> None:
        """Проверка статус кода"""

        if actual != expected:
            error_msg = f"Unexpected status code: {actual}. Expected: {expected}"
            # todo logger
            print(f"\n❌ STATUS CHECK FAILED: {error_msg}")
            assert_equal(actual, expected, error_msg)

    def _request(
            self,
            method: str,
            endpoint: str,
            *,
            params: dict[str, Any] | None = None,
            json_body: Any | None = None,
            data: Any | None = None,
            files: dict[str, Any] | None = None,
            headers: dict[str, str] | None = None,
            cookies: dict[str, str] | None = None,
            status: int = 200,
    ) -> ApiResponse:
        url = f"{self.base_uri}{endpoint}"

        if json_body is not None and isinstance(json_body, BaseModel):
            json_body = json_body.dict(exclude_none=True)

        all_headers = dict(self.session.headers)
        if headers:
            all_headers.update(headers)

        response = self.session.request(
                method=method,
                url=url,
                params=params,
                json=json_body,
                data=data,
                files=files,
                headers=all_headers,
                cookies=cookies,
                timeout=self.timeout,
                verify=self.verify_ssl,
            )

        self._attach_request_response(response, json_body or data)
        self._validate_status(response.status_code, status)

        return ApiResponse(response)

    @allure_step_template("GET {endpoint}")
    def get(self, endpoint: str, status: int | None, **kwargs: Any) -> ApiResponse:
        return self._request("GET", endpoint, status=status or 200, **kwargs)

    @allure_step_template("POST {endpoint}")
    def post(self, endpoint: str, status: int | None, **kwargs: Any) -> ApiResponse:
        return self._request("POST", endpoint, status=status or 200, **kwargs)

    @allure_step_template("PUT {endpoint}")
    def put(self, endpoint: str, status: int | None, **kwargs: Any) -> ApiResponse:
        return self._request("PUT", endpoint, status=status or 200, **kwargs)

    @allure_step_template("PATCH {endpoint}")
    def patch(self, endpoint: str, status: int | None, **kwargs: Any) -> ApiResponse:
        return self._request("PATCH", endpoint, status=status or 200, **kwargs)

    @allure_step_template("DELETE {endpoint}")
    def delete(self, endpoint: str, status: int | None, **kwargs: Any) -> ApiResponse:
        return self._request("DELETE", endpoint, status=status or 200, **kwargs)
