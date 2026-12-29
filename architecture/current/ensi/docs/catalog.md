# Catalog — текущая архитектура Ensi

**Снимок:** 1.3 · **Дата наблюдения:** 2026-12-29. Это не ADR и не схема решения фичи. Полные ограничения — в [coverage](../sources/coverage.md), ревизии — в [manifest](../sources/manifest.json).

## Состав

- Состав домена в `platform.c4`: `catalog.catalog_cache`, `catalog.catalog_cache_db`, `catalog.catalog_cache_index`, `catalog.feed`, `catalog.feed_db`, `catalog.offers`, `catalog.offers_db`, `catalog.pim`, `catalog.pim_db`
- Логические сервисы: PIM, Offers, Catalog Cache, Feed.
- Сервисы из списка Go/PHP показаны одним логическим элементом: выбранная Go-реализация из `sources/facts.json`; стек указан в `technology`. Признаков deprecated у PHP-реализаций в источниках не найдено (см. coverage).

## Контекстные и хранилищные связи

Это не подтверждённые сетевые вызовы: пользовательский контекст, файловые связи и владение БД.

| От | К | Подпись | Основание |
|---|---|---|---|
| `catalog.feed` | `ensi_cloud` | Синхронизация каталога | PROJECT-MAP.md:90; projects/ensi/model/birdview-relations.c4 |
| `catalog.feed` | `marketplaces` | Товарные фиды | PROJECT-MAP.md:90; projects/ensi/model/birdview-relations.c4 |
| `catalog.pim` | `files.files_cache` | Файлы товаров | ARCHITECTURE.md:147; projects/ensi/model/birdview-relations.c4 |
| `catalog.feed` | `files.files_cache` | Файлы фидов | ARCHITECTURE.md:147; projects/ensi/model/birdview-relations.c4 |
| `catalog.pim` | `catalog.pim_db` | Хранение данных | database/migrations; .env.example (DB_CONNECTION, DB_DATABASE) |
| `catalog.offers` | `catalog.offers_db` | Хранение данных | database/migrations; .env.example (DB_CONNECTION, DB_DATABASE) |
| `catalog.catalog_cache` | `catalog.catalog_cache_db` | Хранение данных | database/migrations; .env.example (DB_CONNECTION, DB_DATABASE) |
| `catalog.feed` | `catalog.feed_db` | Хранение данных | database/migrations; .env.example (DB_CONNECTION, DB_DATABASE) |
| `catalog.catalog_cache` | `catalog.catalog_cache_index` | Поисковый индекс | config/elastic.go, config/elastic.php |

## HTTP-вызовы с доказательствами

### `backoffice.admin_gui_backend` → `catalog.catalog_cache`

| HTTP | operation | summary | Вызывающий репозиторий | Контракт получателя |
|---|---|---|---|---|
| `DELETE /api/v1/elastic/indexer-timestamps/{id}` | `deleteIndexerTimestamp` | Deleting an object of IndexerTimestamp | `app/Domain/Catalog/Actions/CatalogCache/DeleteIndexerTimestampAction.php` | `resources/openapi/elastic/indexer_timestamps_paths.yaml:64` |
| `PATCH /api/v1/elastic/indexer-timestamps/{id}` | `patchIndexerTimestamp` | Patching an object of IndexerTimestamp | `app/Domain/Catalog/Actions/CatalogCache/PatchIndexerTimestampAction.php` | `resources/openapi/elastic/indexer_timestamps_paths.yaml:34` |
| `POST /api/v1/brands/brands:search` | `searchBrands` | Search for objects of the type Brand | `app/Http/ApiV1/Modules/Catalog/Queries/CatalogCache/BrandsQuery.php` | `resources/openapi/brands/brands_paths.yaml:5` |
| `POST /api/v1/categories/actual-properties:search` | `searchActualCategoryProperties` | Search for objects of the type ActualCategoryProperties | `app/Http/ApiV1/Modules/Catalog/Queries/CatalogCache/ActualCategoryPropertiesQuery.php` | `resources/openapi/categories/actual_category_properties_paths.yaml:5` |
| `POST /api/v1/categories/categories:search` | `searchCategories` | Search for objects of the type Category | `app/Http/ApiV1/Modules/Catalog/Queries/CatalogCache/CategoriesQuery.php` | `resources/openapi/categories/categories_paths.yaml:5` |
| `POST /api/v1/common/entities:migrate` | `migrateEntities` | Start synchronization of data objects from master services | `app/Domain/Catalog/Actions/CatalogCache/MigrateEntitiesFromCatalogAction.php` | `resources/openapi/common/paths.yaml:5` |
| `POST /api/v1/common/failed-jobs:search` | `searchFailedJobs` | Search for objects of FailedJob | `app/Http/ApiV1/Modules/Catalog/Queries/CatalogCache/FailedJobsQuery.php` | `resources/openapi/common/paths.yaml:26` |
| `POST /api/v1/discounts/discounts:search` | `searchDiscounts` | Search for objects of Discount | `app/Http/ApiV1/Modules/Catalog/Queries/CatalogCache/DiscountsQuery.php` | `resources/openapi/discounts/discounts_paths.yaml:5` |
| `POST /api/v1/elastic/indexer-timestamps:search` | `searchIndexerTimestamps` | Search for objects of IndexerTimestamp | `app/Http/ApiV1/Modules/Catalog/Queries/CatalogCache/IndexerTimestampsQuery.php` | `resources/openapi/elastic/indexer_timestamps_paths.yaml:5` |
| `POST /api/v1/nameplates/nameplate-products:search` | `searchNameplateProducts` | Search for objects of the type NameplateProduct | `app/Http/ApiV1/Modules/Catalog/Queries/CatalogCache/NameplateProductsQuery.php` | `resources/openapi/nameplates/nameplate_products_paths.yaml:5` |
| `POST /api/v1/nameplates/nameplates:search` | `searchNameplates` | Search for objects of the type Nameplate | `app/Http/ApiV1/Modules/Catalog/Queries/CatalogCache/NameplatesQuery.php` | `resources/openapi/nameplates/nameplates_paths.yaml:5` |
| `POST /api/v1/offers/offers:search` | `searchOffers` | Search for objects of Offer | `app/Http/ApiV1/Modules/Catalog/Queries/CatalogCache/OffersQuery.php` | `resources/openapi/offers/offers_paths.yaml:5` |
| `POST /api/v1/products/images:search` | `searchImages` | Search for objects of Image | `app/Http/ApiV1/Modules/Catalog/Queries/CatalogCache/ImagesQuery.php` | `resources/openapi/products/images_paths.yaml:5` |
| `POST /api/v1/products/product-group-products:search` | `searchProductGroupProducts` | Search for objects of the type ProductGroupProducts | `app/Http/ApiV1/Modules/Catalog/Queries/CatalogCache/ProductGroupProductsQuery.php` | `resources/openapi/product_groups/product_group_products_paths.yaml:5` |
| `POST /api/v1/products/product-groups:search` | `searchProductGroups` | Search for objects of the type ProductGroups | `app/Http/ApiV1/Modules/Catalog/Queries/CatalogCache/ProductGroupsQuery.php` | `resources/openapi/product_groups/product_groups_paths.yaml:5` |
| `POST /api/v1/products/product-property-values:search` | `searchProductPropertyValues` | Search for objects of ProductPropertyValue | `app/Http/ApiV1/Modules/Catalog/Queries/CatalogCache/ProductPropertyValuesQuery.php` | `resources/openapi/products/product_property_values_paths.yaml:5` |
| `POST /api/v1/products/products:search` | `searchProducts` | Search for objects of Product | `app/Http/ApiV1/Modules/Catalog/Queries/CatalogCache/ProductsQuery.php` | `resources/openapi/products/products_paths.yaml:5` |
| `POST /api/v1/properties/properties:search` | `searchProperties` | Search for objects of the type Property | `app/Http/ApiV1/Modules/Catalog/Queries/CatalogCache/PropertiesQuery.php` | `resources/openapi/properties/properties_paths.yaml:5` |
| `POST /api/v1/properties/property-directory-values:search` | `searchPropertyDirectoryValues` | Search for objects of the type PropertyDirectoryValues | `app/Http/ApiV1/Modules/Catalog/Queries/CatalogCache/PropertyDirectoryValuesQuery.php` | `resources/openapi/property_directory_values/property_directory_values_paths.yaml:5` |
### `backoffice.admin_gui_backend` → `catalog.feed`

