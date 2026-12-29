# Communication — текущая архитектура Ensi

**Снимок:** 1.3 · **Дата наблюдения:** 2026-12-29. Это не ADR и не схема решения фичи. Полные ограничения — в [coverage](../sources/coverage.md), ревизии — в [manifest](../sources/manifest.json).

## Состав

- Состав домена в `platform.c4`: `communication.communication_svc`, `communication.communication_svc_db`, `communication.internal_messenger`, `communication.internal_messenger_db`
- Логические сервисы: Communication Manager, Internal Messenger.

## Контекстные и хранилищные связи

Это не подтверждённые сетевые вызовы: пользовательский контекст, файловые связи и владение БД.

| От | К | Подпись | Основание |
|---|---|---|---|
| `communication.communication_svc` | `mail_server` | Письма | PROJECT-MAP.md:90; projects/ensi/model/birdview-relations.c4 |
| `communication.internal_messenger` | `files.files_cache` | Вложения сообщений | Storage::disk в app/Domain/Messages/Actions/CreateAttachmentAction.php |
| `communication.communication_svc` | `communication.communication_svc_db` | Хранение данных | database/migrations; .env.example (DB_CONNECTION, DB_DATABASE) |
| `communication.internal_messenger` | `communication.internal_messenger_db` | Хранение данных | database/migrations; .env.example (DB_CONNECTION, DB_DATABASE) |

## HTTP-вызовы с доказательствами

### `backoffice.admin_gui_backend` → `communication.communication_svc`

| HTTP | operation | summary | Вызывающий репозиторий | Контракт получателя |
|---|---|---|---|---|
| `DELETE /api/v1/channels/{id}` | `deleteChannel` | Удаление объекта типа Channel | `app/Domain/Communication/Actions/DeleteChannelAction.php` | `public/api-docs/v1/control/paths.yaml:355` |
| `DELETE /api/v1/notification-settings/{id}` | `deleteNotificationSetting` | Deleting an object of NotificationSetting | `app/Domain/Communication/Actions/Notifications/DeleteNotificationSettingAction.php` | `public/api-docs/v1/notifications/paths.yaml:78` |
| `DELETE /api/v1/statuses/{id}` | `deleteStatus` | Удаление объекта типа Status | `app/Domain/Communication/Actions/DeleteStatusAction.php` | `public/api-docs/v1/control/paths.yaml:58` |
| `DELETE /api/v1/themes/{id}` | `deleteTheme` | Удаление объекта типа Theme | `app/Domain/Communication/Actions/DeleteThemeAction.php` | `public/api-docs/v1/control/paths.yaml:157` |
| `DELETE /api/v1/types/{id}` | `deleteType` | Удаление объекта типа Type | `app/Domain/Communication/Actions/DeleteTypeAction.php` | `public/api-docs/v1/control/paths.yaml:256` |
| `GET /api/v1/notification-setting-variables` | `getVariables` | Getting a directory of available variables by event type | `app/Http/ApiV1/Modules/Communication/Controllers/Notifications/NotificationSettingsController.php` | `public/api-docs/v1/notifications/paths.yaml:125` |
| `GET /api/v1/notification-settings/{id}` | `getNotificationSetting` | Get the object of NotificationSetting | `app/Http/ApiV1/Modules/Communication/Queries/Notifications/NotificationSettingsQuery.php` | `public/api-docs/v1/notifications/paths.yaml:30` |
| `PATCH /api/v1/channels/{id}` | `patchChannel` | Изменение объекта типа Channel | `app/Domain/Communication/Actions/PatchChannelAction.php` | `public/api-docs/v1/control/paths.yaml:327` |
| `PATCH /api/v1/notification-settings/{id}` | `patchNotificationSetting` | Patching an object of NotificationSetting | `app/Domain/Communication/Actions/Notifications/PatchNotificationSettingAction.php` | `public/api-docs/v1/notifications/paths.yaml:50` |
| `PATCH /api/v1/statuses/{id}` | `patchStatus` | Изменение объекта типа типа Status | `app/Domain/Communication/Actions/PatchStatusAction.php` | `public/api-docs/v1/control/paths.yaml:30` |
| `PATCH /api/v1/themes/{id}` | `patchTheme` | Изменение объекта типа типа Theme | `app/Domain/Communication/Actions/PatchThemeAction.php` | `public/api-docs/v1/control/paths.yaml:129` |
| `PATCH /api/v1/types/{id}` | `patchType` | Изменение объекта типа Type | `app/Domain/Communication/Actions/PatchTypeAction.php` | `public/api-docs/v1/control/paths.yaml:228` |
| `POST /api/v1/channels` | `createChannel` | Создание объекта типа Channel | `app/Domain/Communication/Actions/CreateChannelAction.php` | `public/api-docs/v1/control/paths.yaml:302` |
| `POST /api/v1/channels:search` | `searchChannels` | Поиск объектов типа Channel | `app/Http/ApiV1/Modules/Communication/Queries/SearchChannelsQuery.php` | `public/api-docs/v1/control/paths.yaml:375` |
| `POST /api/v1/event` | `parseEvent` | Отправка события | `app/Domain/Communication/Actions/CreateBroadcastAction.php` | `public/api-docs/v1/control/paths.yaml:401` |
| `POST /api/v1/notification-settings` | `createNotificationSetting` | Creating an object of NotificationSetting | `app/Domain/Communication/Actions/Notifications/CreateNotificationSettingAction.php` | `public/api-docs/v1/notifications/paths.yaml:5` |
| `POST /api/v1/notification-settings:search` | `searchNotificationSettings` | Search for objects of NotificationSetting | `app/Http/ApiV1/Modules/Communication/Queries/Notifications/NotificationSettingsQuery.php` | `public/api-docs/v1/notifications/paths.yaml:98` |
| `POST /api/v1/notifications:search` | `searchNotifications` | Search for objects of Notification | `app/Http/ApiV1/Modules/Communication/Queries/Notifications/NotificationsQuery.php` | `public/api-docs/v1/notifications/paths.yaml:143` |
| `POST /api/v1/statuses` | `createStatus` | Создание объекта типа Status | `app/Domain/Communication/Actions/CreateStatusAction.php` | `public/api-docs/v1/control/paths.yaml:5` |
| `POST /api/v1/statuses:search` | `searchStatuses` | Поиск объектов типа Status | `app/Http/ApiV1/Modules/Communication/Queries/StatusesQuery.php` | `public/api-docs/v1/control/paths.yaml:78` |
| `POST /api/v1/themes` | `createTheme` | Создание объекта типа Theme | `app/Domain/Communication/Actions/CreateThemeAction.php` | `public/api-docs/v1/control/paths.yaml:104` |
| `POST /api/v1/themes:search` | `searchThemes` | Поиск объектов типа Theme | `app/Http/ApiV1/Modules/Communication/Queries/ThemesQuery.php` | `public/api-docs/v1/control/paths.yaml:177` |
| `POST /api/v1/types` | `createType` | Создание объекта типа Type | `app/Domain/Communication/Actions/CreateTypeAction.php` | `public/api-docs/v1/control/paths.yaml:203` |
| `POST /api/v1/types:search` | `searchTypes` | Поиск объектов типа Type | `app/Http/ApiV1/Modules/Communication/Queries/TypesQuery.php` | `public/api-docs/v1/control/paths.yaml:276` |
### `communication.communication_svc` → `catalog.offers`

