# Orders — текущая архитектура Ensi

**Снимок:** 1.3 · **Дата наблюдения:** 2026-12-29. Это не ADR и не схема решения фичи. Полные ограничения — в [coverage](../sources/coverage.md), ревизии — в [manifest](../sources/manifest.json).

## Состав

- Состав домена в `platform.c4`: `orders.baskets`, `orders.baskets_db`, `orders.oms`, `orders.oms_db`
- Логические сервисы: OMS, Baskets.
- Сервисы из списка Go/PHP показаны одним логическим элементом: выбранная Go-реализация из `sources/facts.json`; стек указан в `technology`. Признаков deprecated у PHP-реализаций в источниках не найдено (см. coverage).

## Контекстные и хранилищные связи

Это не подтверждённые сетевые вызовы: пользовательский контекст, файловые связи и владение БД.

| От | К | Подпись | Основание |
|---|---|---|---|
| `orders.oms` | `payment_gateway` | Оплата заказов | PROJECT-MAP.md:90; projects/ensi/model/birdview-relations.c4 |
| `orders.oms` | `files.files_cache` | Файлы заказов и возвратов | Storage::disk в app/Domain/Orders/Actions/Order/AttachOrderFileAction.php; app/Domain/Refunds/Actions/Refund/AttachRefundFileAction.php |
| `orders.oms` | `orders.oms_db` | Хранение данных | database/migrations; .env.example (DB_CONNECTION, DB_DATABASE) |
| `orders.baskets` | `orders.baskets_db` | Хранение данных | database/migrations; .env.example (DB_CONNECTION, DB_DATABASE) |

## HTTP-вызовы с доказательствами

### `backoffice.admin_gui_backend` → `orders.baskets`

| HTTP | operation | summary | Вызывающий репозиторий | Контракт получателя |
|---|---|---|---|---|
| `GET /api/v1/common/settings` | `searchSettings` | Получение всех параметров | `app/Http/ApiV1/Modules/Orders/Controllers/BasketsCommon/SettingsController.php` | `public/api-docs/v1/common/paths.yaml:5` |
| `PATCH /api/v1/common/settings` | `patchSettings` | Обновление параметров | `app/Domain/Orders/Actions/BasketsCommon/PatchSeveralSettingsAction.php` | `public/api-docs/v1/common/paths.yaml:24` |
| `POST /api/v1/baskets/basket-items:search` | `searchBasketItems` | Search for objects of the type BasketItem | `app/Http/ApiV1/Modules/Orders/Queries/Baskets/BasketItemsQuery.php` | `public/api-docs/v1/baskets/paths.yaml:106` |
| `POST /api/v1/baskets/baskets:search` | `searchBaskets` | Search for objects of the type Basket | `app/Http/ApiV1/Modules/Orders/Queries/Baskets/BasketsBasketsQuery.php` | `public/api-docs/v1/baskets/paths.yaml:80` |
### `backoffice.admin_gui_backend` → `orders.oms`