| HTTP | operation | summary | Вызывающий репозиторий | Контракт получателя |
|---|---|---|---|---|
| `GET /api/v1/cloud/cloud-integrations` | `getCloudIntegration` | Получение объекта типа CloudIntegration | `app/Domain/Catalog/Actions/Feeds/GetCloudIntegrationAction.php` | `public/api-docs/v1/cloud/paths.yaml:5` |
| `GET /api/v1/feeds/feed-settings/{id}` | `getFeedSettings` | Получение объекта типа FeedSettings | `app/Http/ApiV1/Modules/Catalog/Queries/Feeds/FeedSettingsQuery.php` | `public/api-docs/v1/feeds/paths.yaml:30` |
| `GET /api/v1/feeds/feeds/{id}` | `getFeed` | Получение объекта типа Feed | `app/Http/ApiV1/Modules/Catalog/Queries/Feeds/FeedsQuery.php` | `public/api-docs/v1/feeds/paths.yaml:104` |
| `PATCH /api/v1/cloud/cloud-integrations` | `patchCloudIntegration` | Изменение объектов типа CloudIntegration | `app/Domain/Catalog/Actions/Feeds/PatchCloudIntegrationAction.php` | `public/api-docs/v1/cloud/paths.yaml:47` |
| `PATCH /api/v1/feeds/feed-settings/{id}` | `patchFeedSettings` | Обновления части полей объекта типа FeedSettings | `app/Domain/Catalog/Actions/Feeds/PatchFeedSettingsAction.php` | `public/api-docs/v1/feeds/paths.yaml:50` |
| `POST /api/v1/categories/actual-category-properties:search` | `searchActualCategoryProperties` | Search for objects of type ActualCategoryProperty | `app/Http/ApiV1/Modules/Catalog/Queries/Feeds/ActualCategoryPropertiesQuery.php` | `public/api-docs/v1/categories/actual_category_properties_paths.yaml:5` |
| `POST /api/v1/cloud/cloud-integrations` | `createCloudIntegration` | Создание объекта типа CloudIntegration | `app/Domain/Catalog/Actions/Feeds/CreateCloudIntegrationAction.php` | `public/api-docs/v1/cloud/paths.yaml:23` |
| `POST /api/v1/common/entities:migrate` | `migrateEntities` | Start synchronization of data objects from master services | `app/Domain/Catalog/Actions/Feeds/MigrateEntitiesFromCatalogAction.php` | `public/api-docs/v1/common/paths.yaml:5` |
| `POST /api/v1/feeds/feed-settings` | `createFeedSettings` | Создание объекта типа FeedSettings | `app/Domain/Catalog/Actions/Feeds/CreateFeedSettingsAction.php` | `public/api-docs/v1/feeds/paths.yaml:5` |
| `POST /api/v1/feeds/feed-settings:search` | `searchFeedSettings` | Поиск объектов типа FeedSettings | `app/Http/ApiV1/Modules/Catalog/Queries/Feeds/FeedSettingsQuery.php` | `public/api-docs/v1/feeds/paths.yaml:79` |
| `POST /api/v1/feeds/feeds:search` | `searchFeeds` | Поиск объектов типа Feed | `app/Http/ApiV1/Modules/Catalog/Queries/Feeds/FeedsQuery.php` | `public/api-docs/v1/feeds/paths.yaml:125` |
### `backoffice.admin_gui_backend` → `catalog.offers`

| HTTP | operation | summary | Вызывающий репозиторий | Контракт получателя |
|---|---|---|---|---|
| `GET /api/v1/offers/offers/{id}` | `getOffer` | Запрос оффера по ID | `app/Http/ApiV1/Modules/Catalog/Queries/Offers/OffersQuery.php` | `public/api-docs/v1/offers/paths.yaml:5` |
| `GET /api/v1/stocks/stocks/{id}` | `getStock` | Запрос остатка по ID | `app/Http/ApiV1/Modules/Catalog/Queries/Offers/StocksQuery.php` | `public/api-docs/v1/stocks/paths.yaml:5` |
| `PATCH /api/v1/offers/offers/{id}` | `patchOffer` | Запрос на обновление отдельных полей оффера | `app/Domain/Catalog/Actions/Offers/PatchOfferAction.php` | `public/api-docs/v1/offers/paths.yaml:22` |
| `PATCH /api/v1/stocks/stocks/{id}` | `patchStock` | Запрос на обновление отдельных полей остатка | `app/Domain/Catalog/Actions/Offers/PatchStockAction.php` | `public/api-docs/v1/stocks/paths.yaml:22` |
| `POST /api/v1/common/entities:sync` | `syncEntities` | Запуск обновления данных сущностей из мастер систем | `app/Domain/Catalog/Actions/Offers/SyncOfferEntitiesAction.php` | `public/api-docs/v1/common/paths.yaml:5` |
| `POST /api/v1/common/failed-jobs:search` | `searchFailedJobs` | Search for objects of FailedJob | `app/Http/ApiV1/Modules/Catalog/Queries/Offers/FailedJobsQuery.php` | `public/api-docs/v1/common/paths.yaml:24` |
| `POST /api/v1/offers/offers:migrate` | `migrateOffers` | Запуск синхронизации состояния офферов относительно PIM и складов | `app/Domain/Catalog/Actions/Offers/MigrateEntitiesFromCatalogAction.php` | `public/api-docs/v1/offers/paths.yaml:74` |
| `POST /api/v1/offers/offers:search` | `searchOffers` | Поиск офферов, удовлетворяющих фильтру | `app/Http/ApiV1/Modules/Catalog/Queries/Offers/OffersQuery.php`, `app/Http/ApiV1/Modules/Orders/Queries/Orders/IncludeLoaders/OrderOffersLoader.php` | `public/api-docs/v1/offers/paths.yaml:47` |
| `POST /api/v1/stocks/stocks:search` | `searchStocks` | Поиск остатков, удовлетворяющих фильтру | `app/Http/ApiV1/Modules/Catalog/Queries/Offers/StocksQuery.php` | `public/api-docs/v1/stocks/paths.yaml:72` |
### `backoffice.admin_gui_backend` → `catalog.pim`

