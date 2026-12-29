# Customers — текущая архитектура Ensi

**Снимок:** 1.3 · **Дата наблюдения:** 2026-12-29. Это не ADR и не схема решения фичи. Полные ограничения — в [coverage](../sources/coverage.md), ревизии — в [manifest](../sources/manifest.json).

## Состав

- Состав домена в `platform.c4`: `customers.crm`, `customers.crm_db`, `customers.customer_auth`, `customers.customer_auth_db`, `customers.customers_svc`, `customers.customers_svc_db`
- Логические сервисы: Customers, Customer Auth, CRM.

## Контекстные и хранилищные связи

Это не подтверждённые сетевые вызовы: пользовательский контекст, файловые связи и владение БД.

| От | К | Подпись | Основание |
|---|---|---|---|
| `customers.customers_svc` | `files.files_cache` | Аватары клиентов | Storage::disk в app/Domain/Customers/Actions/Customers/SaveAvatarAction.php |
| `customers.customers_svc` | `customers.customers_svc_db` | Хранение данных | database/migrations; .env.example (DB_CONNECTION, DB_DATABASE) |
| `customers.customer_auth` | `customers.customer_auth_db` | Хранение данных | database/migrations; .env.example (DB_CONNECTION, DB_DATABASE) |
| `customers.crm` | `customers.crm_db` | Хранение данных | database/migrations; .env.example (DB_CONNECTION, DB_DATABASE) |

## HTTP-вызовы с доказательствами

### `backoffice.admin_gui_backend` → `customers.crm`