| HTTP | operation | summary | Вызывающий репозиторий | Контракт получателя |
|---|---|---|---|---|
| `DELETE /api/v1/orders/orders/{id}:delete-files` | `deleteOrderFiles` | Удалить прикрепленные файлы к заказу | `app/Domain/Orders/Actions/Orders/DeleteOrderFilesAction.php` | `resources/openapi/orders/paths.yaml:328` |
| `DELETE /api/v1/refunds/refunds/{id}:delete-files` | `deleteRefundFiles` | Удаление вложений для заявки на возврат | `app/Domain/Orders/Actions/Refunds/DeleteRefundFilesAction.php` | `resources/openapi/refunds/paths.yaml:201` |
| `GET /api/v1/common/settings` | `searchSettings` | Получение всех параметров | `app/Http/ApiV1/Modules/Orders/Controllers/OmsCommon/SettingsController.php` | `resources/openapi/common/paths.yaml:5` |
| `GET /api/v1/orders/orders/{id}` | `getOrder` | Получение объекта типа Order | `app/Http/ApiV1/Modules/Orders/Queries/Orders/OrdersQuery.php` | `resources/openapi/orders/paths.yaml:107` |
| `GET /api/v1/refunds/refund-reasons` | `getRefundReasons` | Получение объекта типа RefundReason | `app/Http/ApiV1/Modules/Orders/Controllers/Refunds/EnumsController.php` | `resources/openapi/refunds/paths.yaml:126` |
| `GET /api/v1/refunds/refunds/{id}` | `getRefund` | Получение объекта типа Refund | `app/Http/ApiV1/Modules/Orders/Queries/Refunds/RefundsQuery.php` | `resources/openapi/refunds/paths.yaml:53` |
| `PATCH /api/v1/common/settings` | `patchSettings` | Обновление параметров | `app/Domain/Orders/Actions/OmsCommon/PatchSeveralSettingsAction.php` | `resources/openapi/common/paths.yaml:24` |
| `PATCH /api/v1/orders/deliveries/{id}` | `patchDelivery` | Обновление части полей объекта типа Delivery | `app/Domain/Orders/Actions/Orders/PatchDeliveryAction.php` | `resources/openapi/orders/paths.yaml:52` |
| `PATCH /api/v1/orders/orders/{id}` | `patchOrder` | Обновление части полей объекта типа Order | `app/Domain/Orders/Actions/Orders/PatchOrderAction.php` | `resources/openapi/orders/paths.yaml:128` |
| `PATCH /api/v1/orders/shipments/{id}` | `patchShipment` | Обновление части полей объекта типа Shipment | `app/Domain/Orders/Actions/Orders/PatchShipmentAction.php` | `resources/openapi/orders/paths.yaml:425` |
| `PATCH /api/v1/refunds/refund-reasons/{id}` | `patchRefundReason` | Обновление части полей объекта типа RefundReason | `app/Domain/Orders/Actions/Refunds/PatchRefundReasonAction.php` | `resources/openapi/refunds/paths.yaml:143` |
| `PATCH /api/v1/refunds/refunds/{id}` | `patchRefund` | Обновление части полей объекта типа Refund | `app/Domain/Orders/Actions/Refunds/PatchRefundAction.php` | `resources/openapi/refunds/paths.yaml:74` |
| `POST /api/v1/orders/orders/{id}:add-order-items` | `addOrderItems` | Добавление OrderItems в заказ | `app/Domain/Orders/Actions/Orders/AddOrderItemAction.php` | `resources/openapi/orders/paths.yaml:485` |
| `POST /api/v1/orders/orders/{id}:attach-file` | `attachOrderFile` | Прикрепить файл к заказу | `app/Domain/Orders/Actions/Orders/AttachOrderFileAction.php` | `resources/openapi/orders/paths.yaml:292` |
| `POST /api/v1/orders/orders/{id}:change-delivery` | `changeOrderDelivery` | Обновление полей по доставке объекта типа Order | `app/Domain/Orders/Actions/Orders/ChangeOrderDeliveryAction.php` | `resources/openapi/orders/paths.yaml:236` |
| `POST /api/v1/orders/orders/{id}:change-order-items-qty` | `changeOrderItemQty` | Изменение количества OrderItem | `app/Domain/Orders/Actions/Orders/ChangeOrderItemQtyAction.php` | `resources/openapi/orders/paths.yaml:454` |
| `POST /api/v1/orders/orders/{id}:change-payment-method` | `changeOrderPaymentSystem` | Изменить систему оплаты заказа | `app/Domain/Orders/Actions/Orders/ChangeOrderPaymentSystemAction.php` | `resources/openapi/orders/paths.yaml:207` |
| `POST /api/v1/orders/orders/{id}:delete-order-items` | `deleteOrderItems` | Удаление OrderItems из заказа | `app/Domain/Orders/Actions/Orders/DeleteOrderItemAction.php` | `resources/openapi/orders/paths.yaml:516` |
| `POST /api/v1/orders/orders:search` | `searchOrders` | Поиск объектов типа Order | `app/Domain/Orders/ProtectedFiles/OrderFileLoader.php`, `app/Http/ApiV1/Modules/Orders/Queries/Orders/OrdersQuery.php` | `resources/openapi/orders/paths.yaml:81` |
| `POST /api/v1/orders/shipments:search` | `searchShipments` | Поиск объектов типа Shipment | `app/Http/ApiV1/Modules/Logistic/Queries/CargoOrders/CargoQuery.php` | `resources/openapi/orders/paths.yaml:380` |
| `POST /api/v1/refunds/refund-reasons` | `createRefundReason` | Создание объекта типа RefundReason | `app/Domain/Orders/Actions/Refunds/CreateRefundReasonAction.php` | `resources/openapi/refunds/paths.yaml:103` |
| `POST /api/v1/refunds/refunds` | `createRefund` | Создание объекта типа Refund | `app/Domain/Orders/Actions/Refunds/CreateRefundAction.php` | `resources/openapi/refunds/paths.yaml:5` |
| `POST /api/v1/refunds/refunds/{id}:attach-file` | `attachRefundFile` | Загрузка вложения для заявки на возврат | `app/Domain/Orders/Actions/Refunds/AttachRefundFileAction.php` | `resources/openapi/refunds/paths.yaml:172` |
| `POST /api/v1/refunds/refunds:search` | `searchRefunds` | Поиск объектов типа Refund | `app/Domain/Orders/ProtectedFiles/RefundFileLoader.php`, `app/Http/ApiV1/Modules/Orders/Queries/Refunds/RefundsQuery.php` | `resources/openapi/refunds/paths.yaml:29` |
### `communication.communication_svc` → `orders.oms`