| HTTP | operation | summary | Вызывающий репозиторий | Контракт получателя |
|---|---|---|---|---|
| `DELETE /api/v1/categories/categories/{id}` | `deleteCategory` | Запрос на удаление категории | `app/Domain/Catalog/Actions/Categories/DeleteCategoryAction.php` | `resources/openapi/categories/paths.yaml:110` |
| `DELETE /api/v1/categories/properties/directory/{id}` | `deleteDirectoryValue` | Запрос на удаление значения справочника | `app/Domain/Catalog/Actions/Properties/DeleteDirectoryValueAction.php` | `resources/openapi/categories/paths.yaml:600` |
| `DELETE /api/v1/categories/properties/{id}` | `deleteProperty` | Запрос на удаление свойства | `app/Domain/Catalog/Actions/Properties/DeleteProductPropertyAction.php` | `resources/openapi/categories/paths.yaml:347` |
| `DELETE /api/v1/classifiers/brands/{id}` | `deleteBrand` | Запрос на удаление бренда по ID | `app/Domain/Catalog/Actions/Classifiers/Brands/DeleteBrandAction.php` | `resources/openapi/classifiers/paths.yaml:444` |
| `DELETE /api/v1/classifiers/product-statuses/{id}` | `deleteProductStatus` | Удаление объекта типа ProductStatusSetting | `app/Domain/Catalog/Actions/Classifiers/ProductStatuses/DeleteProductStatusAction.php` | `resources/openapi/classifiers/paths.yaml:109` |
| `DELETE /api/v1/products/product-groups/{id}` | `deleteProductGroup` | Deleting an object of ProductGroup | `app/Domain/Catalog/Actions/ProductGroups/DeleteProductGroupAction.php` | `resources/openapi/products/paths.yaml:580` |
| `DELETE /api/v1/products/products/{id}` | `deleteProduct` | Deleting an object of Product | `app/Domain/Catalog/Actions/Products/DeleteProductAction.php` | `resources/openapi/products/paths.yaml:112` |
| `DELETE /api/v1/products/products/{id}/attributes` | `deleteProductAttributes` | Deleting object of ProductAttribute | `app/Domain/Catalog/Actions/Products/DeleteProductAttributesAction.php` | `resources/openapi/products/paths.yaml:295` |
| `GET /api/v1/categories/categories/{id}` | `getCategory` | Запрос категории по ID | `app/Http/ApiV1/Modules/Catalog/Queries/Categories/CategoriesQuery.php` | `resources/openapi/categories/paths.yaml:31` |
| `GET /api/v1/categories/properties/directory/{id}` | `getDirectoryValue` | Возвращает данные значения справочника | `app/Http/ApiV1/Modules/Catalog/Queries/Properties/DirectoryValuesQuery.php` | `resources/openapi/categories/paths.yaml:520` |
| `GET /api/v1/categories/properties/{id}` | `getProperty` | Получение данных свойства | `app/Http/ApiV1/Modules/Catalog/Queries/Properties/ProductPropertiesQuery.php` | `resources/openapi/categories/paths.yaml:264` |
| `GET /api/v1/classifiers/brands/{id}` | `getBrand` | Запрос бренда по ID | `app/Http/ApiV1/Modules/Catalog/Queries/Classifiers/BrandsQuery.php` | `resources/openapi/classifiers/paths.yaml:368` |
| `GET /api/v1/classifiers/product-fields/{id}` | `getProductField` | Получение настроек поля по идентификатору | `app/Http/ApiV1/Modules/Catalog/Queries/Products/ProductFieldsQuery.php` | `resources/openapi/classifiers/paths.yaml:290` |
| `GET /api/v1/classifiers/product-statuses/{id}` | `getProductStatus` | Получение объекта типа ProductStatusSetting по идентификатору | `app/Http/ApiV1/Modules/Catalog/Queries/Classifiers/ProductStatusesQuery.php` | `resources/openapi/classifiers/paths.yaml:58` |
| `GET /api/v1/imports/products/{id}` | `getProductImport` | Get the object of ProductImport by ID | `app/Http/ApiV1/Modules/Catalog/Queries/Imports/ProductsImportsQuery.php` | `resources/openapi/imports/paths.yaml:60` |
| `GET /api/v1/products/product-groups/{id}` | `getProductGroup` | Get the object of ProductGroup by ID | `app/Http/ApiV1/Modules/Catalog/Queries/ProductGroups/ProductGroupsQuery.php` | `resources/openapi/products/paths.yaml:501` |
| `GET /api/v1/products/products/{id}` | `getProductDraft` | Get the object of ProductDraft by ID | `app/Http/ApiV1/Modules/Catalog/Queries/Products/ProductDraftsQuery.php` | `resources/openapi/products/paths.yaml:33` |
| `GET /api/v1/products/published/{id}` | `getProduct` | Get the object of Product by ID | `app/Http/ApiV1/Modules/Catalog/Queries/Products/ProductsPimQuery.php` | `resources/openapi/products/paths.yaml:448` |
| `PATCH /api/v1/categories/properties/{id}` | `patchProperty` | Запрос на обновление отдельных атрибутов свойства | `app/Domain/Catalog/Actions/Properties/PatchProductPropertyAction.php` | `resources/openapi/categories/paths.yaml:317` |
| `PATCH /api/v1/classifiers/brands/{id}` | `patchBrand` | Обновляет отдельные поля бренда | `app/Domain/Catalog/Actions/Classifiers/Brands/PatchBrandAction.php` | `resources/openapi/classifiers/paths.yaml:416` |
| `PATCH /api/v1/classifiers/product-fields/{id}` | `patchProductField` | Обновление настроек поля товара | `app/Domain/Catalog/Actions/Products/PatchProductFieldAction.php` | `resources/openapi/classifiers/paths.yaml:310` |
| `PATCH /api/v1/classifiers/product-statuses/{id}` | `patchProductStatus` | Изменение объекта типа ProductStatusSetting | `app/Domain/Catalog/Actions/Classifiers/ProductStatuses/PatchProductStatusAction.php` | `resources/openapi/classifiers/paths.yaml:81` |
| `PATCH /api/v1/products/product-groups/{id}` | `patchProductGroup` | Patching an object of ProductGroup | `app/Domain/Catalog/Actions/ProductGroups/PatchProductGroupAction.php` | `resources/openapi/products/paths.yaml:552` |
| `PATCH /api/v1/products/products/{id}` | `patchProduct` | Patching an object of Product | `app/Domain/Catalog/Actions/Products/PatchProductAction.php` | `resources/openapi/products/paths.yaml:84` |
| `PATCH /api/v1/products/products/{id}/attributes` | `patchProductAttributes` | Patching product attributes | `app/Domain/Catalog/Actions/Products/PatchAttributeValuesAction.php` | `resources/openapi/products/paths.yaml:267` |
| `PATCH /api/v1/products/products/{id}/images` | `patchProductImages` | Patching product images | `app/Domain/Catalog/Actions/Products/PatchProductImagesAction.php` | `resources/openapi/products/paths.yaml:209` |
| `POST /api/v1/categories/actual-category-properties:search` | `searchActualCategoryProperties` | Search for objects of ActualCategoryProperty | `app/Http/ApiV1/Modules/Catalog/Queries/Categories/ActualCategoryPropertiesQuery.php` | `resources/openapi/categories/paths.yaml:650` |
| `POST /api/v1/categories/categories` | `createCategory` | Запрос на создание новой категории | `app/Domain/Catalog/Actions/Categories/CreateCategoryAction.php` | `resources/openapi/categories/paths.yaml:5` |
| `POST /api/v1/categories/categories/{id}:bind-properties` | `bindCategoryProperties` | Запрос на изменение привязанных к категории атрибутов | `app/Domain/Catalog/Actions/Categories/BindCategoryPropertiesAction.php` | `resources/openapi/categories/paths.yaml:131` |
| `POST /api/v1/categories/categories:actualize` | `actualizeCategories` | Actualize all categories | `app/Domain/Catalog/Actions/Categories/ActualizeCategoriesAction.php` | `resources/openapi/categories/paths.yaml:677` |
| `POST /api/v1/categories/categories:search` | `searchCategories` | Поиск категорий, удовлетворяющих фильтру | `app/Http/ApiV1/Modules/Catalog/Queries/Categories/CategoriesQuery.php` | `resources/openapi/categories/paths.yaml:182` |
| `POST /api/v1/categories/categories:tree` | `getCategoriesTree` | Формирование дерева категорий | `app/Http/ApiV1/Modules/Catalog/Queries/Categories/CategoriesTreeQuery.php` | `resources/openapi/categories/paths.yaml:209` |
| `POST /api/v1/categories/properties` | `createProperty` | Запрос на создание нового свойства | `app/Domain/Catalog/Actions/Properties/CreateProductPropertyAction.php` | `resources/openapi/categories/paths.yaml:238` |
| `POST /api/v1/categories/properties/directory:preload-file` | `preloadDirectoryValueFile` | Загрузка файла для значения справочника | `app/Domain/Catalog/Actions/Properties/PreloadDirectoryFileAction.php` | `resources/openapi/categories/paths.yaml:497` |
| `POST /api/v1/categories/properties/directory:preload-image` | `preloadDirectoryValueImage` | Загрузка картинки для значения справочника | `app/Domain/Catalog/Actions/Properties/PreloadDirectoryImageAction.php` | `resources/openapi/categories/paths.yaml:474` |
| `POST /api/v1/categories/properties/directory:search` | `searchDirectoryValues` | Поиск значений справочников, удовлетворяющих фильтру | `app/Http/ApiV1/Modules/Catalog/Queries/Properties/DirectoryValuesQuery.php` | `resources/openapi/categories/paths.yaml:623` |
| `POST /api/v1/categories/properties/{id}:add-directories` | `createDirectoryValues` | Запрос на создание новых значений справочника | `app/Domain/Catalog/Actions/Properties/MassCreateDirectoryValueAction.php` | `resources/openapi/categories/paths.yaml:444` |
| `POST /api/v1/categories/properties/{id}:add-directory` | `createDirectoryValue` | Запрос на создание нового значения справочника | `app/Domain/Catalog/Actions/Properties/CreateDirectoryValueAction.php` | `resources/openapi/categories/paths.yaml:414` |
| `POST /api/v1/categories/properties:search` | `searchProperties` | Поиск свойств, удовлетворяющих фильтру | `app/Http/ApiV1/Modules/Catalog/Queries/Properties/ProductPropertiesQuery.php` | `resources/openapi/categories/paths.yaml:387` |
| `POST /api/v1/classifiers/brands` | `createBrand` | Запрос на создание нового бренда | `app/Domain/Catalog/Actions/Classifiers/Brands/CreateBrandAction.php` | `resources/openapi/classifiers/paths.yaml:340` |
| `POST /api/v1/classifiers/brands/{id}:delete-image` | `deleteBrandImage` | Удаление текущей картинки бренда | `app/Domain/Catalog/Actions/Classifiers/Brands/DeleteBrandImageAction.php` | `resources/openapi/classifiers/paths.yaml:569` |
| `POST /api/v1/classifiers/brands/{id}:upload-image` | `uploadBrandImage` | Загрузка картинки для бренда | `app/Domain/Catalog/Actions/Classifiers/Brands/SaveBrandImageAction.php` | `resources/openapi/classifiers/paths.yaml:540` |
| `POST /api/v1/classifiers/brands:preload-image` | `preloadBrandImage` | Загрузка картинки для бренда | `app/Domain/Catalog/Actions/Classifiers/Brands/PreloadBrandImageAction.php` | `resources/openapi/classifiers/paths.yaml:591` |
| `POST /api/v1/classifiers/brands:search` | `searchBrands` | Поиск брендов, удовлетворяющих фильтру | `app/Http/ApiV1/Modules/Catalog/Queries/Classifiers/BrandsQuery.php` | `resources/openapi/classifiers/paths.yaml:465` |
| `POST /api/v1/classifiers/product-fields:search` | `searchProductFields` | Поиск полей товаров, удовлетворяющих условиям отбора | `app/Http/ApiV1/Modules/Catalog/Queries/Products/ProductFieldsQuery.php` | `resources/openapi/classifiers/paths.yaml:264` |
| `POST /api/v1/classifiers/product-statuses` | `createProductStatus` | Создание объекта типа ProductStatusSetting | `app/Domain/Catalog/Actions/Classifiers/ProductStatuses/CreateProductStatusAction.php` | `resources/openapi/classifiers/paths.yaml:32` |
| `POST /api/v1/classifiers/product-statuses/{id}:set-previous` | `setPreviousProductStatuses` | Установка статусов из которых можно перейти в текущий | `app/Domain/Catalog/Actions/Classifiers/ProductStatuses/SetPreviousProductStatusesAction.php` | `resources/openapi/classifiers/paths.yaml:158` |
| `POST /api/v1/classifiers/product-statuses:next` | `nextProductStatuses` | Получение доступных статусов из текущего | `app/Domain/Catalog/Actions/Classifiers/ProductStatuses/GetNextProductStatusesAction.php` | `resources/openapi/classifiers/paths.yaml:132` |
| `POST /api/v1/classifiers/product-statuses:search` | `searchProductStatuses` | Поиск объектов типа ProductStatusSetting | `app/Http/ApiV1/Modules/Catalog/Queries/Classifiers/ProductStatusesQuery.php` | `resources/openapi/classifiers/paths.yaml:5` |
| `POST /api/v1/common/bulk-operations:search` | `searchBulkOperations` | Search for objects of BulkOperation | `app/Http/ApiV1/Modules/Catalog/Queries/PimCommon/BulkOperationsQuery.php` | `resources/openapi/common/paths.yaml:5` |
| `POST /api/v1/common/failed-jobs:search` | `searchFailedJobs` | Search for objects of FailedJob | `app/Http/ApiV1/Modules/Catalog/Queries/PimCommon/FailedJobsQuery.php` | `resources/openapi/common/paths.yaml:31` |
| `POST /api/v1/imports/product-warnings:search` | `searchProductImportWarnings` | Search for objects of ProductImportWarning | `app/Http/ApiV1/Modules/Catalog/Queries/Imports/ProductImportWarningsQuery.php` | `resources/openapi/imports/paths.yaml:85` |
| `POST /api/v1/imports/products` | `createProductImport` | Creating an object of ProductImport and starting import | `app/Domain/Catalog/Actions/Imports/CreateProductsImportAction.php` | `resources/openapi/imports/paths.yaml:5` |
| `POST /api/v1/imports/products:preload-file` | `preloadImportFile` | Uploading a file for ProductImport | `app/Domain/Catalog/Actions/Imports/PreloadImportFileAction.php` | `resources/openapi/imports/paths.yaml:112` |
| `POST /api/v1/imports/products:search` | `searchProductImports` | Search for objects of ProductImport | `app/Http/ApiV1/Modules/Catalog/Queries/Imports/ProductsImportsQuery.php` | `resources/openapi/imports/paths.yaml:33` |
| `POST /api/v1/products/product-events:search` | `searchProductEvents` | Search for product events | `app/Http/ApiV1/Modules/Catalog/Queries/ProductEvents/ProductEventsQuery.php` | `resources/openapi/products/paths.yaml:764` |
| `POST /api/v1/products/product-groups` | `createProductGroup` | Creating an object of ProductGroup | `app/Domain/Catalog/Actions/ProductGroups/CreateProductGroupAction.php` | `resources/openapi/products/paths.yaml:473` |
| `POST /api/v1/products/product-groups/{id}:bind-products` | `bindProductGroupProducts` | Changing product links in a ProductGroup | `app/Domain/Catalog/Actions/ProductGroups/BindProductGroupProductsAction.php` | `resources/openapi/products/paths.yaml:599` |
| `POST /api/v1/products/product-groups:mass-delete` | `deleteProductGroups` | Mass deleting of ProductGroups | `app/Domain/Catalog/Actions/ProductGroups/DeleteManyProductGroupsAction.php` | `resources/openapi/products/paths.yaml:629` |
| `POST /api/v1/products/product-groups:search` | `searchProductGroups` | Search for objects of ProductGroup | `app/Http/ApiV1/Modules/Catalog/Queries/ProductGroups/ProductGroupsQuery.php` | `resources/openapi/products/paths.yaml:648` |
| `POST /api/v1/products/product-groups:search-one` | `searchOneProductGroup` | Search for an object of ProductGroup | `app/Http/ApiV1/Modules/Catalog/Queries/ProductGroups/ProductGroupsQuery.php` | `resources/openapi/products/paths.yaml:675` |
| `POST /api/v1/products/products` | `createProduct` | Creating an object of Product | `app/Domain/Catalog/Actions/Products/CreateProductAction.php` | `resources/openapi/products/paths.yaml:5` |
| `POST /api/v1/products/products/{id}:delete-image` | `deleteProductImage` | Deleting product image | `app/Domain/Catalog/Actions/Products/DeleteProductImageAction.php` | `resources/openapi/products/paths.yaml:734` |
| `POST /api/v1/products/products/{id}:upload-image` | `uploadProductImage` | Uploading product image | `app/Domain/Catalog/Actions/Products/UploadProductImageAction.php` | `resources/openapi/products/paths.yaml:704` |
| `POST /api/v1/products/products:common-attributes` | `getProductsCommonAttributes` | Getting common attributes for selected products | `app/Domain/Catalog/Actions/Products/GetProductsCommonAttributesAction.php` | `resources/openapi/products/paths.yaml:394` |
| `POST /api/v1/products/products:mass-patch` | `massPatchProducts` | Mass patching of object Product | `app/Domain/Catalog/Actions/Products/MassPatchProductsAction.php` | `resources/openapi/products/paths.yaml:344` |
| `POST /api/v1/products/products:mass-patch-by-query` | `massPatchProductsByQuery` | Mass patching of object Product by filter | `app/Domain/Catalog/Actions/Products/MassPatchProductsByQueryAction.php` | `resources/openapi/products/paths.yaml:368` |
| `POST /api/v1/products/products:preload-image` | `preloadProductImage` | Upload image for product or product attribute | `app/Domain/Catalog/Actions/Products/PreloadProductImageAction.php` | `resources/openapi/products/paths.yaml:158` |
| `POST /api/v1/products/products:search` | `searchProductDrafts` | Search for objects of ProductDraft | `app/Http/ApiV1/Modules/Catalog/Queries/Products/ProductDraftsQuery.php` | `resources/openapi/products/paths.yaml:131` |
| `POST /api/v1/products/published:search` | `searchProducts` | Search for objects of Product | `app/Http/ApiV1/Modules/Catalog/Queries/Products/ProductsPimQuery.php`, `app/Http/ApiV1/Modules/Catalog/Queries/Reviews/ReviewsQuery.php`, `app/Http/ApiV1/Modules/Cms/Queries/IncludeLoaders/CmsProductsLoader.php` | `resources/openapi/products/paths.yaml:421` |
| `POST /api/v1/support/temp-files:search` | `searchTempFiles` | Search for objects of TempFile | `app/Http/ApiV1/Modules/Catalog/Queries/PimCommon/TempFilesQuery.php` | `resources/openapi/support/paths.yaml:5` |
| `PUT /api/v1/categories/categories/{id}` | `replaceCategory` | Запрос на обновление категории | `app/Domain/Catalog/Actions/Categories/ReplaceCategoryAction.php` | `resources/openapi/categories/paths.yaml:54` |
| `PUT /api/v1/categories/properties/directory/{id}` | `replaceDirectoryValue` | Запрос на обновление значения справочника | `app/Domain/Catalog/Actions/Properties/ReplaceDirectoryValueAction.php` | `resources/openapi/categories/paths.yaml:540` |
| `PUT /api/v1/categories/properties/{id}` | `replaceProperty` | Запрос на обновление свойства | `app/Domain/Catalog/Actions/Properties/ReplaceProductPropertyAction.php` | `resources/openapi/categories/paths.yaml:287` |
| `PUT /api/v1/classifiers/brands/{id}` | `replaceBrand` | Запрос на обновление бренда | `app/Domain/Catalog/Actions/Classifiers/Brands/ReplaceBrandAction.php` | `resources/openapi/classifiers/paths.yaml:388` |
| `PUT /api/v1/products/products/{id}` | `replaceProduct` | Replacing an object of Product | `app/Domain/Catalog/Actions/Products/ReplaceProductAction.php` | `resources/openapi/products/paths.yaml:56` |
| `PUT /api/v1/products/products/{id}/attributes` | `replaceProductAttributes` | Replacing all product attributes | `app/Domain/Catalog/Actions/Products/ReplaceAttributeValuesAction.php` | `resources/openapi/products/paths.yaml:239` |
| `PUT /api/v1/products/products/{id}/images` | `replaceProductImages` | Replacing all product images | `app/Domain/Catalog/Actions/Products/ReplaceProductImagesAction.php` | `resources/openapi/products/paths.yaml:181` |
### `catalog.catalog_cache` → `catalog.offers`

