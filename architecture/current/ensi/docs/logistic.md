# Logistic — текущая архитектура Ensi

**Снимок:** 1.3 · **Дата наблюдения:** 2026-12-29. Это не ADR и не схема решения фичи. Полные ограничения — в [coverage](../sources/coverage.md), ревизии — в [manifest](../sources/manifest.json).

## Состав

- Состав домена в `platform.c4`: `logistic.logistic_svc`, `logistic.logistic_svc_db`
- Логические сервисы: Logistic.

## Контекстные и хранилищные связи

Это не подтверждённые сетевые вызовы: пользовательский контекст, файловые связи и владение БД.

| От | К | Подпись | Основание |
|---|---|---|---|
| `logistic.logistic_svc` | `delivery_services` | Заказы на доставку | PROJECT-MAP.md:90; projects/ensi/model/birdview-relations.c4 |
| `logistic.logistic_svc` | `files.files_cache` | Документы доставки | Storage::disk в app/Domain/DeliveryServices/Actions/DeliveryServiceDocument/SaveDeliveryServiceDocumentFileAction.php |
| `logistic.logistic_svc` | `logistic.logistic_svc_db` | Хранение данных | database/migrations; .env.example (DB_CONNECTION, DB_DATABASE) |

## HTTP-вызовы с доказательствами

### `backoffice.admin_gui_backend` → `logistic.logistic_svc`