| HTTP | operation | summary | Вызывающий репозиторий | Контракт получателя |
|---|---|---|---|---|
| `DELETE /api/v1/customers/bonus-operations/{id}` | `deleteBonusOperation` | Удаление бонусной операции | `app/Domain/Customers/Actions/BonusOperations/DeleteBonusOperationAction.php` | `public/api-docs/v1/customers/paths.yaml:468` |
| `DELETE /api/v1/customers/customers-info/{id}` | `deleteCustomerInfo` | Удаление объекта типа CustomerInfo | `app/Domain/Customers/Actions/CustomersInfo/DeleteCustomerInfoAction.php` | `public/api-docs/v1/customers/paths.yaml:107` |
| `GET /api/v1/customers/bonus-operations/{id}` | `getBonusOperation` | Получение бонусной операции | `app/Http/ApiV1/Modules/Customers/Queries/CustomersBonusOperationsQuery.php` | `public/api-docs/v1/customers/paths.yaml:420` |
| `GET /api/v1/customers/customers-info/{id}` | `getCustomerInfo` | Получение объекта типа CustomerInfo | `app/Http/ApiV1/Modules/Customers/Queries/CustomersCustomersInfoQuery.php` | `public/api-docs/v1/customers/paths.yaml:58` |
| `PATCH /api/v1/customers/bonus-operations/{id}` | `patchBonusOperation` | Обновление полей бонусной операции | `app/Domain/Customers/Actions/BonusOperations/PatchBonusOperationAction.php` | `public/api-docs/v1/customers/paths.yaml:440` |
| `PATCH /api/v1/customers/customers-info/{id}` | `patchCustomerInfo` | Обновления части полей объекта типа CustomerInfo | `app/Domain/Customers/Actions/CustomersInfo/PatchCustomerInfoAction.php` | `public/api-docs/v1/customers/paths.yaml:79` |
| `POST /api/v1/customers/bonus-operations` | `createBonusOperation` | Создание бонусной операции | `app/Domain/Customers/Actions/BonusOperations/CreateBonusOperationAction.php` | `public/api-docs/v1/customers/paths.yaml:367` |
| `POST /api/v1/customers/bonus-operations:search` | `searchBonusOperations` | Поиск бонусных операций | `app/Http/ApiV1/Modules/Customers/Queries/CustomersBonusOperationsQuery.php` | `public/api-docs/v1/customers/paths.yaml:393` |
| `POST /api/v1/customers/customers-info` | `createCustomerInfo` | Создание объекта типа CustomerInfo | `app/Domain/Customers/Actions/CustomersInfo/CreateCustomerInfoAction.php` | `public/api-docs/v1/customers/paths.yaml:5` |
| `POST /api/v1/customers/customers-info:search` | `searchCustomersInfo` | Поиск объектов типа CustomerInfo | `app/Http/ApiV1/Modules/Customers/Queries/CustomersCustomersInfoQuery.php` | `public/api-docs/v1/customers/paths.yaml:31` |
| `POST /api/v1/customers/favorites:add-products` | `createCustomerFavorites` | Массовое создание объектов типа CustomerFavorite | `app/Domain/Customers/Actions/Favorites/CreateCustomerFavoriteAction.php` | `public/api-docs/v1/customers/paths.yaml:183` |
| `POST /api/v1/customers/favorites:clear` | `clearCustomerFavorites` | Удаление всех товаров из списка избранного клиента | `app/Domain/Customers/Actions/Favorites/ClearCustomerFavoritesAction.php` | `public/api-docs/v1/customers/paths.yaml:159` |
| `POST /api/v1/customers/favorites:delete-products` | `deleteCustomerFavorites` | Массовое удаление объектов типа CustomerFavorite | `app/Domain/Customers/Actions/Favorites/DeleteCustomerFavoriteAction.php` | `public/api-docs/v1/customers/paths.yaml:209` |
| `POST /api/v1/customers/favorites:search` | `searchCustomerFavorite` | Поиск объектов типа CustomerFavorite | `app/Http/ApiV1/Modules/Customers/Queries/CustomersFavoritesQuery.php` | `public/api-docs/v1/customers/paths.yaml:132` |
| `POST /api/v1/customers/preferences:search` | `searchPreferences` | Поиск объектов типа Preferences | `app/Http/ApiV1/Modules/Customers/Queries/CustomersPreferencesQuery.php` | `public/api-docs/v1/customers/paths.yaml:340` |
| `POST /api/v1/customers/product-subscribes` | `createProductSubscribe` | Создание объекта типа ProductSubscribe | `app/Domain/Customers/Actions/ProductSubscribes/CreateCustomerProductSubscribeAction.php` | `public/api-docs/v1/customers/paths.yaml:235` |
| `POST /api/v1/customers/product-subscribes:clear` | `clearProductSubscribes` | Удаление всех товаров из подписок клиента | `app/Domain/Customers/Actions/ProductSubscribes/ClearCustomerProductSubscribesAction.php` | `public/api-docs/v1/customers/paths.yaml:314` |
| `POST /api/v1/customers/product-subscribes:delete-product` | `deleteProductFromProductSubscribes` | Удаление товара из списка подписок клиента | `app/Domain/Customers/Actions/ProductSubscribes/DeleteCustomerProductSubscribeAction.php` | `public/api-docs/v1/customers/paths.yaml:288` |
| `POST /api/v1/customers/product-subscribes:search` | `searchProductSubscribes` | Поиск объектов типа ProductSubscribe | `app/Http/ApiV1/Modules/Customers/Queries/CustomersProductSubscribesQuery.php` | `public/api-docs/v1/customers/paths.yaml:261` |
### `backoffice.admin_gui_backend` → `customers.customer_auth`

| HTTP | operation | summary | Вызывающий репозиторий | Контракт получателя |
|---|---|---|---|---|
| `DELETE /api/v1/users/{id}` | `deleteUser` | Deleting an object of type User | `app/Domain/Customers/Actions/Users/DeleteCustomerUserAction.php` | `public/api-docs/v1/users/paths.yaml:80` |
| `GET /api/v1/users/{id}` | `getUser` | Getting an object of type User | `app/Domain/Customers/Actions/Customers/CustomerAction.php`, `app/Http/ApiV1/Modules/Customers/Queries/CustomersUserQuery.php` | `public/api-docs/v1/users/paths.yaml:31` |
| `PATCH /api/v1/users/{id}` | `patchUser` | Updating a part of fields of the User object type | `app/Domain/Customers/Actions/Users/PatchCustomerUserAction.php` | `public/api-docs/v1/users/paths.yaml:52` |
| `POST /api/v1/confirmation-codes:search` | `searchConfirmationCodes` | Search for objects of type ConfirmationCode | `app/Http/ApiV1/Modules/Customers/Queries/CustomersConfirmationCodesQuery.php` | `public/api-docs/v1/confirmation-codes/paths.yaml:5` |
| `POST /api/v1/users` | `createUser` | Creating an object of type User | `app/Domain/Customers/Actions/Users/CreateCustomerUserAction.php` | `public/api-docs/v1/users/paths.yaml:5` |
| `POST /api/v1/users/{id}:refresh-password-token` | `refreshPasswordToken` | Updating the token to set the password | `app/Domain/Customers/Actions/Users/RefreshPasswordTokenAction.php` | `public/api-docs/v1/users/paths.yaml:201` |
| `POST /api/v1/users:search` | `searchUsers` | Search for objects of type User | `app/Http/ApiV1/Modules/Customers/Queries/CustomersQuery.php`, `app/Http/ApiV1/Modules/Customers/Queries/CustomersUserQuery.php`, `app/Http/ApiV1/Modules/Orders/Queries/Orders/IncludeLoaders/OrderCustomerUsersLoader.php` | `public/api-docs/v1/users/paths.yaml:103` |
| `POST /api/v1/users:search-one` | `searchUser` | Search for an object of type User | `app/Http/ApiV1/Modules/Customers/Queries/CustomersUserQuery.php` | `public/api-docs/v1/users/paths.yaml:128` |
### `backoffice.admin_gui_backend` → `customers.customers_svc`