| HTTP | operation | summary | Вызывающий репозиторий | Контракт получателя |
|---|---|---|---|---|
| `POST /api/v1/offers/offers:search` | `searchOffers` | Поиск офферов, удовлетворяющих фильтру | `app/modules/common/actions/migrate/entities_from_offers.go` | `public/api-docs/v1/offers/paths.yaml:47` |
### `catalog.catalog_cache` → `catalog.pim`

| HTTP | operation | summary | Вызывающий репозиторий | Контракт получателя |
|---|---|---|---|---|
| `POST /api/v1/categories/categories:search` | `searchCategories` | Поиск категорий, удовлетворяющих фильтру | `app/modules/common/actions/migrate/entities_from_pim.go` | `resources/openapi/categories/paths.yaml:182` |
| `POST /api/v1/categories/properties/directory:search` | `searchDirectoryValues` | Поиск значений справочников, удовлетворяющих фильтру | `app/modules/common/actions/migrate/entities_from_pim.go` | `resources/openapi/categories/paths.yaml:623` |
| `POST /api/v1/categories/properties:search` | `searchProperties` | Поиск свойств, удовлетворяющих фильтру | `app/modules/common/actions/migrate/entities_from_pim.go` | `resources/openapi/categories/paths.yaml:387` |
| `POST /api/v1/classifiers/brands:search` | `searchBrands` | Поиск брендов, удовлетворяющих фильтру | `app/modules/common/actions/migrate/entities_from_pim.go` | `resources/openapi/classifiers/paths.yaml:465` |
| `POST /api/v1/products/product-groups:search` | `searchProductGroups` | Search for objects of ProductGroup | `app/modules/common/actions/migrate/entities_from_pim.go` | `resources/openapi/products/paths.yaml:648` |
| `POST /api/v1/products/published:search` | `searchProducts` | Search for objects of Product | `app/modules/common/actions/migrate/entities_from_pim.go` | `resources/openapi/products/paths.yaml:421` |
### `catalog.catalog_cache` → `cms.cms_svc`

