# Marketing — текущая архитектура Ensi

**Снимок:** 1.3 · **Дата наблюдения:** 2026-12-29. Это не ADR и не схема решения фичи. Полные ограничения — в [coverage](../sources/coverage.md), ревизии — в [manifest](../sources/manifest.json).

## Состав

- Состав домена в `platform.c4`: `marketing.marketing_svc`, `marketing.marketing_svc_db`
- Логические сервисы: Marketing.

## Контекстные и хранилищные связи

Это не подтверждённые сетевые вызовы: пользовательский контекст, файловые связи и владение БД.

| От | К | Подпись | Основание |
|---|---|---|---|
| `marketing.marketing_svc` | `marketing.marketing_svc_db` | Хранение данных | database/migrations; .env.example (DB_CONNECTION, DB_DATABASE) |

## HTTP-вызовы с доказательствами

### `backoffice.admin_gui_backend` → `marketing.marketing_svc`

| HTTP | operation | summary | Вызывающий репозиторий | Контракт получателя |
|---|---|---|---|---|
| `DELETE /api/v1/discounts/discounts/{id}` | `deleteDiscount` | Удаление объекта типа Discount | `app/Domain/Marketing/Actions/Discounts/DeleteDiscountAction.php` | `public/api-docs/v1/discounts/paths.yaml:79` |
| `DELETE /api/v1/discounts/discounts/{id}/products` | `deleteDiscountProducts` | Удаление заданных продуктов в скидке | `app/Domain/Marketing/Actions/ProductDiscounts/DeleteDiscountProductsAction.php` | `public/api-docs/v1/discounts/paths.yaml:179` |
| `DELETE /api/v1/promo-codes/promo-codes/{id}` | `deletePromoCode` | Удаление объекта типа PromoCode | `app/Domain/Marketing/Actions/PromoCodes/DeletePromoCodeAction.php` | `public/api-docs/v1/promo_codes/paths.yaml:78` |
| `GET /api/v1/discounts/discount-products/{id}` | `getDiscountProduct` | Получение объекта типа DiscountProduct | `app/Http/ApiV1/Modules/Marketing/Queries/DiscountProductsQuery.php` | `public/api-docs/v1/discounts/paths.yaml:207` |
| `GET /api/v1/discounts/discounts/{id}` | `getDiscount` | Получение объекта типа Discount | `app/Http/ApiV1/Modules/Marketing/Queries/DiscountsQuery.php` | `public/api-docs/v1/discounts/paths.yaml:30` |
| `GET /api/v1/promo-codes/promo-codes/{id}` | `getPromoCode` | Получение объекта типа PromoCode | `app/Http/ApiV1/Modules/Marketing/Queries/PromoCodesQuery.php` | `public/api-docs/v1/promo_codes/paths.yaml:30` |
| `PATCH /api/v1/discounts/discounts/{id}` | `patchDiscount` | Обновления части полей объекта типа Discount | `app/Domain/Marketing/Actions/Discounts/PatchDiscountAction.php` | `public/api-docs/v1/discounts/paths.yaml:51` |
| `PATCH /api/v1/promo-codes/promo-codes/{id}` | `patchPromoCode` | Обновления части полей объекта типа PromoCode | `app/Domain/Marketing/Actions/PromoCodes/PatchPromoCodeAction.php` | `public/api-docs/v1/promo_codes/paths.yaml:50` |
| `POST /api/v1/discounts/discount-products:search` | `searchDiscountProducts` | Поиск объектов типа DiscountProduct | `app/Http/ApiV1/Modules/Marketing/Queries/DiscountProductsQuery.php` | `public/api-docs/v1/discounts/paths.yaml:228` |
| `POST /api/v1/discounts/discounts` | `createDiscount` | Создание объекта типа Discount | `app/Domain/Marketing/Actions/Discounts/CreateDiscountAction.php` | `public/api-docs/v1/discounts/paths.yaml:5` |
| `POST /api/v1/discounts/discounts/{id}/products` | `patchDiscountProducts` | Обновление только заданных продуктов в скидке | `app/Domain/Marketing/Actions/ProductDiscounts/PatchDiscountProductsAction.php` | `public/api-docs/v1/discounts/paths.yaml:151` |
| `POST /api/v1/discounts/discounts:mass-status-update` | `massDiscountsStatusUpdate` | Массовое обновление статусов для объектов типа Discount | `app/Domain/Marketing/Actions/Discounts/MassStatusUpdateAction.php` | `public/api-docs/v1/discounts/paths.yaml:125` |
| `POST /api/v1/discounts/discounts:search` | `searchDiscounts` | Поиск объектов типа Discount | `app/Http/ApiV1/Modules/Marketing/Queries/DiscountsQuery.php` | `public/api-docs/v1/discounts/paths.yaml:101` |
| `POST /api/v1/promo-codes/promo-codes` | `createPromoCode` | Создание объекта типа PromoCode | `app/Domain/Marketing/Actions/PromoCodes/CreatePromoCodeAction.php` | `public/api-docs/v1/promo_codes/paths.yaml:5` |
| `POST /api/v1/promo-codes/promo-codes:search` | `searchPromoCodes` | Поиск объектов типа PromoCode | `app/Http/ApiV1/Modules/Marketing/Queries/PromoCodesQuery.php` | `public/api-docs/v1/promo_codes/paths.yaml:100` |
### `catalog.catalog_cache` → `marketing.marketing_svc`

