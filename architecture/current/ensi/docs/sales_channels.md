# Sales channels — текущая архитектура Ensi

**Снимок:** 1.3 · **Дата наблюдения:** 2026-12-29. Это не ADR и не схема решения фичи. Полные ограничения — в [coverage](../sources/coverage.md), ревизии — в [manifest](../sources/manifest.json).

## Состав

- Состав домена в `platform.c4`: `sales_channels.customer_api_gateway`, `sales_channels.customer_apps`
- Логические сервисы: Customer API Gateway.
- Сервисы из списка Go/PHP показаны одним логическим элементом: выбранная Go-реализация из `sources/facts.json`; стек указан в `technology`. Признаков deprecated у PHP-реализаций в источниках не найдено (см. coverage).

## Контекстные и хранилищные связи

Это не подтверждённые сетевые вызовы: пользовательский контекст, файловые связи и владение БД.

| От | К | Подпись | Основание |
|---|---|---|---|
| `buyer` | `sales_channels.customer_apps` | Покупки | ARCHITECTURE.md:35; PROJECT-MAP.md:33 |
| `sales_channels.customer_apps` | `sales_channels.customer_api_gateway` | API приложений | ARCHITECTURE.md:35; PROJECT-MAP.md:33 |
| `sales_channels.customer_apps` | `files.files_cache` | Изображения с ресайзом | ARCHITECTURE.md:147; projects/ensi/model/birdview-relations.c4 |
| `sales_channels.customer_api_gateway` | `files.files_cache` | Защищённые файлы и QR | Storage::disk/EnsiFilesystemManager в app/Domain/Common/Actions/GetProtectedFilePathAction.php; app/Domain/Orders/Actions/Oms/GetQrImageAction.php |

## HTTP-вызовы с доказательствами

### `sales_channels.customer_api_gateway` → `catalog.catalog_cache`

| HTTP | operation | summary | Вызывающий репозиторий | Контракт получателя |
|---|---|---|---|---|
| `POST /api/v1/elastic-offers/offers:search` | `searchElasticOffers` | Search for objects of Offers | `app/modules/catalog/actions/search_offers.go`, `app/modules/crm/actions/search_favorites.go`, `app/modules/orders/actions/get_customer_order.go` | `resources/openapi/elastic_offers/paths.yaml:5` |
| `POST /api/v1/elastic-offers/offers:search-one` | `searchOneElasticOffer` | Search for object of Offers | `app/modules/catalog/actions/get_offer.go` | `resources/openapi/elastic_offers/paths.yaml:33` |
### `sales_channels.customer_api_gateway` → `catalog.offers`

| HTTP | operation | summary | Вызывающий репозиторий | Контракт получателя |
|---|---|---|---|---|
| `POST /api/v1/offers/offers:search` | `searchOffers` | Поиск офферов, удовлетворяющих фильтру | `app/modules/crm/actions/add_favorites.go`, `app/modules/crm/actions/delete_favorites.go` | `public/api-docs/v1/offers/paths.yaml:47` |
### `sales_channels.customer_api_gateway` → `catalog.pim`

| HTTP | operation | summary | Вызывающий репозиторий | Контракт получателя |
|---|---|---|---|---|
| `POST /api/v1/categories/categories:tree` | `getCategoriesTree` | Формирование дерева категорий | `app/modules/catalog/actions/get_categories_tree.go` | `resources/openapi/categories/paths.yaml:209` |
| `POST /api/v1/classifiers/brands:search` | `searchBrands` | Поиск брендов, удовлетворяющих фильтру | `app/modules/catalog/actions/search_brands.go` | `resources/openapi/classifiers/paths.yaml:465` |
| `POST /api/v1/classifiers/brands:search-one` | `searchOneBrands` | Search for an object of Brand | `app/modules/catalog/actions/get_brand.go` | `resources/openapi/classifiers/paths.yaml:492` |
### `sales_channels.customer_api_gateway` → `cms.cms_svc`

| HTTP | operation | summary | Вызывающий репозиторий | Контракт получателя |
|---|---|---|---|---|
| `POST /api/v1/contents/banners:search` | `searchBanners` | Search for objects of type Banner | `app/modules/cms/actions/search_banners.go` | `resources/openapi/contents/banners-paths.yaml:5` |
| `POST /api/v1/contents/pages:search` | `searchPages` | Search for objects of type Page | `app/modules/cms/actions/search_pages.go` | `resources/openapi/contents/pages-paths.yaml:5` |
| `POST /api/v1/seo/templates:search-one` | `searchOneSeoTemplate` | Search for an object of SeoTemplate | `app/modules/cms/actions/get_product_section.go` | `resources/openapi/seo/seo-templates-paths.yaml:100` |
### `sales_channels.customer_api_gateway` → `communication.communication_svc`