| HTTP | operation | summary | Вызывающий репозиторий | Контракт получателя |
|---|---|---|---|---|
| `POST /api/v1/nameplates/nameplates:search` | `searchNameplates` | Search for objects of Nameplate | `app/modules/common/actions/migrate/entities_from_cms.go` | `resources/openapi/nameplates/nameplates-paths.yaml:102` |
### `catalog.catalog_cache` → `marketing.marketing_svc`

| HTTP | operation | summary | Вызывающий репозиторий | Контракт получателя |
|---|---|---|---|---|
| `POST /api/v1/calculators/catalog` | `calculateCatalog` | Рассчитать скидки для каталога | `app/modules/discounts/actions/calculate_discounts.go` | `public/api-docs/v1/calculators/paths.yaml:5` |
### `catalog.feed` → `catalog.offers`

| HTTP | operation | summary | Вызывающий репозиторий | Контракт получателя |
|---|---|---|---|---|
| `POST /api/v1/offers/offers:search` | `searchOffers` | Поиск офферов, удовлетворяющих фильтру | `app/Domain/Offers/Actions/MigrateEntitiesFromCatalogAction.php` | `public/api-docs/v1/offers/paths.yaml:47` |
| `POST /api/v1/stocks/stocks:search` | `searchStocks` | Поиск остатков, удовлетворяющих фильтру | `app/Domain/Offers/Actions/MigrateEntitiesFromCatalogAction.php` | `public/api-docs/v1/stocks/paths.yaml:72` |
### `catalog.feed` → `catalog.pim`