| HTTP | operation | summary | Вызывающий репозиторий | Контракт получателя |
|---|---|---|---|---|
| `POST /api/v1/offers/offers:search` | `searchOffers` | Поиск офферов, удовлетворяющих фильтру | `app/Domain/Events/Actions/Orders/AdminOrderMailNotify.php`, `app/Domain/Templates/Loaders/OfferProductLoader.php` | `public/api-docs/v1/offers/paths.yaml:47` |
### `communication.communication_svc` → `catalog.pim`

| HTTP | operation | summary | Вызывающий репозиторий | Контракт получателя |
|---|---|---|---|---|
| `POST /api/v1/products/published:search` | `searchProducts` | Search for objects of Product | `app/Domain/Events/Actions/Orders/AdminOrderMailNotify.php`, `app/Domain/Templates/Loaders/OfferProductLoader.php` | `resources/openapi/products/paths.yaml:421` |
### `communication.communication_svc` → `customers.customer_auth`

| HTTP | operation | summary | Вызывающий репозиторий | Контракт получателя |
|---|---|---|---|---|
| `GET /api/v1/users/{id}` | `getUser` | Getting an object of type User | `app/Domain/Events/Actions/Customers/CustomerAuth/SendMail/UserUpdatedAction.php` | `public/api-docs/v1/users/paths.yaml:31` |
| `POST /api/v1/users:search` | `searchUsers` | Search for objects of type User | `app/Domain/Templates/Loaders/B2BUserLoader.php` | `public/api-docs/v1/users/paths.yaml:103` |
### `communication.communication_svc` → `customers.customers_svc`

