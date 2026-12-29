# CMS — текущая архитектура Ensi

**Снимок:** 1.3 · **Дата наблюдения:** 2026-12-29. Это не ADR и не схема решения фичи. Полные ограничения — в [coverage](../sources/coverage.md), ревизии — в [manifest](../sources/manifest.json).

## Состав

- Состав домена в `platform.c4`: `cms.cms_svc`, `cms.cms_svc_db`
- Логические сервисы: CMS.
- Сервисы из списка Go/PHP показаны одним логическим элементом: выбранная Go-реализация из `sources/facts.json`; стек указан в `technology`. Признаков deprecated у PHP-реализаций в источниках не найдено (см. coverage).

## Контекстные и хранилищные связи

Это не подтверждённые сетевые вызовы: пользовательский контекст, файловые связи и владение БД.

| От | К | Подпись | Основание |
|---|---|---|---|
| `cms.cms_svc` | `files.files_cache` | Изображения контента | ARCHITECTURE.md:147; projects/ensi/model/birdview-relations.c4 |
| `cms.cms_svc` | `cms.cms_svc_db` | Хранение данных | database/migrations; .env.example (DB_CONNECTION, DB_DATABASE) |

## HTTP-вызовы с доказательствами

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
### `catalog.catalog_cache` → `cms.cms_svc`

| HTTP | operation | summary | Вызывающий репозиторий | Контракт получателя |
|---|---|---|---|---|
| `POST /api/v1/nameplates/nameplates:search` | `searchNameplates` | Search for objects of Nameplate | `app/modules/common/actions/migrate/entities_from_cms.go` | `resources/openapi/nameplates/nameplates-paths.yaml:102` |
### `cms.cms_svc` → `catalog.catalog_cache`

| HTTP | operation | summary | Вызывающий репозиторий | Контракт получателя |
|---|---|---|---|---|
| `POST /api/v1/elastic-offers/offers:search-one` | `searchOneElasticOffer` | Search for object of Offers | `app/modules/seo/actions/fill_template.go` | `resources/openapi/elastic_offers/paths.yaml:33` |
### `cms.cms_svc` → `catalog.pim`

| HTTP | operation | summary | Вызывающий репозиторий | Контракт получателя |
|---|---|---|---|---|
| `GET /api/v1/products/published/{id}` | `getProduct` | Get the object of Product by ID | `app/modules/common/actions/validate_products.go` | `resources/openapi/products/paths.yaml:448` |
| `POST /api/v1/products/published:search` | `searchProducts` | Search for objects of Product | `app/modules/common/actions/validate_products.go` | `resources/openapi/products/paths.yaml:421` |
### `sales_channels.customer_api_gateway` → `cms.cms_svc`

| HTTP | operation | summary | Вызывающий репозиторий | Контракт получателя |
|---|---|---|---|---|
| `POST /api/v1/contents/banners:search` | `searchBanners` | Search for objects of type Banner | `app/modules/cms/actions/search_banners.go` | `resources/openapi/contents/banners-paths.yaml:5` |
| `POST /api/v1/contents/pages:search` | `searchPages` | Search for objects of type Page | `app/modules/cms/actions/search_pages.go` | `resources/openapi/contents/pages-paths.yaml:5` |
| `POST /api/v1/seo/templates:search-one` | `searchOneSeoTemplate` | Search for an object of SeoTemplate | `app/modules/cms/actions/get_product_section.go` | `resources/openapi/seo/seo-templates-paths.yaml:100` |

## Kafka

### `cms.fact.nameplate-product-links.1`

- Публикуют: `cms.cms_svc` — `app/modules/nameplates/kafka/events.go:22`, `app/modules/nameplates/kafka/messages.go:7`
- Подтверждённых подписчиков в коде нет.

### `cms.fact.nameplates.1`

- Публикуют: `cms.cms_svc` — `app/modules/nameplates/kafka/events.go:16`, `app/modules/nameplates/kafka/messages.go:6`
- Подтверждённых подписчиков в коде нет.

## Базы данных

- `cms.cms_svc_db` — cms_cms; DB_CONNECTION=postgres (.env.example:18,21); владение подтверждено database/migrations.

## Ограничения

HTTP и Kafka — подтверждённые статические связи кода. Связи пользователей, UI, Files, внешних систем и БД — курируемый контекст (основания в таблице выше), не проверенные сетевые вызовы. Runtime, реальный трафик, деплой, очереди и внешние сервисы не проверялись. Неподтверждённые кандидаты — в [coverage](../sources/coverage.md).
