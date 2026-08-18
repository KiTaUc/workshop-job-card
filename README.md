# Workshop Job Card

Ведёт заказ-наряд ремонта: диагностика, детали, стоимость и переходы статусов.

## Запуск

```bash
python src/workshop_job_card.py quote examples/job.json
```

Проверка: `python -m unittest discover -s tests -v`. Инструмент работает локально и не отправляет записи во внешние сервисы.
