
# Calculator

Простой консольный калькулятор на Python.

## Возможности

- Сложение двух чисел.
- Вычитание двух чисел.
- Умножение двух чисел.
- Деление двух чисел.
- Обработка деления на ноль.

## Требования

- Python 3.10 или новее.
- pip.

## Установка

Клонируйте репозиторий:

```bash
git clone https://github.com/Yohan1277/iterative-demo.git
cd iterative-demo
```

Установите зависимости:

```bash
python -m pip install -r requirements.txt
```

## Использование

Запустите калькулятор из корневой папки проекта.

Сложение:

```bash
python src/cli.py add 2 3
```

Вычитание:

```bash
python src/cli.py sub 5 3
```

Умножение:

```bash
python src/cli.py mul 4 3
```

Деление:

```bash
python src/cli.py div 10 2
```

## Запуск тестов

```bash
python -m pytest tests/ -v
```

## Структура проекта

```text
iterative-demo/
├── src/
│   ├── __init__.py
│   ├── calculator.py
│   └── cli.py
├── tests/
│   └── test_calculator.py
├── .gitignore
├── README.md
└── requirements.txt
```