| HTTP | operation | summary | Вызывающий репозиторий | Контракт получателя |
|---|---|---|---|---|
| `DELETE /api/v1/delivery-kpis/delivery-kpi-ct/{sellerId}` | `deleteDeliveryKpiCt` | Удаление объекта типа DeliveryKpiCt | `app/Domain/Logistic/Actions/DeliveryKpis/DeleteDeliveryKpiCtAction.php` | `public/api-docs/v1/delivery-kpis/paths.yaml:169` |
| `DELETE /api/v1/delivery-kpis/delivery-kpi-ppt/{sellerId}` | `deleteDeliveryKpiPpt` | Удаление объекта типа DeliveryKpiPpt | `app/Domain/Logistic/Actions/DeliveryKpis/DeleteDeliveryKpiPptAction.php` | `public/api-docs/v1/delivery-kpis/paths.yaml:312` |
| `DELETE /api/v1/delivery-prices/delivery-prices/{id}` | `deleteDeliveryPrice` | Удаление объекта типа DeliveryPrice | `app/Domain/Logistic/Actions/DeliveryPrices/DeleteDeliveryPriceAction.php` | `public/api-docs/v1/delivery-prices/paths.yaml:82` |
| `DELETE /api/v1/delivery-services/delivery-service-documents/{id}` | `deleteDeliveryServiceDocument` | Удаление объекта типа DeliveryServiceDocument | `app/Domain/Logistic/Actions/DeliveryServiceDocuments/DeleteDeliveryServiceDocumentAction.php` | `public/api-docs/v1/delivery-services/paths.yaml:240` |
| `DELETE /api/v1/delivery-services/delivery-service-managers/{id}` | `deleteDeliveryServiceManager` | Удаление объекта типа DeliveryServiceManager | `app/Domain/Logistic/Actions/DeliveryServiceManagers/DeleteDeliveryServiceManagerAction.php` | `public/api-docs/v1/delivery-services/paths.yaml:442` |
| `DELETE /api/v1/geos/federal-districts/{id}` | `deleteFederalDistrict` | Удаление объекта типа FederalDistrict | `app/Domain/Logistic/Actions/Geos/DeleteFederalDistrictAction.php` | `public/api-docs/v1/geos/paths.yaml:181` |
| `DELETE /api/v1/geos/regions/{id}` | `deleteRegion` | Удаление объекта типа Region | `app/Domain/Logistic/Actions/Geos/DeleteRegionAction.php` | `public/api-docs/v1/geos/paths.yaml:329` |
| `GET /api/v1/delivery-kpis/delivery-kpi` | `getDeliveryKpi` | Получение объекта типа DeliveryKpi | `app/Http/ApiV1/Modules/Logistic/Queries/DeliveryKpis/DeliveryKpiQuery.php` | `public/api-docs/v1/delivery-kpis/paths.yaml:5` |
| `GET /api/v1/delivery-kpis/delivery-kpi-ct/{sellerId}` | `getDeliveryKpiCt` | Получение объекта типа DeliveryKpiCt | `app/Http/ApiV1/Modules/Logistic/Queries/DeliveryKpis/DeliveryKpiCtQuery.php` | `public/api-docs/v1/delivery-kpis/paths.yaml:99` |
| `GET /api/v1/delivery-kpis/delivery-kpi-ppt/{sellerId}` | `getDeliveryKpiPpt` | Получение объекта типа DeliveryKpiPpt | `app/Http/ApiV1/Modules/Logistic/Queries/DeliveryKpis/DeliveryKpiPptQuery.php` | `public/api-docs/v1/delivery-kpis/paths.yaml:242` |
| `GET /api/v1/delivery-prices/delivery-prices/{id}` | `getDeliveryPrice` | Получение объекта типа DeliveryPrice | `app/Http/ApiV1/Modules/Logistic/Queries/DeliveryPrices/DeliveryPricesQuery.php` | `public/api-docs/v1/delivery-prices/paths.yaml:31` |
| `GET /api/v1/delivery-services/delivery-service-documents/{id}` | `getDeliveryServiceDocument` | Получение объекта типа DeliveryServiceDocument | `app/Domain/Logistic/ProtectedFiles/DeliveryServiceDocumentFileLoader.php`, `app/Http/ApiV1/Modules/Logistic/Queries/DeliveryServices/DeliveryServiceDocumentsQuery.php` | `public/api-docs/v1/delivery-services/paths.yaml:191` |
| `GET /api/v1/delivery-services/delivery-service-managers/{id}` | `getDeliveryServiceManager` | Получение объекта типа DeliveryServiceManager | `app/Http/ApiV1/Modules/Logistic/Queries/DeliveryServices/DeliveryServiceManagersQuery.php` | `public/api-docs/v1/delivery-services/paths.yaml:393` |
| `GET /api/v1/delivery-services/delivery-services/{id}` | `getDeliveryService` | Получение объекта типа DeliveryService | `app/Http/ApiV1/Modules/Logistic/Queries/DeliveryServices/DeliveryServicesQuery.php` | `public/api-docs/v1/delivery-services/paths.yaml:5` |
| `GET /api/v1/geos/federal-districts/{id}` | `getFederalDistrict` | Получение объекта типа FederalDistrict | `app/Http/ApiV1/Modules/Logistic/Queries/Geos/FederalDistrictsQuery.php` | `public/api-docs/v1/geos/paths.yaml:132` |
| `GET /api/v1/geos/points/{id}` | `getPoint` | Получение объекта типа Point | `app/Http/ApiV1/Modules/Logistic/Queries/DeliveryServices/PointsQuery.php` | `public/api-docs/v1/geos/paths.yaml:5` |
| `GET /api/v1/geos/regions/{id}` | `getRegion` | Получение объекта типа Region | `app/Http/ApiV1/Modules/Logistic/Queries/Geos/RegionsQuery.php` | `public/api-docs/v1/geos/paths.yaml:280` |
| `PATCH /api/v1/cargo-orders/cargo/{id}` | `patchCargo` | Обновить данные по грузу | `app/Domain/Logistic/Actions/CargoOrders/PatchCargoAction.php` | `public/api-docs/v1/cargo-orders/paths.yaml:55` |
| `PATCH /api/v1/delivery-kpis/delivery-kpi` | `patchDeliveryKpi` | Обновления части полей объекта типа DeliveryKpi | `app/Domain/Logistic/Actions/DeliveryKpis/PatchDeliveryKpiAction.php` | `public/api-docs/v1/delivery-kpis/paths.yaml:23` |
| `PATCH /api/v1/delivery-kpis/delivery-kpi-ct/{sellerId}` | `patchDeliveryKpiCt` | Замена объекта типа DeliveryKpiCt | `app/Domain/Logistic/Actions/DeliveryKpis/PatchDeliveryKpiCtAction.php` | `public/api-docs/v1/delivery-kpis/paths.yaml:143` |
| `PATCH /api/v1/delivery-kpis/delivery-kpi-ppt/{sellerId}` | `patchDeliveryKpiPpt` | Замена объекта типа DeliveryKpiPpt | `app/Domain/Logistic/Actions/DeliveryKpis/PatchDeliveryKpiPptAction.php` | `public/api-docs/v1/delivery-kpis/paths.yaml:286` |
| `PATCH /api/v1/delivery-prices/delivery-prices/{id}` | `patchDeliveryPrice` | Обновления части полей объекта типа DeliveryPrice | `app/Domain/Logistic/Actions/DeliveryPrices/PatchDeliveryPriceAction.php` | `public/api-docs/v1/delivery-prices/paths.yaml:54` |
| `PATCH /api/v1/delivery-services/delivery-service-documents/{id}` | `patchDeliveryServiceDocument` | Обновления части полей объекта типа DeliveryServiceDocument | `app/Domain/Logistic/Actions/DeliveryServiceDocuments/PatchDeliveryServiceDocumentAction.php` | `public/api-docs/v1/delivery-services/paths.yaml:212` |
| `PATCH /api/v1/delivery-services/delivery-service-managers/{id}` | `patchDeliveryServiceManager` | Обновления части полей объекта типа DeliveryServiceManager | `app/Domain/Logistic/Actions/DeliveryServiceManagers/PatchDeliveryServiceManagerAction.php` | `public/api-docs/v1/delivery-services/paths.yaml:414` |
| `PATCH /api/v1/delivery-services/delivery-services/{id}` | `patchDeliveryService` | Обновления части полей объекта типа DeliveryService | `app/Domain/Logistic/Actions/DeliveryServices/PatchDeliveryServiceAction.php` | `public/api-docs/v1/delivery-services/paths.yaml:26` |
| `PATCH /api/v1/geos/federal-districts/{id}` | `patchFederalDistrict` | Обновления части полей объекта типа FederalDistrict | `app/Domain/Logistic/Actions/Geos/PatchFederalDistrictAction.php` | `public/api-docs/v1/geos/paths.yaml:153` |
| `PATCH /api/v1/geos/points/{id}` | `patchPoint` | Обновления части полей объекта типа Point | `app/Domain/Logistic/Actions/DeliveryServices/PatchPointAction.php` | `public/api-docs/v1/geos/paths.yaml:26` |
| `PATCH /api/v1/geos/regions/{id}` | `patchRegion` | Обновления части полей объекта типа Region | `app/Domain/Logistic/Actions/Geos/PatchRegionAction.php` | `public/api-docs/v1/geos/paths.yaml:301` |
| `POST /api/v1/cargo-orders/cargo-orders/{id}:cancel` | `cancelCargoOrder` | Отменить заказ на забор груза | `app/Domain/Logistic/Actions/CargoOrders/CancelCargoOrderAction.php` | `public/api-docs/v1/cargo-orders/paths.yaml:5` |
| `POST /api/v1/cargo-orders/cargo-orders:search` | `searchCargoOrders` | Поиск заказов на забор груза | `app/Http/ApiV1/Modules/Logistic/Queries/CargoOrders/CargoOrdersQuery.php` | `public/api-docs/v1/cargo-orders/paths.yaml:28` |
| `POST /api/v1/cargo-orders/cargo/{id}:cancel` | `cancelCargo` | Отмена груза | `app/Domain/Logistic/Actions/CargoOrders/CancelCargoAction.php` | `public/api-docs/v1/cargo-orders/paths.yaml:85` |
| `POST /api/v1/cargo-orders/cargo:search` | `searchCargo` | Поиск грузов | `app/Http/ApiV1/Modules/Logistic/Queries/CargoOrders/CargoQuery.php` | `public/api-docs/v1/cargo-orders/paths.yaml:108` |
| `POST /api/v1/delivery-kpis/delivery-kpi-ct/{sellerId}` | `createDeliveryKpiCt` | Создание объекта типа DeliveryKpiCt | `app/Domain/Logistic/Actions/DeliveryKpis/CreateDeliveryKpiCtAction.php` | `public/api-docs/v1/delivery-kpis/paths.yaml:117` |
| `POST /api/v1/delivery-kpis/delivery-kpi-ct:search` | `searchDeliveryKpiCts` | Поиск объектов типа DeliveryKpiCt | `app/Http/ApiV1/Modules/Logistic/Queries/DeliveryKpis/DeliveryKpiCtQuery.php` | `public/api-docs/v1/delivery-kpis/paths.yaml:49` |
| `POST /api/v1/delivery-kpis/delivery-kpi-ct:search-one` | `searchOneDeliveryKpiCt` | Поиск объекта типа DeliveryKpiCt | `app/Http/ApiV1/Modules/Logistic/Queries/DeliveryKpis/DeliveryKpiCtQuery.php` | `public/api-docs/v1/delivery-kpis/paths.yaml:74` |
| `POST /api/v1/delivery-kpis/delivery-kpi-ppt/{sellerId}` | `createDeliveryKpiPpt` | Создание объекта типа DeliveryKpiPpt | `app/Domain/Logistic/Actions/DeliveryKpis/CreateDeliveryKpiPptAction.php` | `public/api-docs/v1/delivery-kpis/paths.yaml:260` |
| `POST /api/v1/delivery-kpis/delivery-kpi-ppt:search` | `searchDeliveryKpiPpts` | Поиск объектов типа DeliveryKpiPpt | `app/Http/ApiV1/Modules/Logistic/Queries/DeliveryKpis/DeliveryKpiPptQuery.php` | `public/api-docs/v1/delivery-kpis/paths.yaml:192` |
| `POST /api/v1/delivery-kpis/delivery-kpi-ppt:search-one` | `searchOneDeliveryKpiPpt` | Поиск объекта типа DeliveryKpiPpt | `app/Http/ApiV1/Modules/Logistic/Queries/DeliveryKpis/DeliveryKpiPptQuery.php` | `public/api-docs/v1/delivery-kpis/paths.yaml:217` |
| `POST /api/v1/delivery-prices/delivery-prices` | `createDeliveryPrice` | Создание объекта типа DeliveryPrice | `app/Domain/Logistic/Actions/DeliveryPrices/CreateDeliveryPriceAction.php` | `public/api-docs/v1/delivery-prices/paths.yaml:5` |
| `POST /api/v1/delivery-prices/delivery-prices:search` | `searchDeliveryPrices` | Поиск объектов типа DeliveryPrice | `app/Http/ApiV1/Modules/Logistic/Queries/DeliveryPrices/DeliveryPricesQuery.php` | `public/api-docs/v1/delivery-prices/paths.yaml:105` |
| `POST /api/v1/delivery-prices/delivery-prices:search-one` | `searchDeliveryPrice` | Поиск объекта типа DeliveryPrice | `app/Http/ApiV1/Modules/Logistic/Queries/DeliveryPrices/DeliveryPricesQuery.php` | `public/api-docs/v1/delivery-prices/paths.yaml:132` |
| `POST /api/v1/delivery-services/delivery-service-documents` | `createDeliveryServiceDocument` | Создание объекта типа DeliveryServiceDocument | `app/Domain/Logistic/Actions/DeliveryServiceDocuments/CreateDeliveryServiceDocumentAction.php` | `public/api-docs/v1/delivery-services/paths.yaml:165` |
| `POST /api/v1/delivery-services/delivery-service-documents/{id}:delete-file` | `deleteDeliveryServiceDocumentFile` | Удаление файла с документом службы доставки | `app/Domain/Logistic/Actions/DeliveryServiceDocuments/DeleteDeliveryServiceDocumentFileAction.php` | `public/api-docs/v1/delivery-services/paths.yaml:292` |
| `POST /api/v1/delivery-services/delivery-service-documents/{id}:upload-file` | `uploadDeliveryServiceDocumentFile` | Загрузка файла с документом службы доставки | `app/Domain/Logistic/Actions/DeliveryServiceDocuments/SaveDeliveryServiceDocumentFileAction.php` | `public/api-docs/v1/delivery-services/paths.yaml:263` |
| `POST /api/v1/delivery-services/delivery-service-documents:search` | `searchDeliveryServiceDocuments` | Поиск объектов типа DeliveryServiceDocument | `app/Http/ApiV1/Modules/Logistic/Queries/DeliveryServices/DeliveryServiceDocumentsQuery.php` | `public/api-docs/v1/delivery-services/paths.yaml:317` |
| `POST /api/v1/delivery-services/delivery-service-documents:search-one` | `searchDeliveryServiceDocument` | Поиск объекта типа DeliveryServiceDocument | `app/Http/ApiV1/Modules/Logistic/Queries/DeliveryServices/DeliveryServiceDocumentsQuery.php` | `public/api-docs/v1/delivery-services/paths.yaml:342` |
| `POST /api/v1/delivery-services/delivery-service-managers` | `createDeliveryServiceManager` | Создание объекта типа DeliveryServiceManager | `app/Domain/Logistic/Actions/DeliveryServiceManagers/CreateDeliveryServiceManagerAction.php` | `public/api-docs/v1/delivery-services/paths.yaml:367` |
| `POST /api/v1/delivery-services/delivery-service-managers:search` | `searchDeliveryServiceManagers` | Поиск объектов типа DeliveryServiceManager | `app/Http/ApiV1/Modules/Logistic/Queries/DeliveryServices/DeliveryServiceManagersQuery.php` | `public/api-docs/v1/delivery-services/paths.yaml:464` |
| `POST /api/v1/delivery-services/delivery-service-managers:search-one` | `searchDeliveryServiceManager` | Поиск объекта типа DeliveryServiceManager | `app/Http/ApiV1/Modules/Logistic/Queries/DeliveryServices/DeliveryServiceManagersQuery.php` | `public/api-docs/v1/delivery-services/paths.yaml:488` |
| `POST /api/v1/delivery-services/delivery-services/{id}:add-payment-methods` | `addPaymentMethodsToDeliveryService` | Добавление доступных способов оплаты службе доставки | `app/Domain/Logistic/Actions/DeliveryServices/AddPaymentMethodsToDeliveryServiceAction.php` | `public/api-docs/v1/delivery-services/paths.yaml:106` |
| `POST /api/v1/delivery-services/delivery-services/{id}:delete-payment-method` | `deletePaymentMethodFromDeliveryService` | Удаление доступного способа оплаты у службы доставки | `app/Domain/Logistic/Actions/DeliveryServices/DeletePaymentMethodFromDeliveryServiceAction.php` | `public/api-docs/v1/delivery-services/paths.yaml:135` |
| `POST /api/v1/delivery-services/delivery-services:search` | `searchDeliveryServices` | Поиск объектов типа DeliveryService | `app/Http/ApiV1/Modules/Logistic/Queries/DeliveryServices/DeliveryServicesQuery.php` | `public/api-docs/v1/delivery-services/paths.yaml:56` |
| `POST /api/v1/delivery-services/delivery-services:search-one` | `searchOneDeliveryService` | Поиск объекта типа DeliveryService | `app/Http/ApiV1/Modules/Logistic/Queries/DeliveryServices/DeliveryServicesQuery.php` | `public/api-docs/v1/delivery-services/paths.yaml:81` |
| `POST /api/v1/geos/federal-districts` | `createFederalDistrict` | Создание объекта типа FederalDistrict | `app/Domain/Logistic/Actions/Geos/CreateFederalDistrictAction.php` | `public/api-docs/v1/geos/paths.yaml:106` |
| `POST /api/v1/geos/federal-districts:search` | `searchFederalDistricts` | Поиск объектов типа FederalDistrict | `app/Http/ApiV1/Modules/Logistic/Queries/Geos/FederalDistrictsQuery.php` | `public/api-docs/v1/geos/paths.yaml:204` |
| `POST /api/v1/geos/federal-districts:search-one` | `searchFederalDistrict` | Поиск объекта типа FederalDistrict | `app/Http/ApiV1/Modules/Logistic/Queries/Geos/FederalDistrictsQuery.php` | `public/api-docs/v1/geos/paths.yaml:229` |
| `POST /api/v1/geos/points:search` | `searchPoints` | Поиск пунктов приема/выдачи товара | `app/Http/ApiV1/Modules/Logistic/Queries/DeliveryServices/PointsQuery.php` | `public/api-docs/v1/geos/paths.yaml:56` |
| `POST /api/v1/geos/regions` | `createRegion` | Создание объекта типа Region | `app/Domain/Logistic/Actions/Geos/CreateRegionAction.php` | `public/api-docs/v1/geos/paths.yaml:254` |
| `POST /api/v1/geos/regions:search` | `searchRegions` | Поиск объектов типа Region | `app/Http/ApiV1/Modules/Logistic/Queries/Geos/RegionsQuery.php` | `public/api-docs/v1/geos/paths.yaml:352` |
| `POST /api/v1/geos/regions:search-one` | `searchRegion` | Поиск объекта типа Region | `app/Http/ApiV1/Modules/Logistic/Queries/Geos/RegionsQuery.php` | `public/api-docs/v1/geos/paths.yaml:377` |
### `backoffice.seller_gui_backend` → `logistic.logistic_svc`

