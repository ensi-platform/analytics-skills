# Backoffice — текущая архитектура Ensi

**Снимок:** 1.3 · **Дата наблюдения:** 2026-12-29. Это не ADR и не схема решения фичи. Полные ограничения — в [coverage](../sources/coverage.md), ревизии — в [manifest](../sources/manifest.json).

## Состав

- Состав домена в `platform.c4`: `backoffice.admin_gui_backend`, `backoffice.admin_gui_frontend`, `backoffice.seller_gui_backend`, `backoffice.seller_gui_frontend`
- Логические сервисы: Admin GUI Backend, Seller GUI Backend.

## Контекстные и хранилищные связи

Это не подтверждённые сетевые вызовы: пользовательский контекст, файловые связи и владение БД.

| От | К | Подпись | Основание |
|---|---|---|---|
| `employee` | `backoffice.admin_gui_frontend` | Управление платформой | ARCHITECTURE.md:35; PROJECT-MAP.md:33 |
| `seller` | `backoffice.seller_gui_frontend` | Товары и заказы продавца | ARCHITECTURE.md:35; PROJECT-MAP.md:33 |
| `backoffice.admin_gui_frontend` | `backoffice.admin_gui_backend` | API панели | ARCHITECTURE.md:35; PROJECT-MAP.md:33 |
| `backoffice.seller_gui_frontend` | `backoffice.seller_gui_backend` | API кабинета | ARCHITECTURE.md:35; PROJECT-MAP.md:33 |
| `backoffice.admin_gui_backend` | `files.files_cache` | Загрузка файлов и защищённые файлы | Storage::disk в app/Domain/Common/Actions/GetProtectedFilePathAction.php; 12 upload/attach/preload HTTP-вызовов в PIM/CMS/Logistic/OMS/BU (flows.json) |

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
### `backoffice.admin_gui_backend` → `cms.cms_svc`

