# Reviews — текущая архитектура Ensi

**Снимок:** 1.3 · **Дата наблюдения:** 2026-12-29. Это не ADR и не схема решения фичи. Полные ограничения — в [coverage](../sources/coverage.md), ревизии — в [manifest](../sources/manifest.json).

## Состав

- Состав домена в `platform.c4`: `reviews.reviews_svc`, `reviews.reviews_svc_db`
- Логические сервисы: Reviews.

## Контекстные и хранилищные связи

Это не подтверждённые сетевые вызовы: пользовательский контекст, файловые связи и владение БД.

| От | К | Подпись | Основание |
|---|---|---|---|
| `reviews.reviews_svc` | `reviews.reviews_svc_db` | Хранение данных | database/migrations; .env.example (DB_CONNECTION, DB_DATABASE) |

## HTTP-вызовы с доказательствами

### `backoffice.admin_gui_backend` → `reviews.reviews_svc`

| HTTP | operation | summary | Вызывающий репозиторий | Контракт получателя |
|---|---|---|---|---|
| `DELETE /api/v1/reviews/reviews/{id}` | `deleteReview` | Удаление объекта типа Review | `app/Domain/Catalog/Actions/Reviews/DeleteReviewAction.php` | `public/api-docs/v1/reviews/paths.yaml:77` |
| `GET /api/v1/reviews/reviews/{id}` | `getReview` | Запрос на получение объекта типа Review | `app/Http/ApiV1/Modules/Catalog/Queries/Reviews/ReviewsQuery.php` | `public/api-docs/v1/reviews/paths.yaml:31` |
| `PATCH /api/v1/reviews/reviews/{id}` | `patchReview` | Запрос на обновление отдельных свойств объекта типа Review | `app/Domain/Catalog/Actions/Reviews/PatchReviewAction.php` | `public/api-docs/v1/reviews/paths.yaml:51` |
| `POST /api/v1/reviews/reviews:mass-delete` | `massDeleteReviews` | Массовое удаление объектов типа Review | `app/Domain/Catalog/Actions/Reviews/DeleteManyReviewsAction.php` | `public/api-docs/v1/reviews/paths.yaml:98` |
| `POST /api/v1/reviews/reviews:search` | `searchReviews` | Поиск объектов типа Review | `app/Http/ApiV1/Modules/Catalog/Queries/Reviews/ReviewsQuery.php` | `public/api-docs/v1/reviews/paths.yaml:120` |
### `reviews.reviews_svc` → `catalog.pim`

| HTTP | operation | summary | Вызывающий репозиторий | Контракт получателя |
|---|---|---|---|---|
| `GET /api/v1/products/published/{id}` | `getProduct` | Get the object of Product by ID | `app/Domain/Reviews/Actions/CreateReviewAction.php` | `resources/openapi/products/paths.yaml:448` |
### `reviews.reviews_svc` → `customers.customers_svc`

| HTTP | operation | summary | Вызывающий репозиторий | Контракт получателя |
|---|---|---|---|---|
| `GET /api/v1/customers/customers/{id}` | `getCustomer` | Retrieving an object of type Customer | `app/Domain/Reviews/Actions/CreateReviewAction.php` | `public/api-docs/v1/customers/customers_paths.yaml:87` |
### `sales_channels.customer_api_gateway` → `reviews.reviews_svc`

| HTTP | operation | summary | Вызывающий репозиторий | Контракт получателя |
|---|---|---|---|---|
| `DELETE /api/v1/reviews/reviews/{id}` | `deleteReview` | Удаление объекта типа Review | `app/modules/catalog/actions/delete_review.go` | `public/api-docs/v1/reviews/paths.yaml:77` |
| `GET /api/v1/reviews/reviews/{id}` | `getReview` | Запрос на получение объекта типа Review | `app/modules/catalog/actions/delete_review.go` | `public/api-docs/v1/reviews/paths.yaml:31` |
| `POST /api/v1/reviews/reviews` | `createReview` | Создание объекта типа Review | `app/modules/catalog/actions/create_review.go` | `public/api-docs/v1/reviews/paths.yaml:5` |
| `POST /api/v1/reviews/reviews:search` | `searchReviews` | Поиск объектов типа Review | `app/modules/catalog/actions/search_reviews.go` | `public/api-docs/v1/reviews/paths.yaml:120` |

## Kafka

Подтверждённых Kafka-топиков, связанных с доменом, нет.
## Базы данных

- `reviews.reviews_svc_db` — reviews_reviews; DB_CONNECTION=pgsql (.env.example:18,21); владение подтверждено database/migrations.

## Ограничения

HTTP и Kafka — подтверждённые статические связи кода. Связи пользователей, UI, Files, внешних систем и БД — курируемый контекст (основания в таблице выше), не проверенные сетевые вызовы. Runtime, реальный трафик, деплой, очереди и внешние сервисы не проверялись. Неподтверждённые кандидаты — в [coverage](../sources/coverage.md).