| HTTP | operation | summary | Вызывающий репозиторий | Контракт получателя |
|---|---|---|---|---|
| `GET /api/v1/delivery-services/delivery-services/{id}` | `getDeliveryService` | Получение объекта типа DeliveryService | `app/Http/ApiV1/Modules/Logistic/Queries/DeliveryServices/DeliveryServicesQuery.php` | `public/api-docs/v1/delivery-services/paths.yaml:5` |
| `POST /api/v1/delivery-services/delivery-services:search` | `searchDeliveryServices` | Поиск объектов типа DeliveryService | `app/Http/ApiV1/Modules/Logistic/Queries/DeliveryServices/DeliveryServicesQuery.php` | `public/api-docs/v1/delivery-services/paths.yaml:56` |
| `POST /api/v1/delivery-services/delivery-services:search-one` | `searchOneDeliveryService` | Поиск объекта типа DeliveryService | `app/Http/ApiV1/Modules/Logistic/Queries/DeliveryServices/DeliveryServicesQuery.php` | `public/api-docs/v1/delivery-services/paths.yaml:81` |
### `communication.communication_svc` → `logistic.logistic_svc`

| HTTP | operation | summary | Вызывающий репозиторий | Контракт получателя |
|---|---|---|---|---|
| `POST /api/v1/geos/points:search` | `searchPoints` | Поиск пунктов приема/выдачи товара | `app/Domain/Templates/Loaders/PointLoader.php` | `public/api-docs/v1/geos/paths.yaml:56` |
### `customers.customers_svc` → `logistic.logistic_svc`