| HTTP | operation | summary | Вызывающий репозиторий | Контракт получателя |
|---|---|---|---|---|
| `DELETE /api/v1/contents/banners/{id}` | `deleteBanner` | Deleting an object of type Banner | `app/Domain/Cms/Actions/Banners/DeleteBannerAction.php` | `resources/openapi/contents/banners-paths.yaml:115` |
| `DELETE /api/v1/contents/pages/{id}` | `deletePage` | Deleting an object of type Page | `app/Domain/Cms/Actions/Pages/DeletePageAction.php` | `resources/openapi/contents/pages-paths.yaml:132` |
| `DELETE /api/v1/nameplates/nameplates/{id}` | `deleteNameplate` | Deleting an object of Nameplate | `app/Domain/Cms/Actions/Nameplates/DeleteNameplateAction.php` | `resources/openapi/nameplates/nameplates-paths.yaml:79` |
| `DELETE /api/v1/nameplates/nameplates/{id}:delete-products` | `deleteNameplateProducts` | Deleting links between objects of Product and object of Nameplate | `app/Domain/Cms/Actions/Nameplates/DeleteProductsAction.php` | `resources/openapi/nameplates/nameplates-paths.yaml:157` |
| `DELETE /api/v1/products/products/{id}:delete-nameplates` | `deleteProductNameplates` | Deleting links between objects of Nameplate and object of Product | `app/Domain/Cms/Actions/Products/DeleteNameplatesAction.php` | `resources/openapi/products/paths.yaml:34` |
| `DELETE /api/v1/seo/templates/{id}` | `deleteSeoTemplate` | Deleting an object of SeoTemplate | `app/Domain/Cms/Actions/Seo/DeleteTemplateAction.php` | `resources/openapi/seo/seo-templates-paths.yaml:79` |
| `DELETE /api/v1/seo/templates/{id}:delete-products` | `deleteSeoTemplateProducts` | Deleting links between objects of Product and object of SeoTemplate | `app/Domain/Cms/Actions/Seo/DeleteTemplateProductsAction.php` | `resources/openapi/seo/seo-templates-paths.yaml:182` |
| `GET /api/v1/contents/pages/{id}` | `getPage` | Getting an object of type Page | `app/Http/ApiV1/Modules/Cms/Queries/SearchPagesQuery.php` | `resources/openapi/contents/pages-paths.yaml:84` |
| `GET /api/v1/nameplates/nameplate-products/{id}` | `getNameplateProduct` | Get the object of ProductNameplateLink by ID | `app/Http/ApiV1/Modules/Cms/Queries/NameplateProductsQuery.php` | `resources/openapi/nameplates/nameplate-products-paths.yaml:5` |
| `GET /api/v1/nameplates/nameplates/{id}` | `getNameplate` | Get the object of Nameplate by ID | `app/Http/ApiV1/Modules/Cms/Queries/NameplatesQuery.php` | `resources/openapi/nameplates/nameplates-paths.yaml:31` |
| `GET /api/v1/seo/template-products/{id}` | `getSeoTemplateProduct` | Get the object of SeoTemplateProduct | `app/Http/ApiV1/Modules/Cms/Queries/SeoTemplateProductsQuery.php` | `resources/openapi/seo/seo-template-products-paths.yaml:5` |
| `GET /api/v1/seo/templates/{id}` | `getSeoTemplate` | Get the object of SeoTemplate by ID | `app/Http/ApiV1/Modules/Cms/Queries/SeoTemplatesQuery.php` | `resources/openapi/seo/seo-templates-paths.yaml:31` |
| `PATCH /api/v1/contents/pages/{id}` | `patchPage` | Patching objects of type Page | `app/Domain/Cms/Actions/Pages/PatchPageAction.php` | `resources/openapi/contents/pages-paths.yaml:104` |
| `PATCH /api/v1/nameplates/nameplates/{id}` | `patchNameplate` | Patching an object of Nameplate | `app/Domain/Cms/Actions/Nameplates/PatchNameplateAction.php` | `resources/openapi/nameplates/nameplates-paths.yaml:51` |
| `PATCH /api/v1/seo/templates/{id}` | `patchSeoTemplate` | Patching an object of  SeoTemplate | `app/Domain/Cms/Actions/Seo/PatchTemplateAction.php` | `resources/openapi/seo/seo-templates-paths.yaml:51` |
| `POST /api/v1/contents/banner-types:search` | `searchBannerTypes` | Search for objects of type BannerType | `app/Http/ApiV1/Modules/Cms/Queries/BannerTypesQuery.php` | `resources/openapi/contents/banners-paths.yaml:207` |
| `POST /api/v1/contents/banners` | `createBanner` | Creating an object of type Banner | `app/Domain/Cms/Actions/Banners/CreateBannerAction.php` | `resources/openapi/contents/banners-paths.yaml:61` |
| `POST /api/v1/contents/banners/{id}:delete-file` | `deleteBannerFile` | Deleting a file for an object of type Banner | `app/Domain/Cms/Actions/Banners/DeleteBannerFileAction.php` | `resources/openapi/contents/banners-paths.yaml:177` |
| `POST /api/v1/contents/banners/{id}:upload-file` | `uploadBannerFile` | Uploading file for object type Banner | `app/Domain/Cms/Actions/Banners/UploadBannerFileAction.php` | `resources/openapi/contents/banners-paths.yaml:136` |
| `POST /api/v1/contents/banners:search` | `searchBanners` | Search for objects of type Banner | `app/Http/ApiV1/Modules/Cms/Queries/BannersQuery.php` | `resources/openapi/contents/banners-paths.yaml:5` |
| `POST /api/v1/contents/banners:search-one` | `searchBanner` | Search for object of type Banner | `app/Http/ApiV1/Modules/Cms/Queries/BannersQuery.php` | `resources/openapi/contents/banners-paths.yaml:32` |
| `POST /api/v1/contents/menus:search` | `searchMenus` | Search for objects of type Menu | `app/Http/ApiV1/Modules/Cms/Queries/MenusQuery.php` | `resources/openapi/contents/menus-paths.yaml:5` |
| `POST /api/v1/contents/menus:search-one` | `searchMenu` | Search for object of type Menu | `app/Http/ApiV1/Modules/Cms/Queries/MenusQuery.php` | `resources/openapi/contents/menus-paths.yaml:32` |
| `POST /api/v1/contents/pages` | `createPage` | Creating an object of type Page | `app/Domain/Cms/Actions/Pages/CreatePageAction.php` | `resources/openapi/contents/pages-paths.yaml:59` |
| `POST /api/v1/contents/pages:search` | `searchPages` | Search for objects of type Page | `app/Http/ApiV1/Modules/Cms/Queries/SearchPagesQuery.php` | `resources/openapi/contents/pages-paths.yaml:5` |
| `POST /api/v1/contents/pages:search-one` | `searchPage` | Search for object of type Page | `app/Http/ApiV1/Modules/Cms/Queries/SearchPagesQuery.php` | `resources/openapi/contents/pages-paths.yaml:31` |
| `POST /api/v1/nameplates/nameplate-products:search` | `searchNameplateProducts` | Search for objects of ProductNameplateLink | `app/Http/ApiV1/Modules/Cms/Queries/NameplateProductsQuery.php` | `resources/openapi/nameplates/nameplate-products-paths.yaml:27` |
| `POST /api/v1/nameplates/nameplates` | `createNameplate` | Creating an object of Nameplate | `app/Domain/Cms/Actions/Nameplates/CreateNameplateAction.php` | `resources/openapi/nameplates/nameplates-paths.yaml:5` |
| `POST /api/v1/nameplates/nameplates/{id}:add-products` | `addNameplateProducts` | Linking objects of Product to object of Nameplate | `app/Domain/Cms/Actions/Nameplates/AddProductsAction.php` | `resources/openapi/nameplates/nameplates-paths.yaml:127` |
| `POST /api/v1/nameplates/nameplates:search` | `searchNameplates` | Search for objects of Nameplate | `app/Http/ApiV1/Modules/Cms/Queries/NameplatesQuery.php` | `resources/openapi/nameplates/nameplates-paths.yaml:102` |
| `POST /api/v1/products/products/{id}:add-nameplates` | `addProductNameplates` | Linking objects of Nameplate to object of Product | `app/Domain/Cms/Actions/Products/AddNameplatesAction.php` | `resources/openapi/products/paths.yaml:5` |
| `POST /api/v1/seo/template-products:search` | `searchSeoTemplateProducts` | Search for objects of SeoTemplateProduct | `app/Http/ApiV1/Modules/Cms/Queries/SeoTemplateProductsQuery.php` | `resources/openapi/seo/seo-template-products-paths.yaml:27` |
| `POST /api/v1/seo/templates` | `createSeoTemplate` | Creating an object of SeoTemplate | `app/Domain/Cms/Actions/Seo/CreateTemplateAction.php` | `resources/openapi/seo/seo-templates-paths.yaml:5` |
| `POST /api/v1/seo/templates/{id}:add-products` | `addSeoTemplateProducts` | Linking objects of Product to object of SeoTemplate | `app/Domain/Cms/Actions/Seo/AddTemplateProductsAction.php` | `resources/openapi/seo/seo-templates-paths.yaml:152` |
| `POST /api/v1/seo/templates:search` | `searchSeoTemplates` | Search for objects of SeoTemplate | `app/Http/ApiV1/Modules/Cms/Queries/SeoTemplatesQuery.php` | `resources/openapi/seo/seo-templates-paths.yaml:127` |
| `PUT /api/v1/contents/banners/{id}` | `replaceBanner` | Replacing an object of type Banner | `app/Domain/Cms/Actions/Banners/ReplaceBannerAction.php` | `resources/openapi/contents/banners-paths.yaml:87` |
| `PUT /api/v1/contents/menus/{id}/trees` | `updateMenuTrees` | Updating the Menu tree | `app/Domain/Cms/Actions/Menu/ReplaceMenuTreesAction.php` | `resources/openapi/contents/menus-paths.yaml:61` |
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
### `backoffice.admin_gui_backend` → `reviews.reviews_svc`