| HTTP | operation | summary | Вызывающий репозиторий | Контракт получателя |
|---|---|---|---|---|
| `DELETE /api/v1/customers/addresses/{id}` | `deleteCustomerAddress` | Deleting an object of type CustomerAddress | `app/Domain/Customers/Actions/Addresses/DeleteCustomerAddressAction.php` | `public/api-docs/v1/customers/customer_addresses_paths.yaml:107` |
| `DELETE /api/v1/customers/statuses/{id}` | `deleteCustomerStatus` | Deleting an object of type Status | `app/Domain/Customers/Actions/Statuses/DeleteCustomerStatusAction.php` | `public/api-docs/v1/customers/customer_statuses_paths.yaml:107` |
| `GET /api/v1/customers/addresses/{id}` | `getCustomerAddress` | Getting an object of type CustomerAddress | `app/Http/ApiV1/Modules/Customers/Queries/CustomersAddressQuery.php` | `public/api-docs/v1/customers/customer_addresses_paths.yaml:58` |
| `GET /api/v1/customers/customers/{id}` | `getCustomer` | Retrieving an object of type Customer | `app/Http/ApiV1/Modules/Customers/Queries/CustomersQuery.php` | `public/api-docs/v1/customers/customers_paths.yaml:87` |
| `GET /api/v1/customers/statuses/{id}` | `getCustomerStatus` | Getting an object of type Status | `app/Http/ApiV1/Modules/Customers/Queries/CustomerStatusesQuery.php` | `public/api-docs/v1/customers/customer_statuses_paths.yaml:58` |
| `PATCH /api/v1/customers/statuses/{id}` | `patchCustomerStatus` | Change an object of type Status | `app/Domain/Customers/Actions/Statuses/PatchCustomerStatusAction.php` | `public/api-docs/v1/customers/customer_statuses_paths.yaml:79` |
| `POST /api/v1/customers/addresses` | `createCustomerAddress` | Creating an object of type CustomerAddress | `app/Domain/Customers/Actions/Addresses/CreateCustomerAddressAction.php` | `public/api-docs/v1/customers/customer_addresses_paths.yaml:32` |
| `POST /api/v1/customers/addresses/{id}:set-as-default` | `setCustomerAddressesAsDefault` | Sets Customer Address as the default address | `app/Domain/Customers/Actions/Addresses/SetDefaultCustomerAddressAction.php` | `public/api-docs/v1/customers/customer_addresses_paths.yaml:130` |
| `POST /api/v1/customers/addresses:search` | `searchCustomerAddresses` | Search for objects of type CustomerAddress | `app/Http/ApiV1/Modules/Customers/Queries/CustomersAddressQuery.php` | `public/api-docs/v1/customers/customer_addresses_paths.yaml:5` |
| `POST /api/v1/customers/customers:search` | `searchCustomers` | Search for Customer type objects | `app/Http/ApiV1/Modules/Catalog/Queries/Reviews/ReviewsQuery.php`, `app/Http/ApiV1/Modules/Customers/Queries/CustomersQuery.php`, `app/Http/ApiV1/Modules/Orders/Queries/Orders/IncludeLoaders/OrderCustomersLoader.php` | `public/api-docs/v1/customers/customers_paths.yaml:5` |
| `POST /api/v1/customers/deleting-customers:search` | `searchDeletingCustomers` | Search for objects of type DeletingCustomers | `app/Http/ApiV1/Modules/Customers/Queries/DeletingCustomersQuery.php` | `public/api-docs/v1/customers/customers_paths.yaml:246` |
| `POST /api/v1/customers/statuses` | `createCustomerStatus` | Creating an object of type Status | `app/Domain/Customers/Actions/Statuses/CreateCustomerStatusAction.php` | `public/api-docs/v1/customers/customer_statuses_paths.yaml:32` |
| `POST /api/v1/customers/statuses:search` | `searchCustomerStatuses` | Searching for type Status objects | `app/Http/ApiV1/Modules/Customers/Queries/CustomerStatusesQuery.php` | `public/api-docs/v1/customers/customer_statuses_paths.yaml:5` |
| `PUT /api/v1/customers/addresses/{id}` | `replaceCustomerAddress` | Change an object of type CustomerAddress | `app/Domain/Customers/Actions/Addresses/ReplaceCustomerAddressAction.php` | `public/api-docs/v1/customers/customer_addresses_paths.yaml:79` |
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
### `customers.crm` → `catalog.pim`