| HTTP | operation | summary | Вызывающий репозиторий | Контракт получателя |
|---|---|---|---|---|
| `POST /api/v1/categories/actual-category-properties:search` | `searchActualCategoryProperties` | Search for objects of ActualCategoryProperty | `app/Domain/Offers/Actions/MigrateEntitiesFromCatalogAction.php` | `resources/openapi/categories/paths.yaml:650` |
| `POST /api/v1/categories/categories:search` | `searchCategories` | Поиск категорий, удовлетворяющих фильтру | `app/Domain/Offers/Actions/MigrateEntitiesFromCatalogAction.php` | `resources/openapi/categories/paths.yaml:182` |
| `POST /api/v1/categories/properties/directory:search` | `searchDirectoryValues` | Поиск значений справочников, удовлетворяющих фильтру | `app/Domain/Offers/Actions/MigrateEntitiesFromCatalogAction.php` | `resources/openapi/categories/paths.yaml:623` |
| `POST /api/v1/categories/properties:search` | `searchProperties` | Поиск свойств, удовлетворяющих фильтру | `app/Domain/Offers/Actions/MigrateEntitiesFromCatalogAction.php` | `resources/openapi/categories/paths.yaml:387` |
| `POST /api/v1/classifiers/brands:search` | `searchBrands` | Поиск брендов, удовлетворяющих фильтру | `app/Domain/Offers/Actions/MigrateEntitiesFromCatalogAction.php` | `resources/openapi/classifiers/paths.yaml:465` |
| `POST /api/v1/products/product-groups:search` | `searchProductGroups` | Search for objects of ProductGroup | `app/Domain/Offers/Actions/MigrateEntitiesFromCatalogAction.php` | `resources/openapi/products/paths.yaml:648` |
| `POST /api/v1/products/published:search` | `searchProducts` | Search for objects of Product | `app/Domain/Offers/Actions/MigrateEntitiesFromCatalogAction.php` | `resources/openapi/products/paths.yaml:421` |
### `catalog.feed` → `marketing.marketing_svc`