| HTTP | operation | summary | Вызывающий репозиторий | Контракт получателя |
|---|---|---|---|---|
| `DELETE /api/v1/reviews/reviews/{id}` | `deleteReview` | Удаление объекта типа Review | `app/Domain/Catalog/Actions/Reviews/DeleteReviewAction.php` | `public/api-docs/v1/reviews/paths.yaml:77` |
| `GET /api/v1/reviews/reviews/{id}` | `getReview` | Запрос на получение объекта типа Review | `app/Http/ApiV1/Modules/Catalog/Queries/Reviews/ReviewsQuery.php` | `public/api-docs/v1/reviews/paths.yaml:31` |
| `PATCH /api/v1/reviews/reviews/{id}` | `patchReview` | Запрос на обновление отдельных свойств объекта типа Review | `app/Domain/Catalog/Actions/Reviews/PatchReviewAction.php` | `public/api-docs/v1/reviews/paths.yaml:51` |
| `POST /api/v1/reviews/reviews:mass-delete` | `massDeleteReviews` | Массовое удаление объектов типа Review | `app/Domain/Catalog/Actions/Reviews/DeleteManyReviewsAction.php` | `public/api-docs/v1/reviews/paths.yaml:98` |
| `POST /api/v1/reviews/reviews:search` | `searchReviews` | Поиск объектов типа Review | `app/Http/ApiV1/Modules/Catalog/Queries/Reviews/ReviewsQuery.php` | `public/api-docs/v1/reviews/paths.yaml:120` |
### `backoffice.admin_gui_backend` → `units.action_audit`

| HTTP | operation | summary | Вызывающий репозиторий | Контракт получателя |
|---|---|---|---|---|
| `POST /api/v1/audit/actions:search` | `searchAuditActions` | Search audit actions | `app/Http/ApiV1/Modules/Audit/Queries/AuditActionsQuery.php` | `public/api-docs/v1/audit/paths.yaml:32` |
| `POST /api/v1/audit/entity-types:search` | `searchAuditEntityTypes` | Search audit entity types | `app/Http/ApiV1/Modules/Audit/Queries/AuditEntityTypesQuery.php` | `public/api-docs/v1/audit/paths.yaml:59` |
| `POST /api/v1/audit/events:search` | `searchAuditEvents` | Search audit events | `app/Http/ApiV1/Modules/Audit/Queries/EventsQuery.php` | `public/api-docs/v1/audit/paths.yaml:5` |
| `POST /api/v1/audit/performers:search` | `searchAuditPerformers` | Search audit performers | `app/Http/ApiV1/Modules/Audit/Queries/AuditPerformersQuery.php` | `public/api-docs/v1/audit/paths.yaml:113` |
| `POST /api/v1/audit/settings:search` | `searchAuditSettings` | Search audit settings | `app/Http/ApiV1/Modules/Audit/Queries/SettingsQuery.php` | `public/api-docs/v1/audit/paths.yaml:140` |
| `POST /api/v1/audit/settings:update-many` | `updateManyAuditSettings` | Bulk update audit settings | `app/Domain/Audit/Actions/UpdateManySettingsAction.php` | `public/api-docs/v1/audit/paths.yaml:167` |
| `POST /api/v1/audit/systems:search` | `searchAuditSystems` | Search audit systems | `app/Http/ApiV1/Modules/Audit/Queries/AuditSystemsQuery.php` | `public/api-docs/v1/audit/paths.yaml:86` |
### `backoffice.admin_gui_backend` → `units.admin_auth`