| HTTP | operation | summary | Вызывающий репозиторий | Контракт получателя |
|---|---|---|---|---|
| `POST /api/v1/common/customer-personal-data:delete` | `deleteCustomerPersonalData` | Deleting customer's personal data in Logistic | `app/Domain/Customers/Actions/Customers/DeletePersonalDataAction.php` | `public/api-docs/v1/common/paths.yaml:31` |
### `logistic.logistic_svc` → `orders.oms`

| HTTP | operation | summary | Вызывающий репозиторий | Контракт получателя |
|---|---|---|---|---|
| `GET /api/v1/orders/orders/{id}` | `getOrder` | Получение объекта типа Order | `app/Domain/Kafka/Messages/Listen/Dtos/DeliveryDto.php` | `resources/openapi/orders/paths.yaml:107` |
| `POST /api/v1/orders/orders:search` | `searchOrders` | Поиск объектов типа Order | `app/Domain/DeliveryOrders/Actions/DeliveryOrder/MigrateCustomerIdToDeliveryOrderAction.php` | `resources/openapi/orders/paths.yaml:81` |
### `logistic.logistic_svc` → `units.bu`

| HTTP | operation | summary | Вызывающий репозиторий | Контракт получателя |
|---|---|---|---|---|
| `GET /api/v1/sellers/sellers/{id}` | `getSeller` | Get the object of Seller by id | `app/Domain/Kafka/Messages/Listen/Dtos/DeliveryDto.php` | `public/api-docs/v1/sellers/paths.yaml:31` |
| `GET /api/v1/stores/stores/{id}` | `getStore` | Получить информацию о складе | `app/Domain/Kafka/Messages/Listen/Dtos/DeliveryDto.php` | `public/api-docs/v1/stores/paths.yaml:30` |
### `sales_channels.customer_api_gateway` → `logistic.logistic_svc`