| HTTP | operation | summary | Вызывающий репозиторий | Контракт получателя |
|---|---|---|---|---|
| `POST /api/v1/products/published:search` | `searchProducts` | Search for objects of Product | `app/Domain/Customers/Actions/SyncPreferenceAction.php`, `app/Domain/Kafka/Actions/Listen/ListenOrderAction.php` | `resources/openapi/products/paths.yaml:421` |
### `customers.crm` → `customers.customers_svc`

| HTTP | operation | summary | Вызывающий репозиторий | Контракт получателя |
|---|---|---|---|---|
| `POST /api/v1/customers/customers:search` | `searchCustomers` | Search for Customer type objects | `app/Domain/Customers/Actions/SyncPreferenceAction.php` | `public/api-docs/v1/customers/customers_paths.yaml:5` |
### `customers.crm` → `orders.oms`

| HTTP | operation | summary | Вызывающий репозиторий | Контракт получателя |
|---|---|---|---|---|
| `GET /api/v1/orders/orders/{id}` | `getOrder` | Получение объекта типа Order | `app/Domain/Kafka/Actions/Listen/ListenOrderAction.php` | `resources/openapi/orders/paths.yaml:107` |
| `POST /api/v1/orders/orders:search` | `searchOrders` | Поиск объектов типа Order | `app/Domain/Customers/Actions/SyncPreferenceAction.php` | `resources/openapi/orders/paths.yaml:81` |
### `customers.customer_auth` → `customers.customers_svc`

| HTTP | operation | summary | Вызывающий репозиторий | Контракт получателя |
|---|---|---|---|---|
| `POST /api/v1/customers/customers` | `createCustomer` | Creating an object of Customer type | `app/Domain/Customers/Actions/CreateCustomerAction.php` | `public/api-docs/v1/customers/customers_paths.yaml:61` |
| `POST /api/v1/customers/customers:search` | `searchCustomers` | Search for Customer type objects | `app/Domain/Users/Actions/Users/RegisterUserAction.php` | `public/api-docs/v1/customers/customers_paths.yaml:5` |
| `POST /api/v1/customers/customers:search-one` | `searchCustomer` | Search for Customer type object | `app/Domain/Users/Actions/Users/PasswordResetFirstStepUserAction.php`, `app/Domain/Users/Actions/Users/PasswordResetSecondStepUserAction.php`, `app/Domain/Users/Holders/CustomersHolder.php` | `public/api-docs/v1/customers/customers_paths.yaml:32` |
### `customers.customer_auth` → `units.bu`

| HTTP | operation | summary | Вызывающий репозиторий | Контракт получателя |
|---|---|---|---|---|
| `POST /api/v1/b2b-clients/b2b-clients:search` | `searchB2bClients` | Search for objects of B2BClient | `app/Domain/Users/Actions/Users/VerifyB2BIsRegisteredAction.php` | `public/api-docs/v1/b2b/b2b-clients-paths.yaml:122` |
### `customers.customers_svc` → `customers.customer_auth`