| HTTP | operation | summary | Вызывающий репозиторий | Контракт получателя |
|---|---|---|---|---|
| `DELETE /api/v1/oauth/tokens/{token_id}` | `deleteToken` | Удалить токен аутентификации | `app/Domain/Auth/Actions/LogoutAction.php` | `public/api-docs/v1/users/paths.yaml:46` |
| `DELETE /api/v1/roles/{id}` | `deleteRole` | Удаление объекта типа Role | `app/Domain/Units/Actions/AdminUsers/DeleteAdminUserRoleAction.php` | `public/api-docs/v1/users/paths.yaml:423` |
| `GET /api/v1/enums/rights-access` | `getRightsAccess` | Получение справочника прав доступа | `app/Domain/Units/Actions/AdminUsers/GetRightsAccessAction.php` | `public/api-docs/v1/users/paths.yaml:5` |
| `GET /api/v1/roles/{id}` | `getRole` | Получение объекта типа Role | `app/Http/ApiV1/Modules/Units/Queries/AdminUsers/AdminUserRolesQuery.php` | `public/api-docs/v1/users/paths.yaml:375` |
| `GET /api/v1/users/{id}` | `getUser` | Получение объекта типа User | `app/Http/ApiV1/Modules/Units/Queries/AdminUsers/AdminUsersQuery.php` | `public/api-docs/v1/users/paths.yaml:90` |
| `PATCH /api/v1/roles/{id}` | `patchRole` | Обновления части полей объекта типа Role | `app/Domain/Units/Actions/AdminUsers/PatchAdminUserRoleAction.php` | `public/api-docs/v1/users/paths.yaml:395` |
| `PATCH /api/v1/users/{id}` | `patchUser` | Обновления части полей объекта типа User | `app/Domain/Units/Actions/AdminUsers/PatchAdminUserAction.php`, `app/Domain/Units/Actions/AdminUsers/SetPasswordForAdminUserAction.php` | `public/api-docs/v1/users/paths.yaml:111` |
| `POST /api/v1/oauth/token` | `createToken` | Создать новый токен аутентификации | `app/Domain/Auth/Actions/LoginAction.php`, `app/Domain/Auth/Actions/RefreshAction.php` | `public/api-docs/v1/users/paths.yaml:22` |
| `POST /api/v1/roles` | `createRole` | Создание объекта типа Role | `app/Domain/Units/Actions/AdminUsers/CreateAdminUserRoleAction.php` | `public/api-docs/v1/users/paths.yaml:350` |
| `POST /api/v1/roles:search` | `searchRoles` | Поиск объектов типа Role | `app/Http/ApiV1/Modules/Units/Queries/AdminUsers/AdminUserRolesQuery.php` | `public/api-docs/v1/users/paths.yaml:447` |
| `POST /api/v1/users` | `createUser` | Создание объекта типа User | `app/Domain/Units/Actions/AdminUsers/CreateAdminUserAction.php` | `public/api-docs/v1/users/paths.yaml:65` |
| `POST /api/v1/users/mass/change-active` | `massChangeActive` | Массовая активация/деактивация пользователей | `app/Domain/Units/Actions/AdminUsers/MassChangeActiveAction.php` | `public/api-docs/v1/users/paths.yaml:322` |
| `POST /api/v1/users/{id}:add-roles` | `addRolesToUser` | Добавление ролей пользователю | `app/Domain/Units/Actions/AdminUsers/AddRolesToAdminUserAction.php` | `public/api-docs/v1/users/paths.yaml:235` |
| `POST /api/v1/users/{id}:delete-role` | `deleteRoleFromUser` | Удаление роли у пользователя | `app/Domain/Units/Actions/AdminUsers/DeleteRoleFromAdminUserAction.php` | `public/api-docs/v1/users/paths.yaml:264` |
| `POST /api/v1/users/{id}:refresh-password-token` | `refreshPasswordToken` | Обновление токена для установки пароля | `app/Domain/Units/Actions/AdminUsers/RefreshPasswordTokenAction.php` | `public/api-docs/v1/users/paths.yaml:293` |
| `POST /api/v1/users:current` | `getCurrentUser` | Получить текущего пользователя | `app/Domain/Auth/Actions/LoadUserByTokenAction.php` | `public/api-docs/v1/users/paths.yaml:212` |
| `POST /api/v1/users:search` | `searchUsers` | Поиск объектов типа User | `app/Domain/Units/Actions/AdminUsers/SetPasswordForAdminUserAction.php`, `app/Http/ApiV1/Modules/Orders/Queries/Orders/IncludeLoaders/OrderAdminUsersLoader.php`, `app/Http/ApiV1/Modules/Units/Queries/AdminUsers/AdminUsersQuery.php` | `public/api-docs/v1/users/paths.yaml:164` |
### `backoffice.admin_gui_backend` → `units.bu`