| HTTP | operation | summary | Вызывающий репозиторий | Контракт получателя |
|---|---|---|---|---|
| `POST /api/v1/calculators/catalog` | `calculateCatalog` | Рассчитать скидки для каталога | `app/Domain/Discounts/Actions/CalculateDiscountsAction.php` | `public/api-docs/v1/calculators/paths.yaml:5` |
### `catalog.offers` → `catalog.pim`

| HTTP | operation | summary | Вызывающий репозиторий | Контракт получателя |
|---|---|---|---|---|
| `POST /api/v1/products/published:search` | `searchProducts` | Search for objects of Product | `app/Domain/Offers/Actions/Offers/MigrateEntitiesFromCatalogAction.php`, `app/Domain/Offers/Actions/Offers/RefreshOffersDataAction.php` | `resources/openapi/products/paths.yaml:421` |
### `catalog.offers` → `units.bu`

| HTTP | operation | summary | Вызывающий репозиторий | Контракт получателя |
|---|---|---|---|---|
| `POST /api/v1/stores/stores:search` | `searchStores` | Получить список складов, удовлетворяющих условиям | `app/Domain/Offers/Actions/Offers/MigrateEntitiesFromCatalogAction.php`, `app/Domain/Stocks/Actions/Stocks/AutoCreateBaseStocksByOfferAction.php`, `app/Domain/Stocks/Actions/Stocks/RefreshStocksDataAction.php` | `public/api-docs/v1/stores/paths.yaml:111` |
### `cms.cms_svc` → `catalog.catalog_cache`

| HTTP | operation | summary | Вызывающий репозиторий | Контракт получателя |
|---|---|---|---|---|
| `POST /api/v1/elastic-offers/offers:search-one` | `searchOneElasticOffer` | Search for object of Offers | `app/modules/seo/actions/fill_template.go` | `resources/openapi/elastic_offers/paths.yaml:33` |
### `cms.cms_svc` → `catalog.pim`

| HTTP | operation | summary | Вызывающий репозиторий | Контракт получателя |
|---|---|---|---|---|
| `GET /api/v1/products/published/{id}` | `getProduct` | Get the object of Product by ID | `app/modules/common/actions/validate_products.go` | `resources/openapi/products/paths.yaml:448` |
| `POST /api/v1/products/published:search` | `searchProducts` | Search for objects of Product | `app/modules/common/actions/validate_products.go` | `resources/openapi/products/paths.yaml:421` |
### `communication.communication_svc` → `catalog.offers`

| HTTP | operation | summary | Вызывающий репозиторий | Контракт получателя |
|---|---|---|---|---|
| `POST /api/v1/offers/offers:search` | `searchOffers` | Поиск офферов, удовлетворяющих фильтру | `app/Domain/Events/Actions/Orders/AdminOrderMailNotify.php`, `app/Domain/Templates/Loaders/OfferProductLoader.php` | `public/api-docs/v1/offers/paths.yaml:47` |
### `communication.communication_svc` → `catalog.pim`

| HTTP | operation | summary | Вызывающий репозиторий | Контракт получателя |
|---|---|---|---|---|
| `POST /api/v1/products/published:search` | `searchProducts` | Search for objects of Product | `app/Domain/Events/Actions/Orders/AdminOrderMailNotify.php`, `app/Domain/Templates/Loaders/OfferProductLoader.php` | `resources/openapi/products/paths.yaml:421` |
### `customers.crm` → `catalog.pim`

| HTTP | operation | summary | Вызывающий репозиторий | Контракт получателя |
|---|---|---|---|---|
| `POST /api/v1/products/published:search` | `searchProducts` | Search for objects of Product | `app/Domain/Customers/Actions/SyncPreferenceAction.php`, `app/Domain/Kafka/Actions/Listen/ListenOrderAction.php` | `resources/openapi/products/paths.yaml:421` |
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
### `orders.oms` → `catalog.offers`

| HTTP | operation | summary | Вызывающий репозиторий | Контракт получателя |
|---|---|---|---|---|
| `POST /api/v1/offers/offers:search` | `searchOffers` | Поиск офферов, удовлетворяющих фильтру | `app/modules/orders/actions/load_order_catalog.go` | `public/api-docs/v1/offers/paths.yaml:47` |
| `POST /api/v1/stocks/stocks:reserve` | `reserveStocks` | Резервирование стоков | `app/modules/orders/actions/commit_order_steps.go` | `public/api-docs/v1/stocks/paths.yaml:47` |
### `orders.oms` → `catalog.pim`

| HTTP | operation | summary | Вызывающий репозиторий | Контракт получателя |
|---|---|---|---|---|
| `POST /api/v1/products/published:search` | `searchProducts` | Search for objects of Product | `app/modules/orders/actions/load_order_catalog.go` | `resources/openapi/products/paths.yaml:421` |
### `reviews.reviews_svc` → `catalog.pim`

| HTTP | operation | summary | Вызывающий репозиторий | Контракт получателя |
|---|---|---|---|---|
| `GET /api/v1/products/published/{id}` | `getProduct` | Get the object of Product by ID | `app/Domain/Reviews/Actions/CreateReviewAction.php` | `resources/openapi/products/paths.yaml:448` |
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

## Kafka

### `catalog.fact.actual-category-properties.1`

- Публикуют: `catalog.pim` — `app/modules/categories/kafka/category.go:77`
- Подписаны: `catalog.catalog_cache` — `app/modules/categories/kafka/messages.go:7`, `bootstrap/kafka.go:27`; `catalog.feed` — `app/Domain/Kafka/Actions/Listen/ListenActualCategoryPropertyAction.php:9`, `config/kafka-consumer.php:77`

### `catalog.fact.brands.1`

- Публикуют: `catalog.pim` — `app/modules/classifiers/kafka/brand.go:13`, `app/modules/classifiers/kafka/brand.go:51`
- Подписаны: `catalog.catalog_cache` — `app/modules/brands/kafka/message.go:5`, `bootstrap/kafka.go:21`; `catalog.feed` — `app/Domain/Kafka/Actions/Listen/ListenBrandAction.php:9`, `config/kafka-consumer.php:45`

### `catalog.fact.categories.1`

- Публикуют: `catalog.pim` — `app/modules/categories/kafka/category.go:53`
- Подписаны: `catalog.catalog_cache` — `app/modules/categories/kafka/messages.go:6`, `bootstrap/kafka.go:22`; `catalog.feed` — `app/Domain/Kafka/Actions/Listen/ListenCategoryAction.php:9`, `config/kafka-consumer.php:53`