| HTTP | operation | summary | Вызывающий репозиторий | Контракт получателя |
|---|---|---|---|---|
| `GET /api/v1/orders/orders/{id}` | `getOrder` | Получение объекта типа Order | `app/Domain/Events/Actions/Orders/AdminOrderMailNotify.php` | `resources/openapi/orders/paths.yaml:107` |
| `POST /api/v1/orders/deliveries:search` | `searchDeliveries` | Поиск объектов типа Delivery | `app/Domain/Templates/Loaders/DeliveryLoader.php` | `resources/openapi/orders/paths.yaml:5` |
| `POST /api/v1/orders/orders:search` | `searchOrders` | Поиск объектов типа Order | `app/Domain/Templates/Loaders/OrderLoader.php` | `resources/openapi/orders/paths.yaml:81` |
### `customers.crm` → `orders.oms`

| HTTP | operation | summary | Вызывающий репозиторий | Контракт получателя |
|---|---|---|---|---|
| `GET /api/v1/orders/orders/{id}` | `getOrder` | Получение объекта типа Order | `app/Domain/Kafka/Actions/Listen/ListenOrderAction.php` | `resources/openapi/orders/paths.yaml:107` |
| `POST /api/v1/orders/orders:search` | `searchOrders` | Поиск объектов типа Order | `app/Domain/Customers/Actions/SyncPreferenceAction.php` | `resources/openapi/orders/paths.yaml:81` |
### `customers.customers_svc` → `orders.oms`

| HTTP | operation | summary | Вызывающий репозиторий | Контракт получателя |
|---|---|---|---|---|
| `POST /api/v1/common/customer-personal-data:delete` | `deleteCustomerPersonalData` | Удаление персональных данных покупателя в OMS | `app/Domain/Customers/Actions/Customers/DeletePersonalDataAction.php` | `resources/openapi/common/paths.yaml:77` |
### `logistic.logistic_svc` → `orders.oms`

