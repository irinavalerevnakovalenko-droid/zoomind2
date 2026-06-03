# ZooMind API

ZooMind — монолитная Django-платформа для владельцев питомцев, каталога зоотоваров, заказов, ML-рекомендаций корма и складских уведомлений.

## Документация

Автоматическая схема API генерируется через `drf-spectacular`.

- Swagger UI: `/api/swagger/`
- ReDoc: `/api/redoc/`
- OpenAPI schema: `/api/schema/`

## Аутентификация

API использует JWT-аутентификацию.

Получение токена:

`POST /api/token/`

Обновление токена:

`POST /api/token/refresh/`

Регистрация пользователя:

`POST /api/register/`

Профиль пользователя:

`GET /api/profile/`

## Питомцы

- `GET /api/pets/` — список питомцев текущего пользователя
- `POST /api/pets/` — создание питомца
- `GET /api/pets/{id}/` — получение питомца
- `PUT/PATCH /api/pets/{id}/` — изменение питомца
- `DELETE /api/pets/{id}/` — удаление питомца
- `GET /api/pets/{id}/recommend-food/` — персональная рекомендация корма

## Товары

- `GET /api/products/` — каталог товаров
- `GET /api/products/{id}/` — товар по id
- `POST /api/products/` — создание товара администратором
- `PUT/PATCH /api/products/{id}/` — изменение товара администратором
- `DELETE /api/products/{id}/` — удаление товара администратором

Поддерживаются фильтрация, поиск, сортировка и пагинация.

## Заказы

- `GET /api/orders/` — список заказов пользователя
- `POST /api/orders/` — создание заказа
- `GET /api/orders/{id}/` — заказ по id

При создании заказа система списывает остатки товара со склада и отправляет WebSocket-уведомление сотрудникам склада.

## WebSocket

Адрес складских уведомлений:

`ws://127.0.0.1:8000/ws/warehouse/`

Событие при создании заказа:

```json
{
  "type": "order_created",
  "message": "Создан новый заказ #9",
  "order_id": 9
}
```

## Фоновые задачи

Celery использует Redis как broker.

Реализованы задачи:

- напоминание о повторной покупке через 30 дней;
- проверка примерного окончания кошачьего корма у клиента с учетом веса упаковки;
- периодический запуск задач через Celery Beat;
- сохранение результатов через `django-celery-results`.

## Кэширование

Redis используется как backend кэша Django.

Кэшируются:

- каталог товаров через `cache_page`;
- результаты ML-рекомендаций через low-level cache API.

## Запуск через Docker

Проект можно запустить через Docker Compose. В составе `docker-compose.yml` описаны сервисы:

- `web` — Django-приложение через ASGI-сервер Daphne;
- `db` — база данных PostgreSQL;
- `redis` — Redis для Channels, Celery и кэширования;
- `worker` — Celery worker для фоновых задач;
- `beat` — Celery Beat для периодических задач.

Сборка и запуск контейнеров:

```bash
docker compose up --build
