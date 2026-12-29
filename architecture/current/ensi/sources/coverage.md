# Покрытие и ограничения снимка

**Версия снимка:** 1.3 · **Дата наблюдения:** 2026-12-29 · **Статус:** актуален для зафиксированных ревизий

## Что подтверждено

- Домены: 12 (включая Files).
- Birdview: 12 доменов, включая Files; для Files есть отдельная доменная схема.
- Доменные схемы: 12.
- Логические сервисы: 22; сервисных элементов: 22 — один логический сервис показан одним элементом.
- Go/PHP: в модели выбранная реализация из facts.json (Go, если он есть), стек — только свойство technology. API-контракты не являются отдельными контейнерами.
- Подтверждённые HTTP-вызовы: 523; плюс 6 контекстных рёбер `http` и 38 контекстных `uses` (включая владение БД).
- Kafka-топики: 39; сторон-публикаторов: 34; сторон-подписчиков: 54.
- Репозитории с зафиксированным SHA: 37 из 37.
- Datastore-элементов: 20 — 19 БД с подтверждённым использованием и индекс Catalog Cache. Без подтверждённого постоянного хранилища: admin-gui-backend, customer-api-gateway, seller-gui-backend (причины по каждому — в docs/<домен>.md; у admin_gui_backend и seller_gui_backend — SQLite :memory:, у customer-api-gateway — неиспользуемые таблицы очередей Goravel).
- Контекстных связей (акторы, UI, Files, внешние системы, БД): 44; это не HTTP-доказательства, основания — ниже.

| Домен | Сервисы (логические) | HTTP в docs | Kafka-топики в docs | Docs |
|---|---|---|---|---|
| Sales channels | 1 | 38 | 0 | [docs/sales_channels.md](../docs/sales_channels.md) |
| Backoffice | 2 | 418 | 0 | [docs/backoffice.md](../docs/backoffice.md) |
| Catalog | 4 | 157 | 18 | [docs/catalog.md](../docs/catalog.md) |
| Orders | 2 | 52 | 3 | [docs/orders.md](../docs/orders.md) |
| Logistic | 1 | 71 | 3 | [docs/logistic.md](../docs/logistic.md) |
| Customers | 3 | 68 | 11 | [docs/customers.md](../docs/customers.md) |
| CMS | 1 | 44 | 2 | [docs/cms.md](../docs/cms.md) |
| Marketing | 1 | 19 | 2 | [docs/marketing.md](../docs/marketing.md) |
| Reviews | 1 | 11 | 0 | [docs/reviews.md](../docs/reviews.md) |
| Communication | 2 | 41 | 14 | [docs/communication.md](../docs/communication.md) |
| Units | 4 | 102 | 6 | [docs/units.md](../docs/units.md) |
| Files | 0 | 0 | 0 | [docs/files.md](../docs/files.md) |

HTTP-вызовы в docs включают входящие и исходящие для домена; цифры не суммируются по доменам. Один сервис — один элемент (выбранная Go-реализация из facts.json); входы к нему идут напрямую, без API-узлов.

## Контекстные связи

В модели есть курируемые связи акторы → UI → BFF, сервисы → внешние системы и Files, сервисы → свои БД. Это не подтверждённые сетевые вызовы: основания записаны у каждого ребра в `model/generated/flows.c4` и в таблицах docs. Источники: `ARCHITECTURE.md:35,147`, `PROJECT-MAP.md:33,90`, проектная схема Files и старая модель `projects/ensi/model/birdview-relations.c4`; БД — `.env.example` и миграции.

## Неподтверждённые кандидаты (Kafka)

| Кандидат | Откуда | Почему не связь | Что нужно |
|---|---|---|---|
| `action-audit.fact.events.1` — admin-gui-backend (publisher) | facts.json | config-only: нет вызова publish в коде | Подтвердить вызов публикации в коде |
| `catalog.fact.customer-updated.1` — нет подписчика | kafka-verification.json | В коде подписчик не подтверждён | Найти подписчика или признать тупиковое событие |
| `customer-auth.fact.password-reset-first.1` — нет подписчика | kafka-verification.json | В коде подписчик не подтверждён | Найти подписчика или признать тупиковое событие |
| `customer-auth.fact.password-reset-second.1` — нет подписчика | kafka-verification.json | В коде подписчик не подтверждён | Найти подписчика или признать тупиковое событие |
| `action-audit.fact.events.1` — нет публикатора | kafka-verification.json | В коде публикатор не подтверждён | Найти вызывающий код или убрать из модели |
| `customer-auth.fact.password-reset-success.1` — нет публикатора | kafka-verification.json | В коде публикатор не подтверждён | Найти вызывающий код или убрать из модели |
| `customer-auth.fact.password-reset.1` — нет публикатора | kafka-verification.json | В коде публикатор не подтверждён | Найти вызывающий код или убрать из модели |
| `customers.fact.customer-updated.1` — нет публикатора | kafka-verification.json | В коде публикатор не подтверждён | Найти вызывающий код или убрать из модели |
| `units.fact.store-pickup-times.1` — нет публикатора | kafka-verification.json | В коде публикатор не подтверждён | Найти вызывающий код или убрать из модели |