| HTTP | operation | summary | Вызывающий репозиторий | Контракт получателя |
|---|---|---|---|---|
| `GET /api/v1/customers/customers/{id}` | `getCustomer` | Retrieving an object of type Customer | `app/Domain/Events/Actions/Customers/Customers/SendMail/CustomerUpdatedAction.php` | `public/api-docs/v1/customers/customers_paths.yaml:87` |
| `POST /api/v1/customers/customers:search` | `searchCustomers` | Search for Customer type objects | `app/Domain/Events/Actions/Customers/CustomerAuth/CustomerAuthGeneratePasswordTokenAction.php`, `app/Domain/Events/Actions/Customers/Customers/ChangeEmailAction.php`, `app/Domain/Templates/Loaders/CustomerLoader.php` | `public/api-docs/v1/customers/customers_paths.yaml:5` |
| `POST /api/v1/customers/customers:search-one` | `searchCustomer` | Search for Customer type object | `app/Domain/Events/Actions/Customers/CustomerAuth/SendMail/UserUpdatedAction.php` | `public/api-docs/v1/customers/customers_paths.yaml:32` |
### `communication.communication_svc` → `logistic.logistic_svc`

| HTTP | operation | summary | Вызывающий репозиторий | Контракт получателя |
|---|---|---|---|---|
| `POST /api/v1/geos/points:search` | `searchPoints` | Поиск пунктов приема/выдачи товара | `app/Domain/Templates/Loaders/PointLoader.php` | `public/api-docs/v1/geos/paths.yaml:56` |
### `communication.communication_svc` → `orders.oms`

| HTTP | operation | summary | Вызывающий репозиторий | Контракт получателя |
|---|---|---|---|---|
| `GET /api/v1/orders/orders/{id}` | `getOrder` | Получение объекта типа Order | `app/Domain/Events/Actions/Orders/AdminOrderMailNotify.php` | `resources/openapi/orders/paths.yaml:107` |
| `POST /api/v1/orders/deliveries:search` | `searchDeliveries` | Поиск объектов типа Delivery | `app/Domain/Templates/Loaders/DeliveryLoader.php` | `resources/openapi/orders/paths.yaml:5` |
| `POST /api/v1/orders/orders:search` | `searchOrders` | Поиск объектов типа Order | `app/Domain/Templates/Loaders/OrderLoader.php` | `resources/openapi/orders/paths.yaml:81` |
### `communication.communication_svc` → `units.admin_auth`

| HTTP | operation | summary | Вызывающий репозиторий | Контракт получателя |
|---|---|---|---|---|
| `GET /api/v1/users/{id}` | `getUser` | Получение объекта типа User | `app/Domain/Events/Actions/Units/AdminAuth/SendEmail/DeactivatedAction.php`, `app/Domain/Events/Actions/Units/AdminAuth/SendEmail/SettingPasswordAction.php` | `public/api-docs/v1/users/paths.yaml:90` |
| `POST /api/v1/users:search` | `searchUsers` | Поиск объектов типа User | `app/Domain/Events/Actions/Orders/AdminOrderMailNotify.php` | `public/api-docs/v1/users/paths.yaml:164` |
### `communication.communication_svc` → `units.bu`

| HTTP | operation | summary | Вызывающий репозиторий | Контракт получателя |
|---|---|---|---|---|
| `POST /api/v1/b2b-clients/b2b-registration-applications:search` | `searchB2bRegistrationApplications` | Search for objects of B2BRegistrationApplication | `app/Domain/Templates/Loaders/B2BRegistrationApplicationLoader.php` | `public/api-docs/v1/b2b/b2b_registration_applications_paths.yaml:5` |
| `POST /api/v1/seller-users/operators:search` | `searchOperators` | Получить список операторов, удовлетворяющих условиям | `app/Domain/Events/Actions/Orders/AdminOrderMailNotify.php` | `public/api-docs/v1/seller-users/paths.yaml:103` |
### `sales_channels.customer_api_gateway` → `communication.communication_svc`

| HTTP | operation | summary | Вызывающий репозиторий | Контракт получателя |
|---|---|---|---|---|
| `POST /api/v1/notifications:mass-patch` | `massPatchNotifications` | Mass patching an object of Notification | `app/modules/communication/actions/mass_set_notification_viewed.go` | `public/api-docs/v1/notifications/paths.yaml:170` |
| `POST /api/v1/notifications:search` | `searchNotifications` | Search for objects of Notification | `app/modules/communication/actions/search_notifications.go` | `public/api-docs/v1/notifications/paths.yaml:143` |

## Kafka

### `admin-auth.fact.deactivated-user.1`

- Подписаны: `communication.communication_svc` — `app/Domain/Events/Actions/Units/AdminAuth/SendEmail/DeactivatedAction.php:13`, `config/kafka-consumer.php:61`
- Подтверждённых публикаторов в коде нет.