| HTTP | operation | summary | Вызывающий репозиторий | Контракт получателя |
|---|---|---|---|---|
| `GET /api/v1/orders/orders/{id}` | `getOrder` | Получение объекта типа Order | `app/Domain/Kafka/Messages/Listen/Dtos/DeliveryDto.php` | `resources/openapi/orders/paths.yaml:107` |
| `POST /api/v1/orders/orders:search` | `searchOrders` | Поиск объектов типа Order | `app/Domain/DeliveryOrders/Actions/DeliveryOrder/MigrateCustomerIdToDeliveryOrderAction.php` | `resources/openapi/orders/paths.yaml:81` |
### `orders.baskets` → `catalog.catalog_cache`

| HTTP | operation | summary | Вызывающий репозиторий | Контракт получателя |
|---|---|---|---|---|
| `POST /api/v1/elastic-offers/offers:search` | `searchElasticOffers` | Search for objects of Offers | `app/Domain/Baskets/Actions/Calculators/Stages/LoadProductInfoAction.php` | `resources/openapi/elastic_offers/paths.yaml:5` |
### `orders.baskets` → `catalog.offers`

| HTTP | operation | summary | Вызывающий репозиторий | Контракт получателя |
|---|---|---|---|---|
| `POST /api/v1/offers/offers:search` | `searchOffers` | Поиск офферов, удовлетворяющих фильтру | `app/Domain/Baskets/Actions/Calculators/Stages/LoadProductInfoAction.php`, `app/Domain/Baskets/Actions/SetItems/Stages/LoadProductInfoAction.php` | `public/api-docs/v1/offers/paths.yaml:47` |
### `orders.baskets` → `catalog.pim`

| HTTP | operation | summary | Вызывающий репозиторий | Контракт получателя |
|---|---|---|---|---|
| `POST /api/v1/products/published:search` | `searchProducts` | Search for objects of Product | `app/Domain/Baskets/Actions/SetItems/Stages/LoadProductInfoAction.php` | `resources/openapi/products/paths.yaml:421` |
### `orders.baskets` → `marketing.marketing_svc`

| HTTP | operation | summary | Вызывающий репозиторий | Контракт получателя |
|---|---|---|---|---|
| `POST /api/v1/calculators/checkout` | `calculateCheckout` | Рассчитать скидки для чекаута | `app/Domain/Baskets/Actions/Calculators/Stages/LoadProductInfoAction.php` | `public/api-docs/v1/calculators/paths.yaml:31` |
| `POST /api/v1/promo-codes/promo-codes:check` | `checkPromoCode` | Проверка активности промокода | `app/Domain/Baskets/Actions/Basket/SetBasketPromoCodeAction.php` | `public/api-docs/v1/promo_codes/paths.yaml:125` |
### `orders.baskets` → `orders.oms`

| HTTP | operation | summary | Вызывающий репозиторий | Контракт получателя |
|---|---|---|---|---|
| `GET /api/v1/orders/orders/{id}` | `getOrder` | Получение объекта типа Order | `app/Domain/Kafka/Actions/Listen/ListenOrderAction.php` | `resources/openapi/orders/paths.yaml:107` |
### `orders.oms` → `catalog.offers`

| HTTP | operation | summary | Вызывающий репозиторий | Контракт получателя |
|---|---|---|---|---|
| `POST /api/v1/offers/offers:search` | `searchOffers` | Поиск офферов, удовлетворяющих фильтру | `app/modules/orders/actions/load_order_catalog.go` | `public/api-docs/v1/offers/paths.yaml:47` |
| `POST /api/v1/stocks/stocks:reserve` | `reserveStocks` | Резервирование стоков | `app/modules/orders/actions/commit_order_steps.go` | `public/api-docs/v1/stocks/paths.yaml:47` |
### `orders.oms` → `catalog.pim`

