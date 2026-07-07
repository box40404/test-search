## Запуск с Docker Compose
 
```bash
docker compose up -d
```

Compose поднимет все сервисы и выполнит миграции.

Приложение будет доступно по адресу: **http://localhost:8000** <br>
PgAdmin: **http://localhost:5050**

## Для запуска тестов

1. Создать тестовую базу данных test_db
2. Запустить тесты командой:
```bash
pytest
```