# API Testing Framework (Python + pytest + requests + Allure)

Расширяемый фреймворк для автоматизации API-тестов на стеке **Python 3.8**, **pytest**, **requests**, **Allure** с поддержкой **Hamcrest**-ассертов и управлением тестовыми данными. Рассчитан на микросервисную SUT и высокие требования к качеству.

**System under test:** [JSONPlaceholder](https://jsonplaceholder.typicode.com) (fake REST API).

---

## Структура проекта

```
.
├── core/                      # Ядро фреймворка (переиспользуемая библиотека)
│   ├── __init__.py
│   ├── config.py              # Конфигурация (base_uri, verify_ssl, default_headers)
│   ├── api_helper/
│   │   ├── client.py          # ApiClient: Session, Allure step, Bearer, expected_status
│   │   └── response.py        # ApiResponse: .json(), .as_model(), .jsonpath()
│   ├── allure/
│   │   └── assertions.py      # Ассерты Hamcrest + Allure step (assert_equal и др.)
│   ├── decorators/
│   │   └── allure_step.py     # Декоратор Allure step по шаблону (Java @Step style)
│   └── models/
│       ├── post.py            # Pydantic-модели постов (PostModel)
│       ├── user.py            # Pydantic-модели пользователей (UserModel)
│       └── comment.py         # Pydantic-модели комментариев (CommentModel)
├── tests/
│   ├── conftest.py            # Фикстуры сессии: config, api_client
│   ├── actions/               # Слой действий: эндпоинты и высокоуровневые шаги
│   │   ├── __init__.py
│   │   ├── json_placeholder_endpoints.py  # Константы путей и хелперы (post_by_id, user_posts и т.д.)
│   │   └── post.py            # post_create_new_post(), delete_post()
│   └── api/                   # API-тесты по доменам
│       ├── test_posts_e2e.py  # E2E: посты (список→пост→комментарии, CRUD)
│       └── test_smoke.py      # Smoke: доступность /posts и /users
├── conftest.py                # Фикстуры сессии: config, api_client
├── pytest.ini                 # Маркеры: smoke, e2e, integration
├── ruff.toml
└── requirements.txt
```

---

## Технический стек и обоснование

| Компонент | Выбор | Обоснование |
|-----------|--------|-------------|
| **Python** | 3.8+ | База для совместимости с типизацией и dataclasses. |
| **pytest** | — | Стандарт для тестов: фикстуры, параметризация, плагины. |
| **requests** | Session | Один сессионный клиент, переиспользование соединений, единая точка для заголовков и таймаутов. |
| **Allure** | allure-pytest | Структурированные отчёты, шаги, аттачи запросов/ответов, @allure.feature/story/description. |
| **Ассерты** | **Hamcrest** | Читаемые матчеры (`equal_to`, `has_key`, `has_length`), переиспользуемость и информативные сообщения при падении. |
| **Данные** | Модели в `core/models/` + действия в `tests/actions/` | Payload собирается в коде (PostModel и др.), высокоуровневые шаги в actions. |
| **Линтер** | **Ruff** | Быстрая проверка стиля и части ошибок (E, F, I) без тяжёлого тулчейна. |

---

## Архитектура и расширяемость

1. **HTTP-клиент (`ApiClient`)**  
   - Все вызовы идут через `requests.Session`.  
   - Публичные методы `get/post/put/patch/delete` обёрнуты в **декоратор Allure step** (один шаг на запрос).  
   - В теле запроса/ответа — аттачи в Allure (метаданные + JSON/text).  
   - Параметр **`status`** — ожидаемый код ответа; при несовпадении — ассерт с сообщением.  
   - Поддержка Bearer-токена и произвольных заголовков (`add_header` / `remove_header`).  
   - Pydantic-модели в `json_body` автоматически сериализуются в dict (`exclude_none=True`).

2. **Эндпоинты**  
   - Константы путей в `tests/actions/json_placeholder_endpoints.py` и хелперы вида `post_by_id(id)`, `post_comments(post_id)`, `user_posts(user_id)` — нет «магических» строк в тестах, удобно добавлять новые сервисы.

3. **Работа с ответом (`ApiResponse`)**  
   - Клиент возвращает не `requests.Response`, а обёртку **`ApiResponse`** с единым интерфейсом:
   - **`.json()`** — тело как dict/list.
   - **`.as_model(Model)`** — десериализация в Pydantic-модель (типобезопасность, валидация).
   - **`.jsonpath("$.id")`** — извлечение по JSONPath (одно значение или список).
   - Доступ к сырому ответу: **`.raw`**; к статусу/заголовкам — **`.status_code`**, **`.headers`**.

4. **Ассерты (стиль Java @Step)**  
   - В `core.allure.assertions`: **`@allure_step_template("Проверка: {message}")`** — в Allure попадает шаг с подставленным текстом. Вызов: `assert_equal(actual, expected, "Result at Controller.getTariffs")` — в отчёте будет «Проверка: Result at Controller.getTariffs». Внутри — Hamcrest (`assert_that(actual, equal_to(expected))`). Также: `assert_not_equal`, `assert_true`, `assert_false`.

5. **Тестовые данные и действия**  
   - Модели в **`core/models/`** (PostModel, UserModel, CommentModel). Высокоуровневые шаги в **`tests/actions/post.py`** — `post_create_new_post()`, `delete_post()` — принимают `api_client` и опциональные поля, возвращают `ApiResponse`. Удобно параметризовать и расширять сценарии.

6. **Надёжность**  
   - Один session-scoped `api_client` и `config`; тесты изолированы по данным (JSONPlaceholder не персистит изменения). Для реальных стендов можно ввести фикстуры очистки/наполнения БД.

---

## Запуск

### Виртуальное окружение (venv)

Рекомендуется использовать изолированное окружение. В корне проекта:

**Создание venv:**

```bash
# Имя папки .venv (часто используют) или venv
python3 -m venv .venv
```

**Активация:**

- **macOS / Linux (bash/zsh):**
  ```bash
  source .venv/bin/activate
  ```
- **Windows (cmd):**
  ```cmd
  .venv\Scripts\activate.bat
  ```
- **Windows (PowerShell):**
  ```powershell
  .venv\Scripts\Activate.ps1
  ```

После активации в начале строки появится `(.venv)`. Чтобы выйти из окружения: `deactivate`.

> Если создавали папку `venv` вместо `.venv`, подставляйте `venv` в путях выше (например, `source venv/bin/activate`).

### Зависимости

```bash
pip install -r requirements.txt
```

Переменная `BASE_URI` по умолчанию = `https://jsonplaceholder.typicode.com`. Для другого окружения:

```bash
export BASE_URI="https://jsonplaceholder.typicode.com"
```

### Тесты

```bash
# Все тесты
pytest

# Все API-тесты
pytest tests/api/ -v --alluredir=allure-results

# По маркерам (тегам)
pytest tests/api/ -m smoke -v --alluredir=allure-results
pytest tests/api/ -m e2e -v --alluredir=allure-results
pytest tests/api/ -m integration -v --alluredir=allure-results

```

### Allure-отчёт

```bash
allure serve allure-results
```

### Линтер

```bash
ruff check core tests
```

---