| HTTP | operation | summary | Вызывающий репозиторий | Контракт получателя |
|---|---|---|---|---|
| `POST /api/v1/notifications:mass-patch` | `massPatchNotifications` | Mass patching an object of Notification | `app/modules/communication/actions/mass_set_notification_viewed.go` | `public/api-docs/v1/notifications/paths.yaml:170` |
| `POST /api/v1/notifications:search` | `searchNotifications` | Search for objects of Notification | `app/modules/communication/actions/search_notifications.go` | `public/api-docs/v1/notifications/paths.yaml:143` |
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
### `sales_channels.customer_api_gateway` → `logistic.logistic_svc`

| HTTP | operation | summary | Вызывающий репозиторий | Контракт получателя |
|---|---|---|---|---|
| `POST /api/v1/delivery-prices/delivery-prices:checkout` | `checkoutDeliveryPrices` | Поиск объектов типа DeliveryPrice для чекаута | `app/modules/orders/actions/get_checkout_data.go` | `public/api-docs/v1/delivery-prices/paths.yaml:161` |
| `POST /api/v1/delivery-prices/delivery-prices:search-one` | `searchDeliveryPrice` | Поиск объекта типа DeliveryPrice | `app/modules/orders/actions/commit_order.go` | `public/api-docs/v1/delivery-prices/paths.yaml:132` |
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
### `sales_channels.customer_api_gateway` → `reviews.reviews_svc`

| HTTP | operation | summary | Вызывающий репозиторий | Контракт получателя |
|---|---|---|---|---|
| `DELETE /api/v1/reviews/reviews/{id}` | `deleteReview` | Удаление объекта типа Review | `app/modules/catalog/actions/delete_review.go` | `public/api-docs/v1/reviews/paths.yaml:77` |
| `GET /api/v1/reviews/reviews/{id}` | `getReview` | Запрос на получение объекта типа Review | `app/modules/catalog/actions/delete_review.go` | `public/api-docs/v1/reviews/paths.yaml:31` |
| `POST /api/v1/reviews/reviews` | `createReview` | Создание объекта типа Review | `app/modules/catalog/actions/create_review.go` | `public/api-docs/v1/reviews/paths.yaml:5` |
| `POST /api/v1/reviews/reviews:search` | `searchReviews` | Поиск объектов типа Review | `app/modules/catalog/actions/search_reviews.go` | `public/api-docs/v1/reviews/paths.yaml:120` |
### `sales_channels.customer_api_gateway` → `units.bu`

| HTTP | operation | summary | Вызывающий репозиторий | Контракт получателя |
|---|---|---|---|---|
| `DELETE /api/v1/b2b-clients/b2b-clients/{id}` | `deleteB2bClient` | Deleting an object of B2BClient | `app/modules/units/actions/create_b2b_client.go` | `public/api-docs/v1/b2b/b2b-clients-paths.yaml:80` |
| `POST /api/v1/b2b-clients/b2b-client-register` | `registerB2bClient` | Register new B2BClient | `app/modules/units/actions/create_b2b_client.go` | `public/api-docs/v1/b2b/b2b-clients-paths.yaml:147` |
| `POST /api/v1/sellers/sellers` | `createSeller` | Creating an object of Seller | `app/modules/units/actions/create_seller.go` | `public/api-docs/v1/sellers/paths.yaml:5` |
| `POST /api/v1/stores/stores:search` | `searchStores` | Получить список складов, удовлетворяющих условиям | `app/modules/orders/actions/commit_order.go` | `public/api-docs/v1/stores/paths.yaml:111` |

## Kafka

Подтверждённых Kafka-топиков, связанных с доменом, нет.
## Базы данных

- `Customer API Gateway` — datastore не показан: в `.env.example` есть DB_CONNECTION=postgres и DB_DATABASE=не задано, но подтверждённого использования БД нет. Единственная миграция — служебные `jobs`/`failed_jobs`; `bootstrap/jobs.go` пуст, `QUEUE_CONNECTION=sync`, запросов через фасады DB/Orm и моделей БД в коде нет. Это каркас Goravel, а не хранилище сервиса.

## Ограничения

HTTP и Kafka — подтверждённые статические связи кода. Связи пользователей, UI, Files, внешних систем и БД — курируемый контекст (основания в таблице выше), не проверенные сетевые вызовы. Runtime, реальный трафик, деплой, очереди и внешние сервисы не проверялись. Неподтверждённые кандидаты — в [coverage](../sources/coverage.md).