| HTTP | operation | summary | Вызывающий репозиторий | Контракт получателя |
|---|---|---|---|---|
| `DELETE /api/v1/b2b-clients/b2b-clients-documents/{id}` | `deleteB2bDocument` | Deleting an object of B2BDocument | `app/Domain/Units/Actions/B2BClients/DeleteB2BDocumentAction.php` | `public/api-docs/v1/b2b/b2b-documents-paths.yaml:80` |
| `DELETE /api/v1/b2b-clients/b2b-clients/{id}` | `deleteB2bClient` | Deleting an object of B2BClient | `app/Domain/Units/Actions/B2BClients/DeleteB2BClientAction.php` | `public/api-docs/v1/b2b/b2b-clients-paths.yaml:80` |
| `DELETE /api/v1/b2b-clients/b2b-registration-applications/{id}` | `deleteB2bRegistrationApplication` | Deleting an objects of B2BRegistrationApplication | `app/Domain/Units/Actions/B2BClients/DeleteB2BRegistrationApplicationAction.php` | `public/api-docs/v1/b2b/b2b_registration_applications_paths.yaml:105` |
| `DELETE /api/v1/stores/contacts/{id}` | `deleteStoreContact` | Удалить информацию о контактном лице склада | `app/Domain/Units/Actions/Stores/DeleteStoreContactAction.php` | `public/api-docs/v1/stores/paths.yaml:400` |
| `DELETE /api/v1/stores/pickup-times/{id}` | `deleteStorePickupTime` | Удалить запись о времени отгрузки со склада | `app/Domain/Units/Actions/Stores/DeleteStorePickupTimeAction.php` | `public/api-docs/v1/stores/paths.yaml:559` |
| `DELETE /api/v1/stores/workings/{id}` | `deleteStoreWorking` | Удалить запись о времени работы склада | `app/Domain/Units/Actions/Stores/DeleteStoreWorkingAction.php` | `public/api-docs/v1/stores/paths.yaml:241` |
| `GET /api/v1/b2b-clients/b2b-clients-documents/{id}` | `getB2bDocument` | Get the object of B2BDocument by id | `app/Http/ApiV1/Modules/Units/Queries/B2BClients/B2BDocumentsQuery.php` | `public/api-docs/v1/b2b/b2b-documents-paths.yaml:31` |
| `GET /api/v1/b2b-clients/b2b-clients/{id}` | `getB2bClient` | Get the object of B2BClient by id | `app/Http/ApiV1/Modules/Units/Queries/B2BClients/B2BClientsQuery.php` | `public/api-docs/v1/b2b/b2b-clients-paths.yaml:31` |
| `GET /api/v1/b2b-clients/b2b-registration-applications/{id}` | `getB2bRegistrationApplication` | Get the objects of B2BRegistrationApplication by id | `app/Http/ApiV1/Modules/Units/Queries/B2BClients/B2BRegistrationApplicationQuery.php` | `public/api-docs/v1/b2b/b2b_registration_applications_paths.yaml:56` |
| `GET /api/v1/sellers/sellers/{id}` | `getSeller` | Get the object of Seller by id | `app/Http/ApiV1/Modules/Units/Queries/Sellers/SellersQuery.php` | `public/api-docs/v1/sellers/paths.yaml:31` |
| `GET /api/v1/stores/stores/{id}` | `getStore` | Получить информацию о складе | `app/Http/ApiV1/Modules/Units/Queries/Stores/StoresQuery.php` | `public/api-docs/v1/stores/paths.yaml:30` |
| `PATCH /api/v1/b2b-clients/b2b-clients-documents/{id}` | `patchB2bDocument` | Patching an object of B2BDocument | `app/Domain/Units/Actions/B2BClients/PatchB2BDocumentAction.php` | `public/api-docs/v1/b2b/b2b-documents-paths.yaml:52` |
| `PATCH /api/v1/b2b-clients/b2b-clients/{id}` | `patchB2bClient` | Patching an object of B2BClient | `app/Domain/Units/Actions/B2BClients/PatchB2BClientAction.php` | `public/api-docs/v1/b2b/b2b-clients-paths.yaml:52` |
| `PATCH /api/v1/b2b-clients/b2b-registration-applications/{id}` | `patchB2bRegistrationApplication` | Patching an objects of B2BRegistrationApplication | `app/Domain/Units/Actions/B2BClients/PatchB2BRegistrationApplicationAction.php` | `public/api-docs/v1/b2b/b2b_registration_applications_paths.yaml:77` |
| `PATCH /api/v1/sellers/sellers/{id}` | `patchSeller` | Patching an object of Seller | `app/Domain/Units/Actions/Sellers/PatchSellerAction.php` | `public/api-docs/v1/sellers/paths.yaml:52` |
| `PATCH /api/v1/stores/contacts/{id}` | `patchStoreContact` | Частично обновить информацию о контактном лице  склада | `app/Domain/Units/Actions/Stores/PatchStoreContactAction.php` | `public/api-docs/v1/stores/paths.yaml:372` |
| `PATCH /api/v1/stores/pickup-times/{id}` | `patchStorePickupTime` | Частично обновить запись о времени отгрузки со склада | `app/Domain/Units/Actions/Stores/PatchStorePickupTimeAction.php` | `public/api-docs/v1/stores/paths.yaml:531` |
| `PATCH /api/v1/stores/stores/{id}` | `patchStore` | Частично обновить информацию о складе | `app/Domain/Units/Actions/Stores/PatchStoreAction.php` | `public/api-docs/v1/stores/paths.yaml:51` |
| `PATCH /api/v1/stores/workings/{id}` | `patchStoreWorking` | Частично обновить запись о времени работы склада | `app/Domain/Units/Actions/Stores/PatchStoreWorkingAction.php` | `public/api-docs/v1/stores/paths.yaml:213` |
| `POST /api/v1/b2b-clients/b2b-clients` | `createB2bClient` | Creating an object of B2BClient | `app/Domain/Units/Actions/B2BClients/CreateB2BClientAction.php` | `public/api-docs/v1/b2b/b2b-clients-paths.yaml:5` |
| `POST /api/v1/b2b-clients/b2b-clients-documents` | `createB2bDocument` | Creating an object of B2BDocument | `app/Domain/Units/Actions/B2BClients/CreateB2BDocumentAction.php` | `public/api-docs/v1/b2b/b2b-documents-paths.yaml:5` |
| `POST /api/v1/b2b-clients/b2b-clients-documents:preload-file` | `preloadB2bDocumentFile` | Preload file for B2BDocument | `app/Domain/Units/Actions/B2BClients/PreloadB2bDocumentFileAction.php` | `public/api-docs/v1/b2b/b2b-documents-paths.yaml:128` |
| `POST /api/v1/b2b-clients/b2b-clients-documents:search` | `searchB2bDocuments` | Search for objects of B2BDocument | `app/Http/ApiV1/Modules/Units/Queries/B2BClients/B2BDocumentsQuery.php` | `public/api-docs/v1/b2b/b2b-documents-paths.yaml:103` |
| `POST /api/v1/b2b-clients/b2b-clients:mass-delete` | `massDeleteB2bClients` | Mass deleting of object B2BClient | `app/Domain/Units/Actions/B2BClients/DeleteManyB2BClientsAction.php` | `public/api-docs/v1/b2b/b2b-clients-paths.yaml:103` |
| `POST /api/v1/b2b-clients/b2b-clients:search` | `searchB2bClients` | Search for objects of B2BClient | `app/Http/ApiV1/Modules/Units/Queries/B2BClients/B2BClientsQuery.php` | `public/api-docs/v1/b2b/b2b-clients-paths.yaml:122` |
| `POST /api/v1/b2b-clients/b2b-registration-applications` | `createB2bRegistrationApplication` | Creating an objects of B2BRegistrationApplication | `app/Domain/Units/Actions/B2BClients/CreateB2BRegistrationApplicationAction.php` | `public/api-docs/v1/b2b/b2b_registration_applications_paths.yaml:31` |
| `POST /api/v1/b2b-clients/b2b-registration-applications:search` | `searchB2bRegistrationApplications` | Search for objects of B2BRegistrationApplication | `app/Http/ApiV1/Modules/Units/Queries/B2BClients/B2BRegistrationApplicationQuery.php` | `public/api-docs/v1/b2b/b2b_registration_applications_paths.yaml:5` |
| `POST /api/v1/sellers/sellers` | `createSeller` | Creating an object of Seller | `app/Domain/Units/Actions/Sellers/CreateSellerAction.php` | `public/api-docs/v1/sellers/paths.yaml:5` |
| `POST /api/v1/sellers/sellers:search` | `searchSellers` | Search for objects of Seller | `app/Http/ApiV1/Modules/Units/Queries/Sellers/SellersQuery.php` | `public/api-docs/v1/sellers/paths.yaml:103` |
| `POST /api/v1/stores/contacts` | `createStoreContact` | Добавить новое контактное лицо склада | `app/Domain/Units/Actions/Stores/CreateStoreContactAction.php` | `public/api-docs/v1/stores/paths.yaml:326` |
| `POST /api/v1/stores/pickup-times` | `createStorePickupTime` | Добавить новую запись о времени отгрузки со склада | `app/Domain/Units/Actions/Stores/CreateStorePickupTimeAction.php` | `public/api-docs/v1/stores/paths.yaml:485` |
| `POST /api/v1/stores/stores` | `createStore` | Добавить новый склад | `app/Domain/Units/Actions/Stores/CreateStoreAction.php` | `public/api-docs/v1/stores/paths.yaml:5` |
| `POST /api/v1/stores/stores:search` | `searchStores` | Получить список складов, удовлетворяющих условиям | `app/Http/ApiV1/Modules/Orders/Queries/Orders/IncludeLoaders/OrderStoresLoader.php`, `app/Http/ApiV1/Modules/Units/Queries/Stores/StoresQuery.php` | `public/api-docs/v1/stores/paths.yaml:111` |
| `POST /api/v1/stores/workings` | `createStoreWorking` | Добавить новую запись о времени работы склада | `app/Domain/Units/Actions/Stores/CreateStoreWorkingAction.php` | `public/api-docs/v1/stores/paths.yaml:167` |
### `backoffice.admin_gui_backend` → `units.seller_auth`

