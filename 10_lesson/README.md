# Домашняя работа №10

## Описание проекта

Проект содержит UI-тесты, выполненные с использованием:

- Python
- Selenium WebDriver
- Pytest
- Allure Framework
- Page Object Pattern

## Структура проекта

```
lesson_10/
│
├── pages/
│   ├── calculator_page.py
│   ├── login_page.py
│   ├── inventory_page.py
│   ├── cart_page.py
│   └── checkout_page.py
│
├── test_01_calc.py
├── test_02_shop.py
├── requirements.txt
└── README.md
```

## Установка зависимостей

```bash
pip install -r requirements.txt
```

## Запуск тестов

```bash
python -m pytest -v
```

## Формирование отчета Allure

```bash
python -m pytest --alluredir=allure-results
```

## Просмотр отчета Allure

```bash
allure serve allure-results
```