### `admin-auth.fact.generated-password-token.1`

- Подписаны: `communication.communication_svc` — `app/Domain/Events/Actions/Units/AdminAuth/SendEmail/SettingPasswordAction.php:13`, `config/kafka-consumer.php:29`
- Подтверждённых публикаторов в коде нет.

### `admin-auth.fact.users.1`

- Подписаны: `communication.communication_svc` — `app/Domain/Kafka/Actions/Listen/Units/ListenAdminUserAction.php:10`, `config/kafka-consumer.php:69`
- Подтверждённых публикаторов в коде нет.

### `communication.fact.create-message.1`

- Публикуют: `communication.communication_svc` — `app/Domain/Kafka/Messages/Send/Messages/InternalMessage.php:20`
- Подписаны: `communication.internal_messenger` — `app/Domain/Kafka/Actions/Listen/ListenCreateMessageAction.php:12`, `config/kafka-consumer.php:13`

### `customer-auth.command.send-confirmation-code.1`

- Подписаны: `communication.communication_svc` — `app/Domain/Kafka/Actions/Listen/Customers/ListenSendConfirmationCodeAction.php:11`, `config/kafka-consumer.php:117`
- Подтверждённых публикаторов в коде нет.

### `customer-auth.fact.generated-password-token.1`

- Подписаны: `communication.communication_svc` — `app/Domain/Events/Actions/Customers/CustomerAuth/CustomerAuthGeneratePasswordTokenAction.php:14`, `config/kafka-consumer.php:53`
- Подтверждённых публикаторов в коде нет.

### `customer-auth.fact.password-reset-success.1`

- Подписаны: `communication.communication_svc` — `app/Domain/Events/Actions/Customers/ResetPasswordSuccessAction.php:12`, `config/kafka-consumer.php:45`
- Подтверждённых публикаторов в коде нет.

### `customer-auth.fact.password-reset.1`

- Подписаны: `communication.communication_svc` — `app/Domain/Events/Actions/Customers/ResetPasswordAction.php:15`, `config/kafka-consumer.php:37`
- Подтверждённых публикаторов в коде нет.

### `customer-auth.fact.user-updated.1`

- Подписаны: `communication.communication_svc` — `app/Domain/Events/Actions/Customers/CustomerAuth/SendMail/UserUpdatedAction.php:12`, `config/kafka-consumer.php:85`
- Подтверждённых публикаторов в коде нет.

### `customers.fact.changes-email.1`

- Подписаны: `communication.communication_svc` — `app/Domain/Events/Actions/Customers/Customers/ChangeEmailAction.php:14`, `config/kafka-consumer.php:77`
- Подтверждённых публикаторов в коде нет.

### `customers.fact.customer-updated.1`

- Подписаны: `communication.communication_svc` — `app/Domain/Events/Actions/Customers/Customers/SendMail/CustomerUpdatedAction.php:10`, `config/kafka-consumer.php:93`
- Подтверждённых публикаторов в коде нет.

### `orders.fact.deliveries.1`

- Подписаны: `communication.communication_svc` — `app/Domain/Kafka/Actions/Listen/Orders/ListenDeliveryAction.php:13`, `config/kafka-consumer.php:109`
- Подтверждённых публикаторов в коде нет.

### `orders.fact.orders.1`

- Подписаны: `communication.communication_svc` — `app/Domain/Kafka/Actions/Listen/Orders/ListenOrderAction.php:15`, `config/kafka-consumer.php:101`
- Подтверждённых публикаторов в коде нет.

### `units.fact.b2b-registration-applications.1`

- Подписаны: `communication.communication_svc` — `app/Domain/Kafka/Actions/Listen/Units/ListenB2BRegistrationApplicationAction.php:13`, `config/kafka-consumer.php:125`
- Подтверждённых публикаторов в коде нет.

## Базы данных

- `communication.communication_svc_db` — communication_communication_manager; DB_CONNECTION=pgsql (.env.example:15,18); владение подтверждено database/migrations.
- `communication.internal_messenger_db` — communication_internal_messenger; DB_CONNECTION=pgsql (.env.example:15,18); владение подтверждено database/migrations.

## Ограничения

HTTP и Kafka — подтверждённые статические связи кода. Связи пользователей, UI, Files, внешних систем и БД — курируемый контекст (основания в таблице выше), не проверенные сетевые вызовы. Runtime, реальный трафик, деплой, очереди и внешние сервисы не проверялись. Неподтверждённые кандидаты — в [coverage](../sources/coverage.md).