| HTTP | operation | summary | Вызывающий репозиторий | Контракт получателя |
|---|---|---|---|---|
| `GET /api/v1/roles/{id}` | `getRole` | Получение объекта типа Role | `app/Http/ApiV1/Modules/Units/Queries/SellerUsers/SellerUserRolesQuery.php` | `public/api-docs/v1/users/paths.yaml:266` |
| `GET /api/v1/users/{id}` | `getUser` | Получение объекта типа User | `app/Http/ApiV1/Modules/Units/Queries/SellerUsers/SellerUsersQuery.php` | `public/api-docs/v1/users/paths.yaml:30` |
| `PATCH /api/v1/users/{id}` | `patchUser` | Обновления части полей объекта типа User | `app/Domain/Units/Actions/SellerUsers/PatchSellerUserAction.php` | `public/api-docs/v1/users/paths.yaml:51` |
| `POST /api/v1/roles:search` | `searchRoles` | Поиск объектов типа Role | `app/Http/ApiV1/Modules/Units/Queries/SellerUsers/SellerUserRolesQuery.php` | `public/api-docs/v1/users/paths.yaml:287` |
| `POST /api/v1/users` | `createUser` | Создание объекта типа User | `app/Domain/Units/Actions/SellerUsers/CreateSellerUserAction.php` | `public/api-docs/v1/users/paths.yaml:5` |
| `POST /api/v1/users/{id}:add-roles` | `addRolesToUser` | Добавление ролей пользователю | `app/Domain/Units/Actions/SellerUsers/AddRolesToSellerUserAction.php` | `public/api-docs/v1/users/paths.yaml:208` |
| `POST /api/v1/users/{id}:delete-role` | `deleteRoleFromUser` | Удаление роли у пользователя | `app/Domain/Units/Actions/SellerUsers/DeleteRoleFromSellerUserAction.php` | `public/api-docs/v1/users/paths.yaml:237` |
| `POST /api/v1/users:search` | `searchUsers` | Поиск объектов типа User | `app/Http/ApiV1/Modules/Units/Queries/SellerUsers/SellerUsersQuery.php` | `public/api-docs/v1/users/paths.yaml:139` |
### `backoffice.seller_gui_backend` → `logistic.logistic_svc`

