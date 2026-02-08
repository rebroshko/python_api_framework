import functools
import inspect
from typing import Any, Callable, TypeVar
import allure

F = TypeVar('F', bound=Callable[..., Any])


def allure_step_template(template: str) -> Callable[[F], F]:
    """
    Декоратор для создания Allure шагов с динамическими заголовками.
    """

    def decorator(func: F) -> F:
        sig = inspect.signature(func)

        @functools.wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            # Формируем заголовок из аргументов функции
            bound = sig.bind(*args, **kwargs)
            bound.apply_defaults()
            arguments = bound.arguments

            # Форматируем заголовок
            title = template.format(**arguments)

            # Выполняем в контексте шага Allure
            with allure.step(title):
                return func(*args, **kwargs)

        return wrapper

    return decorator