| HTTP | operation | summary | Вызывающий репозиторий | Контракт получателя |
|---|---|---|---|---|
| `POST /api/v1/calculators/catalog` | `calculateCatalog` | Рассчитать скидки для каталога | `app/modules/discounts/actions/calculate_discounts.go` | `public/api-docs/v1/calculators/paths.yaml:5` |
### `catalog.feed` → `marketing.marketing_svc`

| HTTP | operation | summary | Вызывающий репозиторий | Контракт получателя |
|---|---|---|---|---|
| `POST /api/v1/calculators/catalog` | `calculateCatalog` | Рассчитать скидки для каталога | `app/Domain/Discounts/Actions/CalculateDiscountsAction.php` | `public/api-docs/v1/calculators/paths.yaml:5` |
### `orders.baskets` → `marketing.marketing_svc`

| HTTP | operation | summary | Вызывающий репозиторий | Контракт получателя |
|---|---|---|---|---|
| `POST /api/v1/calculators/checkout` | `calculateCheckout` | Рассчитать скидки для чекаута | `app/Domain/Baskets/Actions/Calculators/Stages/LoadProductInfoAction.php` | `public/api-docs/v1/calculators/paths.yaml:31` |
| `POST /api/v1/promo-codes/promo-codes:check` | `checkPromoCode` | Проверка активности промокода | `app/Domain/Baskets/Actions/Basket/SetBasketPromoCodeAction.php` | `public/api-docs/v1/promo_codes/paths.yaml:125` |

## Kafka

### `marketing.command.discount-catalog-calculate.1`

- Публикуют: `marketing.marketing_svc` — `app/Domain/Kafka/Messages/Send/ModelEvent/DiscountCatalogCalculateMessage.php:23`
- Подтверждённых подписчиков в коде нет.

### `orders.fact.orders.1`

- Подписаны: `marketing.marketing_svc` — `app/Domain/Kafka/Actions/Listen/Orders/ListenOrderAction.php:11`, `config/kafka-consumer.php:17`
- Подтверждённых публикаторов в коде нет.

## Базы данных

- `marketing.marketing_svc_db` — marketing_marketing; DB_CONNECTION=pgsql (.env.example:15,18); владение подтверждено database/migrations.

## Ограничения

HTTP и Kafka — подтверждённые статические связи кода. Связи пользователей, UI, Files, внешних систем и БД — курируемый контекст (основания в таблице выше), не проверенные сетевые вызовы. Runtime, реальный трафик, деплой, очереди и внешние сервисы не проверялись. Неподтверждённые кандидаты — в [coverage](../sources/coverage.md).