| HTTP | operation | summary | Вызывающий репозиторий | Контракт получателя |
|---|---|---|---|---|
| `GET /api/v1/delivery-services/delivery-services/{id}` | `getDeliveryService` | Получение объекта типа DeliveryService | `app/Http/ApiV1/Modules/Logistic/Queries/DeliveryServices/DeliveryServicesQuery.php` | `public/api-docs/v1/delivery-services/paths.yaml:5` |
| `POST /api/v1/delivery-services/delivery-services:search` | `searchDeliveryServices` | Поиск объектов типа DeliveryService | `app/Http/ApiV1/Modules/Logistic/Queries/DeliveryServices/DeliveryServicesQuery.php` | `public/api-docs/v1/delivery-services/paths.yaml:56` |
| `POST /api/v1/delivery-services/delivery-services:search-one` | `searchOneDeliveryService` | Поиск объекта типа DeliveryService | `app/Http/ApiV1/Modules/Logistic/Queries/DeliveryServices/DeliveryServicesQuery.php` | `public/api-docs/v1/delivery-services/paths.yaml:81` |
### `backoffice.seller_gui_backend` → `units.bu`

| HTTP | operation | summary | Вызывающий репозиторий | Контракт получателя |
|---|---|---|---|---|
| `DELETE /api/v1/stores/contacts/{id}` | `deleteStoreContact` | Удалить информацию о контактном лице склада | `app/Domain/Units/Actions/Stores/StoreContacts/DeleteStoreContactAction.php` | `public/api-docs/v1/stores/paths.yaml:400` |
| `DELETE /api/v1/stores/pickup-times/{id}` | `deleteStorePickupTime` | Удалить запись о времени отгрузки со склада | `app/Domain/Units/Actions/Stores/StorePickupTimes/DeleteStorePickupTimeAction.php` | `public/api-docs/v1/stores/paths.yaml:559` |
| `DELETE /api/v1/stores/workings/{id}` | `deleteStoreWorking` | Удалить запись о времени работы склада | `app/Domain/Units/Actions/Stores/StoreWorkings/DeleteStoreWorkingAction.php` | `public/api-docs/v1/stores/paths.yaml:241` |
| `GET /api/v1/sellers/sellers/{id}` | `getSeller` | Get the object of Seller by id | `app/Domain/Units/Actions/Sellers/GetSellerAction.php` | `public/api-docs/v1/sellers/paths.yaml:31` |
| `PATCH /api/v1/sellers/sellers/{id}` | `patchSeller` | Patching an object of Seller | `app/Domain/Units/Actions/Sellers/PatchSellerAction.php` | `public/api-docs/v1/sellers/paths.yaml:52` |
| `PATCH /api/v1/stores/contacts/{id}:extended` | `extendedPatchStoreContact` | Частично обновить информацию о контактном лице  склада с дополнительной фильтрацией | `app/Domain/Units/Actions/Stores/StoreContacts/PatchStoreContactAction.php` | `public/api-docs/v1/stores/paths.yaml:428` |
| `PATCH /api/v1/stores/pickup-times/{id}:extended` | `extendedPatchStorePickupTime` | Частично обновить запись о времени отгрузки со склада с дополнительной фильтрацией | `app/Domain/Units/Actions/Stores/StorePickupTimes/PatchStorePickupTimeAction.php` | `public/api-docs/v1/stores/paths.yaml:587` |
| `PATCH /api/v1/stores/stores/{id}:extended` | `extendedPatchStore` | Частично обновить информацию о складе с дополнительной фильтрацией | `app/Domain/Units/Actions/Stores/Stores/PatchStoreAction.php` | `public/api-docs/v1/stores/paths.yaml:81` |
| `PATCH /api/v1/stores/workings/{id}:extended` | `extendedPatchStoreWorking` | Частично обновить запись о времени работы склада с дополнительной фильтрацией | `app/Domain/Units/Actions/Stores/StoreWorkings/PatchStoreWorkingAction.php` | `public/api-docs/v1/stores/paths.yaml:269` |
| `POST /api/v1/stores/contacts` | `createStoreContact` | Добавить новое контактное лицо склада | `app/Domain/Units/Actions/Stores/StoreContacts/CreateStoreContactAction.php` | `public/api-docs/v1/stores/paths.yaml:326` |
| `POST /api/v1/stores/pickup-times` | `createStorePickupTime` | Добавить новую запись о времени отгрузки со склада | `app/Domain/Units/Actions/Stores/StorePickupTimes/CreateStorePickupTimeAction.php` | `public/api-docs/v1/stores/paths.yaml:485` |
| `POST /api/v1/stores/stores` | `createStore` | Добавить новый склад | `app/Domain/Units/Actions/Stores/Stores/CreateStoreAction.php` | `public/api-docs/v1/stores/paths.yaml:5` |
| `POST /api/v1/stores/stores:search` | `searchStores` | Получить список складов, удовлетворяющих условиям | `app/Domain/Units/Actions/Stores/Stores/SearchStoresAction.php` | `public/api-docs/v1/stores/paths.yaml:111` |
| `POST /api/v1/stores/stores:search-one` | `searchOneStore` | Поиск склада, удовлетворяющего условиям | `app/Domain/Units/Actions/Stores/Stores/GetStoreAction.php` | `public/api-docs/v1/stores/paths.yaml:138` |
| `POST /api/v1/stores/workings` | `createStoreWorking` | Добавить новую запись о времени работы склада | `app/Domain/Units/Actions/Stores/StoreWorkings/CreateStoreWorkingAction.php` | `public/api-docs/v1/stores/paths.yaml:167` |
### `backoffice.seller_gui_backend` → `units.seller_auth`