Отдельные кандидаты (только конфигурация, без подтверждения в коде): `catalog.fact.customer-updated.1`; `customer-auth.fact.password-reset-first.1`; `customer-auth.fact.password-reset-second.1`; `action-audit.fact.events.1`; `customer-auth.fact.password-reset-success.1`; `customer-auth.fact.password-reset.1`; `customers.fact.customer-updated.1`; `units.fact.store-pickup-times.1`.

## Исключения и неглубокий охват

- Runtime-поведение, реальный трафик, деплой и мониторинг не проверялись.
- Фоновые задания, очереди (кроме Kafka), кэши, DNS и внешние SaaS не покрывались.
- Не моделируются внутренние классы, ER-модели, сценарии и диаграммы последовательностей.
- Связи акторы → UI → BFF, сервисы → внешние системы и Files, сервисы → БД — курируемый контекст из ARCHITECTURE.md / PROJECT-MAP и старой модели; они не проверялись как фактические HTTP-соединения.
- Фронтенды включены в свои домены и связаны с BFF контекстной связью; их исходники отдельно не анализировались.
- Files включён в Birdview через контекстные связи с customer_apps и 10 сервисами, в `app` которых реально используются `Storage::disk`/`EnsiFilesystemManager`: PIM, OMS, Feed, BU, CMS, Logistic, Customers, Customer API Gateway, Internal Messenger и Admin GUI Backend. Источник связей — код, а не composer-зависимость; внутренняя цепочка files_cache → image_resizer → object_storage показана как контекст.
- Загрузки из Admin GUI подтверждены 12 HTTP-вызовами `upload/attach/preload`: admin_gui_backend → PIM 7, OMS 2, BU 1, CMS 1, Logistic 1. Это классифицировано в таблице `docs/files.md`. Прямого HTTP из admin_gui_backend в Files нет: файлы сохраняют доменные сервисы. Поэтому Admin → Files показан как курируемое контекстное ребро `uses` для защищённого чтения и связи «загрузка через сервисы», а не как HTTP-вызов. Более широкий file-like срез — 39 вызовов (включая list/search/delete) — загрузками не является.
- В seller-gui-backend нет upload-эндпоинтов: 48 маршрутов — auth, units, logistic, menu. В старом seller-gui-frontend-1.1 обработчик загрузки только пишет console.log. Поэтому контекстной связи seller_gui_backend → Files нет.

## Состояние источников и расхождения

- Все репозитории читались при зафиксированных ревизиях из `sources/manifest.json`; все они чистые.
- Все 37 репозиториев с `.git`; у всех есть SHA. Статус снимка: актуален для зафиксированных ревизий.
- Расхождения с PROJECT-MAP: в исходном тексте PIM назван PHP-реализацией с пустым Go-репозиторием; в коде есть pim-go, и выбран он. Сейчас у пяти сервисов есть обе реализации: pim, catalog-cache, oms, cms, customer-api-gateway. В снимке один элемент на сервис — выбранная Go-реализация; отдельные PHP-элементы не показываются. Признаков deprecated у PHP-реализаций в README/коде не найдено; активность реализации в runtime не устанавливалась.
- PROJECT-MAP перечисляет связи с внешними системами/фронтендами как контекст; они перенесены в модель как курируемые context-связи с указанием основания, а не как подтверждённые HTTP-вызовы.
- Старые сгенерированные модели/раскладки Ensi не использовались как источник фактов; их контекстные связи (акторы, UI, Files, внешние системы) использованы только как basis и не считаются доказательством кода.

## Что не проверено в runtime

Запуск сервисов, реальные HTTP-вызовы, доставка Kafka-сообщений, срабатывание фоновых обработчиков, доступность внешних систем и конфигурация деплоя не проверялись. Это статическая картина кода.

## Команды и инструменты

- `.agents/skills/ensi-current-architecture/scripts/extract_facts.py` — кандидаты сервисов и Kafka из конфигурации.
- `.agents/skills/ensi-current-architecture/scripts/extract_http.py` — HTTP-вызовы и OpenAPI-контракты.
- `.agents/skills/ensi-current-architecture/scripts/extract_kafka.py` — проверка Kafka по коду.
- `.agents/skills/ensi-current-architecture/scripts/build_snapshot.py` — модель, виды, docs и manifest.
- `npx --offline likec4@1.62.0 validate .` — проверка LikeC4.

Точные аргументы, SHA-256 адаптеров и выходов — в [manifest](manifest.json).