| HTTP | operation | summary | Вызывающий репозиторий | Контракт получателя |
|---|---|---|---|---|
| `POST /api/v1/delivery-prices/delivery-prices:checkout` | `checkoutDeliveryPrices` | Поиск объектов типа DeliveryPrice для чекаута | `app/modules/orders/actions/get_checkout_data.go` | `public/api-docs/v1/delivery-prices/paths.yaml:161` |
| `POST /api/v1/delivery-prices/delivery-prices:search-one` | `searchDeliveryPrice` | Поиск объекта типа DeliveryPrice | `app/modules/orders/actions/commit_order.go` | `public/api-docs/v1/delivery-prices/paths.yaml:132` |

## Kafka

### `logistic.fact.delivery-orders.1`

- Публикуют: `logistic.logistic_svc` — `app/Domain/Kafka/Actions/Send/SendDeliveryOrderEventAction.php:17`
- Подтверждённых подписчиков в коде нет.

### `orders.fact.deliveries.1`

- Подписаны: `logistic.logistic_svc` — `app/Domain/Kafka/Actions/Listen/DeliveryListenAction.php:14`, `config/kafka-consumer.php:26`
- Подтверждённых публикаторов в коде нет.

### `units.fact.store-pickup-times.1`

- Подписаны: `logistic.logistic_svc` — `app/Domain/Kafka/Actions/Listen/StorePickupTimeListenAction.php:12`, `config/kafka-consumer.php:18`
- Подтверждённых публикаторов в коде нет.

## Базы данных

- `logistic.logistic_svc_db` — logistic_logistic; DB_CONNECTION=pgsql (.env.example:15,18); владение подтверждено database/migrations.

## Ограничения

HTTP и Kafka — подтверждённые статические связи кода. Связи пользователей, UI, Files, внешних систем и БД — курируемый контекст (основания в таблице выше), не проверенные сетевые вызовы. Runtime, реальный трафик, деплой, очереди и внешние сервисы не проверялись. Неподтверждённые кандидаты — в [coverage](../sources/coverage.md).
