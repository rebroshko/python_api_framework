from typing import Any

from hamcrest import (
    assert_that,
    equal_to,
    is_not,
)

from core.decorators.allure_step import allure_step_template


@allure_step_template("Проверка: {message}")
def assert_equal(actual: Any, expected: Any, message: str) -> None:
    """Проверка равенства actual == expected."""
    assert_that(actual, equal_to(expected), message)


@allure_step_template("Проверка: {message}")
def assert_not_equal(actual: Any, unexpected: Any, message: str) -> None:
    """Проверка неравенства actual != unexpected."""
    assert_that(actual, is_not(equal_to(unexpected)), message)


@allure_step_template("Проверка: {message}")
def assert_true(actual: Any, message: str) -> None:
    """Проверка что значение истинно."""
    assert_that(actual, equal_to(True), message)


@allure_step_template("Проверка: {message}")
def assert_false(actual: Any, message: str) -> None:
    """Проверка что значение ложно."""
    assert_that(actual, equal_to(False), message)