| HTTP | operation | summary | Вызывающий репозиторий | Контракт получателя |
|---|---|---|---|---|
| `DELETE /api/v1/oauth/tokens/{token_id}` | `deleteToken` | Удалить токен аутентификации | `app/Domain/Auth/Actions/LogoutAction.php` | `public/api-docs/v1/oauth/paths.yaml:29` |
| `PATCH /api/v1/users/{id}:extended` | `extendedPatchUser` | Обновления части полей объекта типа User с дополнительной фильтрацией | `app/Domain/Units/Actions/SellerUsers/PatchSellerUserAction.php` | `public/api-docs/v1/users/paths.yaml:109` |
| `POST /api/v1/oauth/token` | `createToken` | Создать новый токен аутентификации | `app/Domain/Auth/Actions/LoginAction.php`, `app/Domain/Auth/Actions/RefreshAction.php` | `public/api-docs/v1/oauth/paths.yaml:5` |
| `POST /api/v1/users` | `createUser` | Создание объекта типа User | `app/Domain/Units/Actions/SellerUsers/CreateSellerUserAction.php` | `public/api-docs/v1/users/paths.yaml:5` |
| `POST /api/v1/users:current` | `getCurrentUser` | Получить текущего пользователя | `app/Domain/Auth/Actions/LoadUserByTokenAction.php` | `public/api-docs/v1/users/paths.yaml:187` |
| `POST /api/v1/users:search` | `searchUsers` | Поиск объектов типа User | `app/Domain/Units/Actions/SellerUsers/SearchSellerUsersAction.php` | `public/api-docs/v1/users/paths.yaml:139` |
| `POST /api/v1/users:search-one` | `searchUser` | Поиск объекта типа User | `app/Domain/Units/Actions/SellerUsers/GetSellerUserAction.php` | `public/api-docs/v1/users/paths.yaml:163` |

## Kafka

Подтверждённых Kafka-топиков, связанных с доменом, нет.
## Базы данных

- `Admin GUI Backend` — постоянное хранилище не подтверждено: в database/migrations нет миграций (только .gitkeep), .env.example: DB_CONNECTION=sqlite, DB_DATABASE=:memory: (:memory: — пример локального окружения); datastore не показан.
- `Seller GUI Backend` — постоянное хранилище не подтверждено: в database/migrations нет миграций (только .gitkeep), .env.example: DB_CONNECTION=sqlite, DB_DATABASE=:memory: (:memory: — пример локального окружения); datastore не показан.

## Ограничения

HTTP и Kafka — подтверждённые статические связи кода. Связи пользователей, UI, Files, внешних систем и БД — курируемый контекст (основания в таблице выше), не проверенные сетевые вызовы. Runtime, реальный трафик, деплой, очереди и внешние сервисы не проверялись. Неподтверждённые кандидаты — в [coverage](../sources/coverage.md).
