## Запуск с Docker Compose
 
```bash
docker compose up -d
```

Compose поднимет все сервисы и выполнит миграции.

Приложение будет доступно по адресу: **http://localhost:8000** <br>
PgAdmin: **http://localhost:5050**

## Запуск тестов

### 1. Убедиться что контейнеры подняты

```bash
docker compose up -d
```

### 2. Создать и активировать виртуальное окружение

**Windows (cmd.exe):**
```bash
python -m venv .venv
.venv\Scripts\activate
```

**Windows (Git Bash):**
```bash
python -m venv .venv
source .venv/Scripts/activate
```

**Linux / macOS:**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Установить зависимости

```bash
pip install -r requirements.txt
```

### 4. Запустить тесты

```bash
pytest
```