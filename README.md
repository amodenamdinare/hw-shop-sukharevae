# hw-shop: онлайн-магазин из учебного проекта
Классы Product / Cart / купоны / Receipt из ДЗ по ООП,
собранные в пакет с тестами.

## Установка
```
python -m venv .venv
.venv\Scripts\activate
pip install -e .
```

## Тесты
```
pip install pytest ruff
pytest -q
```

## Пример
```
python examples/receipt_demo.py
```

```
Товар       Кол-во       Сумма
молоко           4      356.00
хлеб             2       90.00
шоколад          1      120.00
──────────────────────────────
Итого:                  566.00
Скидка 15%:             -84.90
К оплате:               481.10
```