| HTTP | operation | summary | Вызывающий репозиторий | Контракт получателя |
|---|---|---|---|---|
| `POST /api/v1/products/published:search` | `searchProducts` | Search for objects of Product | `app/modules/orders/actions/load_order_catalog.go` | `resources/openapi/products/paths.yaml:421` |
### `sales_channels.customer_api_gateway` → `orders.baskets`

| HTTP | operation | summary | Вызывающий репозиторий | Контракт получателя |
|---|---|---|---|---|
| `DELETE /api/v1/baskets/baskets/customer:delete` | `deleteBasketCustomer` | Delete the user's current basket | `app/modules/baskets/actions/delete_basket.go` | `public/api-docs/v1/baskets/paths.yaml:55` |
| `POST /api/v1/baskets/baskets/calculate:promo-code` | `setBasketCalculatePromoCode` | Установить промокод | `app/modules/baskets/actions/set_basket_promo_code.go` | `public/api-docs/v1/basket_calculators/paths.yaml:33` |
| `POST /api/v1/baskets/baskets/calculate:search-one` | `searchBasketCalculate` | Получить полную информацию о корзине пользователя | `app/modules/baskets/actions/get_current_basket.go`, `app/modules/orders/actions/commit_order.go` | `public/api-docs/v1/basket_calculators/paths.yaml:5` |
| `POST /api/v1/baskets/baskets/customer:set-item` | `setBasketCustomerItem` | Set the product in the user's basket | `app/modules/baskets/actions/set_basket_items.go` | `public/api-docs/v1/baskets/paths.yaml:5` |
### `sales_channels.customer_api_gateway` → `orders.oms`

| HTTP | operation | summary | Вызывающий репозиторий | Контракт получателя |
|---|---|---|---|---|
| `GET /api/v1/orders/orders/{id}` | `getOrder` | Получение объекта типа Order | `app/modules/orders/actions/get_qr_image.go` | `resources/openapi/orders/paths.yaml:107` |
| `POST /api/v1/orders/orders:commit` | `commitOrder` | Оформить заказ | `app/modules/orders/actions/commit_order.go` | `resources/openapi/orders/paths.yaml:355` |
| `POST /api/v1/orders/orders:search` | `searchOrders` | Поиск объектов типа Order | `app/modules/orders/actions/get_customer_order.go`, `app/modules/orders/actions/get_order.go`, `app/modules/orders/actions/search_customer_orders.go` | `resources/openapi/orders/paths.yaml:81` |

## Kafka

### `logistic.fact.delivery-orders.1`

- Подписаны: `orders.oms` — `app/modules/orders/kafka/messages.go:15`, `bootstrap/kafka.go:14`
- Подтверждённых публикаторов в коде нет.

### `orders.fact.deliveries.1`

- Публикуют: `orders.oms` — `app/modules/orders/commands/test.go:53`, `app/modules/orders/kafka/events.go:84`, `app/modules/orders/kafka/messages.go:14`
- Подтверждённых подписчиков в коде нет.

### `orders.fact.orders.1`

- Публикуют: `orders.oms` — `app/modules/orders/kafka/events.go:60`, `app/modules/orders/kafka/messages.go:13`
- Подписаны: `orders.baskets` — `app/Domain/Kafka/Actions/Listen/ListenOrderAction.php:13`, `config/kafka-consumer.php:16`

## Базы данных

- `orders.oms_db` — orders_oms; DB_CONNECTION=postgres (.env.example:46,49); владение подтверждено database/migrations.
- `orders.baskets_db` — orders_baskets; DB_CONNECTION=pgsql (.env.example:15,18); владение подтверждено database/migrations.

## Ограничения

HTTP и Kafka — подтверждённые статические связи кода. Связи пользователей, UI, Files, внешних систем и БД — курируемый контекст (основания в таблице выше), не проверенные сетевые вызовы. Runtime, реальный трафик, деплой, очереди и внешние сервисы не проверялись. Неподтверждённые кандидаты — в [coverage](../sources/coverage.md).
