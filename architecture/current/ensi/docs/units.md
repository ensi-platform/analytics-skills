# Units — текущая архитектура Ensi

**Снимок:** 1.3 · **Дата наблюдения:** 2026-12-29. Это не ADR и не схема решения фичи. Полные ограничения — в [coverage](../sources/coverage.md), ревизии — в [manifest](../sources/manifest.json).

## Состав

- Состав домена в `platform.c4`: `units.action_audit`, `units.action_audit_db`, `units.admin_auth`, `units.admin_auth_db`, `units.bu`, `units.bu_db`, `units.seller_auth`, `units.seller_auth_db`
- Логические сервисы: Business Units, Admin Auth, Seller Auth, Action Audit.

## Контекстные и хранилищные связи

Это не подтверждённые сетевые вызовы: пользовательский контекст, файловые связи и владение БД.

| От | К | Подпись | Основание |
|---|---|---|---|
| `units.bu` | `files.files_cache` | Документы B2B | Storage::disk в app/Domain/Support/Actions/CreateTempFileAction.php |
| `units.bu` | `units.bu_db` | Хранение данных | database/migrations; .env.example (DB_CONNECTION, DB_DATABASE) |
| `units.admin_auth` | `units.admin_auth_db` | Хранение данных | database/migrations; .env.example (DB_CONNECTION, DB_DATABASE) |
| `units.seller_auth` | `units.seller_auth_db` | Хранение данных | database/migrations; .env.example (DB_CONNECTION, DB_DATABASE) |
| `units.action_audit` | `units.action_audit_db` | Хранение данных | database/migrations; .env.example (DB_CONNECTION, DB_DATABASE) |

## HTTP-вызовы с доказательствами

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
### `catalog.offers` → `units.bu`

| HTTP | operation | summary | Вызывающий репозиторий | Контракт получателя |
|---|---|---|---|---|
| `POST /api/v1/stores/stores:search` | `searchStores` | Получить список складов, удовлетворяющих условиям | `app/Domain/Offers/Actions/Offers/MigrateEntitiesFromCatalogAction.php`, `app/Domain/Stocks/Actions/Stocks/AutoCreateBaseStocksByOfferAction.php`, `app/Domain/Stocks/Actions/Stocks/RefreshStocksDataAction.php` | `public/api-docs/v1/stores/paths.yaml:111` |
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
### `customers.customer_auth` → `units.bu`

| HTTP | operation | summary | Вызывающий репозиторий | Контракт получателя |
|---|---|---|---|---|
| `POST /api/v1/b2b-clients/b2b-clients:search` | `searchB2bClients` | Search for objects of B2BClient | `app/Domain/Users/Actions/Users/VerifyB2BIsRegisteredAction.php` | `public/api-docs/v1/b2b/b2b-clients-paths.yaml:122` |
### `logistic.logistic_svc` → `units.bu`

| HTTP | operation | summary | Вызывающий репозиторий | Контракт получателя |
|---|---|---|---|---|
| `GET /api/v1/sellers/sellers/{id}` | `getSeller` | Get the object of Seller by id | `app/Domain/Kafka/Messages/Listen/Dtos/DeliveryDto.php` | `public/api-docs/v1/sellers/paths.yaml:31` |
| `GET /api/v1/stores/stores/{id}` | `getStore` | Получить информацию о складе | `app/Domain/Kafka/Messages/Listen/Dtos/DeliveryDto.php` | `public/api-docs/v1/stores/paths.yaml:30` |
### `sales_channels.customer_api_gateway` → `units.bu`

| HTTP | operation | summary | Вызывающий репозиторий | Контракт получателя |
|---|---|---|---|---|
| `DELETE /api/v1/b2b-clients/b2b-clients/{id}` | `deleteB2bClient` | Deleting an object of B2BClient | `app/modules/units/actions/create_b2b_client.go` | `public/api-docs/v1/b2b/b2b-clients-paths.yaml:80` |
| `POST /api/v1/b2b-clients/b2b-client-register` | `registerB2bClient` | Register new B2BClient | `app/modules/units/actions/create_b2b_client.go` | `public/api-docs/v1/b2b/b2b-clients-paths.yaml:147` |
| `POST /api/v1/sellers/sellers` | `createSeller` | Creating an object of Seller | `app/modules/units/actions/create_seller.go` | `public/api-docs/v1/sellers/paths.yaml:5` |
| `POST /api/v1/stores/stores:search` | `searchStores` | Получить список складов, удовлетворяющих условиям | `app/modules/orders/actions/commit_order.go` | `public/api-docs/v1/stores/paths.yaml:111` |
### `units.bu` → `units.admin_auth`

| HTTP | operation | summary | Вызывающий репозиторий | Контракт получателя |
|---|---|---|---|---|
| `POST /api/v1/users` | `createUser` | Создание объекта типа User | `app/Domain/Sellers/Actions/NewSellerWithOperatorAction.php` | `public/api-docs/v1/users/paths.yaml:65` |
| `POST /api/v1/users/{id}:add-roles` | `addRolesToUser` | Добавление ролей пользователю | `app/Domain/Sellers/Actions/NewSellerWithOperatorAction.php` | `public/api-docs/v1/users/paths.yaml:235` |

## Kafka

### `action-audit.fact.events.1`

- Подписаны: `units.action_audit` — `app/Domain/Kafka/Actions/Listen/AuditEventListenAction.php:9`, `config/kafka-consumer.php:16`
- Подтверждённых публикаторов в коде нет.

### `admin-auth.fact.deactivated-user.1`

- Публикуют: `units.admin_auth` — `app/Domain/Kafka/Messages/Send/Events/DeactivatedUserMessage.php:23`
- Подтверждённых подписчиков в коде нет.

### `admin-auth.fact.generated-password-token.1`

- Публикуют: `units.admin_auth` — `app/Domain/Kafka/Messages/Send/Events/PasswordTokenMessage.php:24`
- Подтверждённых подписчиков в коде нет.

### `admin-auth.fact.users.1`

- Публикуют: `units.admin_auth` — `app/Domain/Kafka/Actions/Send/Events/SendUserEventAction.php:19`
- Подтверждённых подписчиков в коде нет.

### `units.fact.b2b-registration-applications.1`

- Публикуют: `units.bu` — `app/Domain/Kafka/Actions/Send/SendB2BRegistrationApplicationEventAction.php:17`
- Подтверждённых подписчиков в коде нет.

### `units.fact.stores.1`

- Публикуют: `units.bu` — `app/Domain/Kafka/Actions/Send/SendStoreEventAction.php:17`
- Подтверждённых подписчиков в коде нет.

## Базы данных

- `units.bu_db` — units_bu; DB_CONNECTION=pgsql (.env.example:15,18); владение подтверждено database/migrations.
- `units.admin_auth_db` — units_admin_auth; DB_CONNECTION=pgsql (.env.example:15,18); владение подтверждено database/migrations.
- `units.seller_auth_db` — units_seller_auth; DB_CONNECTION=pgsql (.env.example:15,18); владение подтверждено database/migrations.
- `units.action_audit_db` — units_action_audit; DB_CONNECTION=pgsql (.env.example:16,19); владение подтверждено database/migrations.

## Ограничения

HTTP и Kafka — подтверждённые статические связи кода. Связи пользователей, UI, Files, внешних систем и БД — курируемый контекст (основания в таблице выше), не проверенные сетевые вызовы. Runtime, реальный трафик, деплой, очереди и внешние сервисы не проверялись. Неподтверждённые кандидаты — в [coverage](../sources/coverage.md).