| HTTP | operation | summary | Вызывающий репозиторий | Контракт получателя |
|---|---|---|---|---|
| `POST /api/v1/common/customer-personal-data:delete` | `deleteCustomerPersonalData` | Deleting customer personal data in OMS | `app/Domain/Customers/Actions/Customers/DeletePersonalDataAction.php` | `public/api-docs/v1/common/paths.yaml:5` |
### `customers.customers_svc` → `logistic.logistic_svc`

| HTTP | operation | summary | Вызывающий репозиторий | Контракт получателя |
|---|---|---|---|---|
| `POST /api/v1/common/customer-personal-data:delete` | `deleteCustomerPersonalData` | Deleting customer's personal data in Logistic | `app/Domain/Customers/Actions/Customers/DeletePersonalDataAction.php` | `public/api-docs/v1/common/paths.yaml:31` |
### `customers.customers_svc` → `orders.oms`

| HTTP | operation | summary | Вызывающий репозиторий | Контракт получателя |
|---|---|---|---|---|
| `POST /api/v1/common/customer-personal-data:delete` | `deleteCustomerPersonalData` | Удаление персональных данных покупателя в OMS | `app/Domain/Customers/Actions/Customers/DeletePersonalDataAction.php` | `resources/openapi/common/paths.yaml:77` |
### `reviews.reviews_svc` → `customers.customers_svc`

| HTTP | operation | summary | Вызывающий репозиторий | Контракт получателя |
|---|---|---|---|---|
| `GET /api/v1/customers/customers/{id}` | `getCustomer` | Retrieving an object of type Customer | `app/Domain/Reviews/Actions/CreateReviewAction.php` | `public/api-docs/v1/customers/customers_paths.yaml:87` |
### `sales_channels.customer_api_gateway` → `customers.crm`

| HTTP | operation | summary | Вызывающий репозиторий | Контракт получателя |
|---|---|---|---|---|
| `POST /api/v1/customers/favorites:add-products` | `createCustomerFavorites` | Массовое создание объектов типа CustomerFavorite | `app/modules/crm/actions/add_favorites.go` | `public/api-docs/v1/customers/paths.yaml:183` |
| `POST /api/v1/customers/favorites:delete-products` | `deleteCustomerFavorites` | Массовое удаление объектов типа CustomerFavorite | `app/modules/crm/actions/delete_favorites.go` | `public/api-docs/v1/customers/paths.yaml:209` |
| `POST /api/v1/customers/favorites:search` | `searchCustomerFavorite` | Поиск объектов типа CustomerFavorite | `app/modules/baskets/actions/get_current_basket.go`, `app/modules/crm/actions/search_favorites.go`, `app/modules/orders/actions/get_customer_order.go` | `public/api-docs/v1/customers/paths.yaml:132` |
### `sales_channels.customer_api_gateway` → `customers.customer_auth`

| HTTP | operation | summary | Вызывающий репозиторий | Контракт получателя |
|---|---|---|---|---|
| `DELETE /api/v1/oauth/tokens/{id}` | `deleteToken` | Delete authentication token | `app/modules/auth/actions/logout.go` | `public/api-docs/v1/oauth/paths.yaml:31` |
| `POST /api/v1/oauth/token` | `createToken` | Create a new authentication token | `app/modules/auth/actions/login_by_code.go`, `app/modules/auth/actions/login_by_password.go`, `app/modules/auth/actions/refresh.go` | `public/api-docs/v1/oauth/paths.yaml:5` |
| `POST /api/v1/users/confirmation-code-by-phone` | `createConfirmationCodeByPhone` | Receiving a code for registration or authorisation | `app/modules/auth/actions/send_confirmation_code.go` | `public/api-docs/v1/users/paths.yaml:286` |
| `POST /api/v1/users:current` | `getCurrentUser` | Get the current user | `app/common/auth/load_user_by_token.go` | `public/api-docs/v1/users/paths.yaml:179` |
| `POST /api/v1/users:register` | `register` | Register a new user | `app/modules/auth/actions/register.go`, `app/modules/units/actions/create_b2b_client.go` | `public/api-docs/v1/users/paths.yaml:153` |
### `sales_channels.customer_api_gateway` → `customers.customers_svc`

