# ЛР8. Конвейер непрерывной интеграции

Функция `final_price` (app/discount.py) и конвейер GitHub Actions из трёх проверок:
`lint` (ruff), `tests` (pytest) и `audit` (pip-audit).

```bash
pip install -r requirements.txt
ruff check .
pytest -v
pip-audit -r requirements.txt
```
