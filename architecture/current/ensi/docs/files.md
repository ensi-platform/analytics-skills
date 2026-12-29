# Files — текущая архитектура Ensi

**Снимок:** 1.3 · **Дата наблюдения:** 2026-12-29. Это не ADR и не схема решения фичи. Полные ограничения — в [coverage](../sources/coverage.md), ревизии — в [manifest](../sources/manifest.json).

## Состав

- Состав домена в `platform.c4`: `files.files_cache`, `files.image_resizer`, `files.object_storage`

## Контекстные и хранилищные связи

Это не подтверждённые сетевые вызовы: пользовательский контекст, файловые связи и владение БД.

| От | К | Подпись | Основание |
|---|---|---|---|
| `sales_channels.customer_apps` | `files.files_cache` | Изображения с ресайзом | ARCHITECTURE.md:147; projects/ensi/model/birdview-relations.c4 |
| `catalog.pim` | `files.files_cache` | Файлы товаров | ARCHITECTURE.md:147; projects/ensi/model/birdview-relations.c4 |
| `catalog.feed` | `files.files_cache` | Файлы фидов | ARCHITECTURE.md:147; projects/ensi/model/birdview-relations.c4 |
| `cms.cms_svc` | `files.files_cache` | Изображения контента | ARCHITECTURE.md:147; projects/ensi/model/birdview-relations.c4 |
| `orders.oms` | `files.files_cache` | Файлы заказов и возвратов | Storage::disk в app/Domain/Orders/Actions/Order/AttachOrderFileAction.php; app/Domain/Refunds/Actions/Refund/AttachRefundFileAction.php |
| `logistic.logistic_svc` | `files.files_cache` | Документы доставки | Storage::disk в app/Domain/DeliveryServices/Actions/DeliveryServiceDocument/SaveDeliveryServiceDocumentFileAction.php |
| `customers.customers_svc` | `files.files_cache` | Аватары клиентов | Storage::disk в app/Domain/Customers/Actions/Customers/SaveAvatarAction.php |
| `sales_channels.customer_api_gateway` | `files.files_cache` | Защищённые файлы и QR | Storage::disk/EnsiFilesystemManager в app/Domain/Common/Actions/GetProtectedFilePathAction.php; app/Domain/Orders/Actions/Oms/GetQrImageAction.php |
| `communication.internal_messenger` | `files.files_cache` | Вложения сообщений | Storage::disk в app/Domain/Messages/Actions/CreateAttachmentAction.php |
| `units.bu` | `files.files_cache` | Документы B2B | Storage::disk в app/Domain/Support/Actions/CreateTempFileAction.php |
| `backoffice.admin_gui_backend` | `files.files_cache` | Загрузка файлов и защищённые файлы | Storage::disk в app/Domain/Common/Actions/GetProtectedFilePathAction.php; 12 upload/attach/preload HTTP-вызовов в PIM/CMS/Logistic/OMS/BU (flows.json) |
| `files.files_cache` | `files.image_resizer` | Запрос изображения | проектная схема Files |
| `files.image_resizer` | `files.object_storage` | Исходный файл | проектная схема Files |

## Загрузка файлов из Admin GUI

Найдено 12 HTTP-вызовов `upload`/`attach`/`preload` из `backoffice.admin_gui_backend` в доменные сервисы. Прямых HTTP-вызовов Files нет; Admin GUI Backend обращается к ним, а сервисы работают с filesystem.

| Сервис-получатель | HTTP | operation | Доказательство вызывающего | Контракт получателя |
|---|---|---|---|---|
| `bu` | `POST /api/v1/b2b-clients/b2b-clients-documents:preload-file` | `preloadB2bDocumentFile` | `app/Domain/Units/Actions/B2BClients/PreloadB2bDocumentFileAction.php` | `public/api-docs/v1/b2b/b2b-documents-paths.yaml:128` |
| `cms` | `POST /api/v1/contents/banners/{id}:upload-file` | `uploadBannerFile` | `app/Domain/Cms/Actions/Banners/UploadBannerFileAction.php` | `resources/openapi/contents/banners-paths.yaml:136` |
| `logistic` | `POST /api/v1/delivery-services/delivery-service-documents/{id}:upload-file` | `uploadDeliveryServiceDocumentFile` | `app/Domain/Logistic/Actions/DeliveryServiceDocuments/SaveDeliveryServiceDocumentFileAction.php` | `public/api-docs/v1/delivery-services/paths.yaml:263` |
| `oms` | `POST /api/v1/orders/orders/{id}:attach-file` | `attachOrderFile` | `app/Domain/Orders/Actions/Orders/AttachOrderFileAction.php` | `resources/openapi/orders/paths.yaml:292` |
| `oms` | `POST /api/v1/refunds/refunds/{id}:attach-file` | `attachRefundFile` | `app/Domain/Orders/Actions/Refunds/AttachRefundFileAction.php` | `resources/openapi/refunds/paths.yaml:172` |
| `pim` | `POST /api/v1/categories/properties/directory:preload-file` | `preloadDirectoryValueFile` | `app/Domain/Catalog/Actions/Properties/PreloadDirectoryFileAction.php` | `resources/openapi/categories/paths.yaml:497` |
| `pim` | `POST /api/v1/categories/properties/directory:preload-image` | `preloadDirectoryValueImage` | `app/Domain/Catalog/Actions/Properties/PreloadDirectoryImageAction.php` | `resources/openapi/categories/paths.yaml:474` |
| `pim` | `POST /api/v1/classifiers/brands/{id}:upload-image` | `uploadBrandImage` | `app/Domain/Catalog/Actions/Classifiers/Brands/SaveBrandImageAction.php` | `resources/openapi/classifiers/paths.yaml:540` |
| `pim` | `POST /api/v1/classifiers/brands:preload-image` | `preloadBrandImage` | `app/Domain/Catalog/Actions/Classifiers/Brands/PreloadBrandImageAction.php` | `resources/openapi/classifiers/paths.yaml:591` |
| `pim` | `POST /api/v1/imports/products:preload-file` | `preloadImportFile` | `app/Domain/Catalog/Actions/Imports/PreloadImportFileAction.php` | `resources/openapi/imports/paths.yaml:112` |
| `pim` | `POST /api/v1/products/products/{id}:upload-image` | `uploadProductImage` | `app/Domain/Catalog/Actions/Products/UploadProductImageAction.php` | `resources/openapi/products/paths.yaml:704` |
| `pim` | `POST /api/v1/products/products:preload-image` | `preloadProductImage` | `app/Domain/Catalog/Actions/Products/PreloadProductImageAction.php` | `resources/openapi/products/paths.yaml:158` |


## HTTP-вызовы с доказательствами

Подтверждённых HTTP-вызовов, входящих в домен или исходящих из него, нет.

## Kafka

Подтверждённых Kafka-топиков, связанных с доменом, нет.
## Базы данных


## Ограничения

HTTP и Kafka — подтверждённые статические связи кода. Связи пользователей, UI, Files, внешних систем и БД — курируемый контекст (основания в таблице выше), не проверенные сетевые вызовы. Runtime, реальный трафик, деплой, очереди и внешние сервисы не проверялись. Неподтверждённые кандидаты — в [coverage](../sources/coverage.md).