### `catalog.fact.category-product-links.1`

- Публикуют: `catalog.pim` — `app/modules/categories/kafka/category_product_link.go:28`
- Подписаны: `catalog.catalog_cache` — `app/modules/categories/kafka/messages.go:8`, `bootstrap/kafka.go:26`; `catalog.feed` — `app/Domain/Kafka/Actions/Listen/ListenCategoryProductLinkAction.php:9`, `config/kafka-consumer.php:93`

### `catalog.fact.offers.1`

- Публикуют: `catalog.offers` — `app/Domain/Kafka/Actions/Send/SendOfferEventAction.php:17`
- Подписаны: `catalog.catalog_cache` — `app/modules/offers/kafka/message.go:5`, `bootstrap/kafka.go:32`; `catalog.feed` — `app/Domain/Kafka/Actions/Listen/ListenOfferAction.php:9`, `config/kafka-consumer.php:29`

### `catalog.fact.product-group-products.1`

- Публикуют: `catalog.pim` — `app/modules/products/kafka/group.go:56`
- Подписаны: `catalog.catalog_cache` — `app/modules/product_groups/kafka/messages.go:7`, `bootstrap/kafka.go:35`; `catalog.feed` — `app/Domain/Kafka/Actions/Listen/ListenProductGroupProductAction.php:9`, `config/kafka-consumer.php:117`

### `catalog.fact.product-groups.1`

- Публикуют: `catalog.pim` — `app/modules/products/kafka/group.go:36`
- Подписаны: `catalog.catalog_cache` — `app/modules/product_groups/kafka/messages.go:6`, `bootstrap/kafka.go:34`; `catalog.feed` — `app/Domain/Kafka/Actions/Listen/ListenProductGroupAction.php:9`, `config/kafka-consumer.php:109`

### `catalog.fact.products.1`

- Публикуют: `catalog.pim` — `app/modules/products/kafka/product.go:177`
- Подтверждённых подписчиков в коде нет.

### `catalog.fact.properties.1`

- Публикуют: `catalog.pim` — `app/modules/categories/kafka/property.go:42`
- Подписаны: `catalog.catalog_cache` — `app/modules/properties/kafka/message.go:5`, `bootstrap/kafka.go:23`; `catalog.feed` — `app/Domain/Kafka/Actions/Listen/ListenPropertyAction.php:9`, `config/kafka-consumer.php:69`

### `catalog.fact.property-directory-values.1`

- Публикуют: `catalog.pim` — `app/modules/categories/kafka/directory_value.go:28`
- Подписаны: `catalog.catalog_cache` — `app/modules/property_directory_values/kafka/message.go:5`, `bootstrap/kafka.go:24`; `catalog.feed` — `app/Domain/Kafka/Actions/Listen/ListenPropertyDirectoryValueAction.php:9`, `config/kafka-consumer.php:61`

### `catalog.fact.published-images.1`

- Публикуют: `catalog.pim` — `app/modules/products/kafka/image.go:30`
- Подписаны: `catalog.catalog_cache` — `app/modules/products/kafka/messages.go:6`, `bootstrap/kafka.go:29`

### `catalog.fact.published-products.1`

- Публикуют: `catalog.pim` — `app/modules/products/kafka/product.go:246`
- Подписаны: `catalog.catalog_cache` — `app/modules/products/kafka/messages.go:7`, `bootstrap/kafka.go:31`; `catalog.feed` — `app/Domain/Kafka/Actions/Listen/ListenPublishedProductAction.php:9`, `config/kafka-consumer.php:85`; `catalog.offers` — `app/Domain/Kafka/Actions/Listen/ListenPublishedProductAction.php:12`, `config/kafka-consumer.php:18`

### `catalog.fact.published-property-values.1`

- Публикуют: `catalog.pim` — `app/modules/products/kafka/property_value.go:50`
- Подписаны: `catalog.catalog_cache` — `app/modules/products/kafka/messages.go:8`, `bootstrap/kafka.go:30`; `catalog.feed` — `app/Domain/Kafka/Actions/Listen/ListenPublishedPropertyValueAction.php:9`, `config/kafka-consumer.php:101`

### `catalog.fact.stocks.1`

- Публикуют: `catalog.offers` — `app/Domain/Kafka/Actions/Send/SendStockEventAction.php:17`
- Подписаны: `catalog.feed` — `app/Domain/Kafka/Actions/Listen/ListenStockAction.php:9`, `config/kafka-consumer.php:37`

### `cms.fact.nameplate-product-links.1`

- Подписаны: `catalog.catalog_cache` — `app/modules/nameplates/kafka/messages.go:7`, `bootstrap/kafka.go:28`
- Подтверждённых публикаторов в коде нет.

### `cms.fact.nameplates.1`

- Подписаны: `catalog.catalog_cache` — `app/modules/nameplates/kafka/messages.go:6`, `bootstrap/kafka.go:25`
- Подтверждённых публикаторов в коде нет.

### `marketing.command.discount-catalog-calculate.1`

- Подписаны: `catalog.catalog_cache` — `app/modules/discounts/kafka/message.go:3`, `bootstrap/kafka.go:33`; `catalog.feed` — `app/Domain/Kafka/Actions/Listen/ListenDiscountCatalogCalculateAction.php:12`, `config/kafka-consumer.php:125`
- Подтверждённых публикаторов в коде нет.

### `units.fact.stores.1`

- Подписаны: `catalog.offers` — `app/Domain/Kafka/Actions/Listen/ListenStoreAction.php:11`, `config/kafka-consumer.php:26`
- Подтверждённых публикаторов в коде нет.

## Базы данных

- `catalog.pim_db` — catalog_pim; DB_CONNECTION=postgres (.env.example:18,21); владение подтверждено database/migrations.
- `catalog.offers_db` — catalog_offers; DB_CONNECTION=pgsql (.env.example:15,18); владение подтверждено database/migrations.
- `catalog.catalog_cache_db` — catalog_catalog_cache; DB_CONNECTION=postgres (.env.example:21,24); владение подтверждено database/migrations.
- `catalog.feed_db` — catalog_feed; DB_CONNECTION=pgsql (.env.example:17,20); владение подтверждено database/migrations.
- `catalog.catalog_cache_index` — Elasticsearch; config/elastic.go, config/elastic.php.

## Ограничения

HTTP и Kafka — подтверждённые статические связи кода. Связи пользователей, UI, Files, внешних систем и БД — курируемый контекст (основания в таблице выше), не проверенные сетевые вызовы. Runtime, реальный трафик, деплой, очереди и внешние сервисы не проверялись. Неподтверждённые кандидаты — в [coverage](../sources/coverage.md).
