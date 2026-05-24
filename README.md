# Структура проекта FastAPI

Минимальный каркас FastAPI: отдельные `api`, `repository`, `services`, `db`, `events`, `worker` и `deploy`.

## Структура проекта

```text
.
├── app
│   ├── api
│   ├── core
│   ├── db
│   ├── events
│   ├── models
│   ├── repository
│   ├── schemas
│   ├── services
│   ├── worker
│   └── main.py
├── tests
├── .env
├── .gitignore
├── pyproject.toml
└── run.sh
```

## Быстрый старт

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install --no-deps -e ../shared
pip install -e .[dev]
./run.sh
```

API будет доступно по адресу `http://127.0.0.1:8000`, а Swagger-документация по адресу `http://127.0.0.1:8000/docs`.

Публичные маршруты находятся в `app/api/routers`, а internal/admin маршруты описаны в том же API-пакете под отдельным internal-префиксом.

Проект предполагает, что соседний репозиторий `../shared` доступен локально и установлен в то же виртуальное окружение.

## Структура событий и воркеров

В проекте оставлен упрощённый Kafka/outbox-каркас:

- `app/events` — базовый envelope и имена топиков
- `app/repository` — локальный outbox и обработанные события
- `app/services/outbox_publisher.py` — публикация пакета outbox-событий
- `app/services/router_service.py` — пустой реестр для будущих обработчиков консюмера
- `app/worker` — минимальные точки входа для консюмера и outbox runner

Публичный API сейчас намеренно простой: только `GET /users/` и `GET /items/`.  
Внутренний API находится в `app/api/routers/admin.py`.

## Развёртывание

Структура `deploy/` повторяет паттерн из `notifications`:

- `deploy/common` — общие shell-скрипты и точки входа
- `deploy/local` — локальный docker-compose стек
- `deploy/app-host` — запуск по образу на хосте
- `deploy/develop` — compose для общей develop-сети

## Запуск тестов

```bash
pytest
```