| HTTP | operation | summary | Вызывающий репозиторий | Контракт получателя |
|---|---|---|---|---|
| `POST /api/v1/customers/customers:search` | `searchCustomers` | Search for Customer type objects | `app/modules/catalog/actions/search_reviews.go` | `public/api-docs/v1/customers/customers_paths.yaml:5` |
| `POST /api/v1/customers/customers:search-one` | `searchCustomer` | Search for Customer type object | `app/common/auth/load_customer_by_user_id.go` | `public/api-docs/v1/customers/customers_paths.yaml:32` |

## Kafka

### `catalog.fact.customer-updated.1`

- Публикуют: `customers.customers_svc` — `app/Domain/Kafka/Messages/Send/CustomerUpdatedEventMessage.php:34`
- Подтверждённых подписчиков в коде нет.

### `catalog.fact.products.1`

- Подписаны: `customers.crm` — `app/Domain/Kafka/Actions/Listen/ListenProductAction.php:9`, `config/kafka-consumer.php:26`
- Подтверждённых публикаторов в коде нет.

### `customer-auth.command.send-confirmation-code.1`

- Публикуют: `customers.customer_auth` — `app/Domain/Kafka/Messages/Send/SendConfirmationCodeEventMessage.php:23`
- Подтверждённых подписчиков в коде нет.

### `customer-auth.fact.generated-password-token.1`

- Публикуют: `customers.customer_auth` — `app/Domain/Kafka/Messages/Send/SendGeneratedPasswordTokenEventMessage.php:23`
- Подтверждённых подписчиков в коде нет.

### `customer-auth.fact.password-reset-first.1`

- Публикуют: `customers.customer_auth` — `app/Domain/Kafka/Messages/Send/PasswordResetFirstEventMessage.php:39`
- Подтверждённых подписчиков в коде нет.

### `customer-auth.fact.password-reset-second.1`

- Публикуют: `customers.customer_auth` — `app/Domain/Kafka/Messages/Send/PasswordResetSecondEventMessage.php:23`
- Подтверждённых подписчиков в коде нет.

### `customer-auth.fact.user-updated.1`

- Публикуют: `customers.customer_auth` — `app/Domain/Kafka/Messages/Send/UserUpdatedEventMessage.php:38`
- Подтверждённых подписчиков в коде нет.

### `customers.fact.changes-email.1`

- Публикуют: `customers.customers_svc` — `app/Domain/Kafka/Messages/Send/CustomerChangeEmailMessage.php:24`
- Подтверждённых подписчиков в коде нет.

### `customers.fact.changes-phone.1`

- Публикуют: `customers.customers_svc` — `app/Domain/Kafka/Messages/Send/CustomerChangePhoneMessage.php:23`
- Подписаны: `customers.customer_auth` — `app/Domain/Kafka/Actions/Listen/UserPhoneChangeListenAction.php:10`, `config/kafka-consumer.php:14`

### `orders.fact.orders.1`

- Подписаны: `customers.crm` — `app/Domain/Kafka/Actions/Listen/ListenOrderAction.php:17`, `config/kafka-consumer.php:18`
- Подтверждённых публикаторов в коде нет.

### `units.fact.b2b-registration-applications.1`

- Подписаны: `customers.customer_auth` — `app/Domain/Kafka/Actions/Listen/ListenB2BRegistrationApplicationAction.php:11`, `config/kafka-consumer.php:22`
- Подтверждённых публикаторов в коде нет.

## Базы данных

- `customers.customers_svc_db` — customers_customers; DB_CONNECTION=pgsql (.env.example:15,18); владение подтверждено database/migrations.
- `customers.customer_auth_db` — customers_customer_auth; DB_CONNECTION=pgsql (.env.example:16,19); владение подтверждено database/migrations.
- `customers.crm_db` — customers_crm; DB_CONNECTION=pgsql (.env.example:15,18); владение подтверждено database/migrations.

## Ограничения

HTTP и Kafka — подтверждённые статические связи кода. Связи пользователей, UI, Files, внешних систем и БД — курируемый контекст (основания в таблице выше), не проверенные сетевые вызовы. Runtime, реальный трафик, деплой, очереди и внешние сервисы не проверялись. Неподтверждённые кандидаты — в [coverage](../sources/coverage.md).
