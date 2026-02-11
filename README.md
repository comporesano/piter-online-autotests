# Piter Online Autotests

Автотесты для сайта Питер Онлайн. На работу ушло(не считая длительных перерывов) ушло 4-5 часов.

## 🚀 Запуск тестов

### Предварительные требования
- Python>=3.12
- uv

### Установка
```bash
# Клонировать репозиторий
git clone https://github.com/comporesano/piter-online-autotests
cd piter-online-autotests

# установить все зависимости главное Python>=3.12
uv sync

# Установить Playwright браузеры
playwright install

# Запуск всех тестов
pytest -v

# HTML отчет
pytest --html=test_results/report.html

# JUnit XML отчет
pytest --junitxml=test_results/junit.xml

# С скриншотами при падении (автоматически)
pytest -v

# Тест отправки формы
pytest tests/test_main_page.py::test_send_form_scenario -v

# Тест поиска тарифов
pytest tests/test_main_page.py::test_region_and_search_tariffs_scenario -v

# SEO тест
pytest tests/test_main_page.py::test_seo_verification -v
```

# Структура проекта 
```bash
├── conftest.py - конфиг pytest(хуки фикстуры)
├── LICENSE - лицензия
├── pages - директория используемых страниц
│   ├── __init__.py
│   ├── piter_online_page.py
├── pyproject.toml
├── pytest.ini
├── README.md
├── test_results - результаты тестов
├── tests - сами тесты
│   ├── __init__.py
│   └── test_main_page.py
└── uv.lock
```

# Результаты тестов
```bash
~/piter-online-autotests develop* ❯ pytest --html=test_results/report.html                                                                             2m 6s piter-online-autotests 05:50:44 AM
===================================================================================== test session starts ======================================================================================
platform linux -- Python 3.12.10, pytest-9.0.2, pluggy-1.6.0 -- /home/devdaemon/piter-online-autotests/.venv/bin/python
cachedir: .pytest_cache
metadata: {'Python': '3.12.10', 'Platform': 'Linux-6.6.87.2-microsoft-standard-WSL2-x86_64-with-glibc2.36', 'Packages': {'pytest': '9.0.2', 'pluggy': '1.6.0'}, 'Plugins': {'xdist': '3.8.0', 'html': '4.2.0', 'metadata': '3.1.1'}}
rootdir: /home/devdaemon/piter-online-autotests
configfile: pytest.ini
testpaths: tests
plugins: xdist-3.8.0, html-4.2.0, metadata-3.1.1
collected 15 items                                                                                                                                                                             

tests/test_main_page.py::test_seo_verification[0] PASSED                                                                                                                                 [  6%]
tests/test_main_page.py::test_seo_verification[1] PASSED                                                                                                                                 [ 13%]
tests/test_main_page.py::test_seo_verification[2] PASSED                                                                                                                                 [ 20%]
tests/test_main_page.py::test_seo_verification[3] PASSED                                                                                                                                 [ 26%]
tests/test_main_page.py::test_seo_verification[4] PASSED                                                                                                                                 [ 33%]
tests/test_main_page.py::test_send_form_scenario[0] PASSED                                                                                                                               [ 40%]
tests/test_main_page.py::test_send_form_scenario[1] PASSED                                                                                                                               [ 46%]
tests/test_main_page.py::test_send_form_scenario[2] PASSED                                                                                                                               [ 53%]
tests/test_main_page.py::test_send_form_scenario[3] PASSED                                                                                                                               [ 60%]
tests/test_main_page.py::test_send_form_scenario[4] PASSED                                                                                                                               [ 66%]
tests/test_main_page.py::test_region_and_search_tariffs_scenario[0] PASSED                                                                                                               [ 73%]
tests/test_main_page.py::test_region_and_search_tariffs_scenario[1] PASSED                                                                                                               [ 80%]
tests/test_main_page.py::test_region_and_search_tariffs_scenario[2] PASSED                                                                                                               [ 86%]
tests/test_main_page.py::test_region_and_search_tariffs_scenario[3] PASSED                                                                                                               [ 93%]
tests/test_main_page.py::test_region_and_search_tariffs_scenario[4] PASSED                                                                                                               [100%]
============================================================
TEST SESSION COMPLETE
============================================================
Total tests: 0
Passed: 0
Failed: 0
Skipped: 0
============================================================


------------------------------------------------ Generated html report: file:///home/devdaemon/piter-online-autotests/test_results/report.html -------------------------------------------------
================================================================================ 15 passed in 193.67s (0:03:13) ================================================================================

~/piter-online-autotests develop* ❯          
```

# Проверяемые сценарии

- Заявка - форма → отправка → попап

- Поиск - адрес → тарифы

- Регионы - автоопределение + смена

- SEO - title, H1, meta

# Технические решения

- Page Object + компоненты → чистая архитектура

- Устойчивые локаторы (placeholder, role) → не ломаются

- Ожидания Playwright → быстро и надежно

- Fallback-логика → если нет опций, жмем Enter

- HTML отчеты + скриншоты → легко дебажить

- Параметризация (5 прогонов) → проверка стабильности
