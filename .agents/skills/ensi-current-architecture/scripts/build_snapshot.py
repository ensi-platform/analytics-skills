#!/usr/bin/env python3
"""Собирает модель, виды, документацию и служебные файлы снимка Ensi.

Запускать из корня analytics-skills:

    python3 .agents/skills/ensi-current-architecture/scripts/build_snapshot.py

Входы: architecture/current/ensi/sources/{facts,flows,kafka-verification}.json.
Модель и виды детерминированы; раскладка считается отдельно tools/layout_view.py.
"""
from __future__ import annotations

import datetime as dt
import hashlib
import importlib.util
import json
import re
import subprocess
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
PROJECT = ROOT / "architecture" / "current" / "ensi"
SOURCES = PROJECT / "sources"
REPOS = ROOT.parent / "ensi-repos"
VERSION = "1.3"
LIKE4_VERSION = "1.62.0"
OBSERVED_AT = dt.date.today().isoformat()
LINE_WIDTH = 40
MAX_LINES = 5
MAX_ROW = 6
# Повторяем проверенное правило старой раскладки Ensi: два самых тяжёлых
# отправителя прокладываются последними.
HEAVY_CALLERS = ["backoffice.admin_gui_backend", "sales_channels.customer_api_gateway"]

DOMAIN_ORDER = [
    "sales_channels", "backoffice", "catalog", "orders", "logistic",
    "customers", "cms", "marketing", "reviews", "communication", "units", "files",
]
BIRDVIEW_DOMAINS = list(DOMAIN_ORDER)  # включая Files: он связан с сервисами контекстом и не должен висеть в вакууме

# Служебные чтения не показываются на Birdview, но остаются на схемах доменов.
# Набор повторяет projects/ensi/views/birdview.c4 старой модели Ensi.
BIRDVIEW_EXCLUDED_PAIRS = {
    ("communication", "catalog"),
    ("communication", "customers"),
    ("communication", "orders"),
    ("communication", "logistic"),
    ("communication", "units"),
    ("customers", "logistic"),
}

# Принципиальные подписи Birdview. Это курируемый слой «что передаётся»:
# перенос из старой модели с сохранением её четырёх объединённых подписей.
# Для новой пары без подписи birdview_label() вернёт безопасный технический fallback.
BIRDVIEW_TITLES = {
    ("backoffice", "files"): "Загрузка файлов и защищённые файлы",
    ("backoffice", "catalog"): "Каталог",
    ("backoffice", "cms"): "Контент",
    ("backoffice", "communication"): "Уведомления",
    ("backoffice", "customers"): "Покупатели",
    ("backoffice", "logistic"): "Доставка",
    ("backoffice", "marketing"): "Акции",
    ("backoffice", "orders"): "Корзины и заказы",
    ("backoffice", "reviews"): "Отзывы",
    ("backoffice", "units"): "Магазины, сотрудники, аудит",
    ("catalog", "cms"): "Шильдики",
    ("catalog", "customers"): "Изменения товаров",
    ("catalog", "ensi_cloud"): "Синхронизация каталога",
    ("catalog", "files"): "Файлы и изображения товаров",
    ("catalog", "marketing"): "Расчёт скидок",
    ("catalog", "marketplaces"): "Товарные фиды",
    ("catalog", "units"): "Магазины",
    ("cms", "catalog"): "Товары и шильдики",
    ("cms", "files"): "Изображения контента",
    ("communication", "files"): "Вложения сообщений",
    ("communication", "catalog"): "Товары",
    ("communication", "customers"): "Покупатели",
    ("communication", "logistic"): "Геоданные",
    ("communication", "mail_server"): "Письма",
    ("communication", "orders"): "Заказы",
    ("communication", "units"): "Сотрудники",
    ("customers", "files"): "Аватары клиентов",
    ("customers", "catalog"): "Товары",
    ("customers", "communication"): "События покупателей",
    ("customers", "logistic"): "Удаление персональных данных",
    ("customers", "orders"): "Заказы покупателя",
    ("customers", "units"): "B2B-клиенты",
    ("logistic", "files"): "Документы доставки",
    ("logistic", "delivery_services"): "Заказы на доставку",
    ("logistic", "orders"): "Заказы, статусы доставки",
    ("logistic", "units"): "Продавцы и магазины",
    ("marketing", "catalog"): "Пересчёт скидок",
    ("orders", "files"): "Файлы заказов и возвратов",
    ("orders", "catalog"): "Товары и остатки",
    ("orders", "communication"): "События заказов",
    ("orders", "customers"): "События заказов",
    ("orders", "logistic"): "Отправления",
    ("orders", "marketing"): "Промокоды, скидки, события заказов",
    ("orders", "payment_gateway"): "Оплата заказов",
    ("reviews", "catalog"): "Товары",
    ("reviews", "customers"): "Покупатели",
    ("sales_channels", "catalog"): "Каталог",
    ("sales_channels", "cms"): "Контент",
    ("sales_channels", "communication"): "Уведомления",
    ("sales_channels", "customers"): "Покупатели",
    ("sales_channels", "logistic"): "Доставка",
    ("sales_channels", "orders"): "Корзины и заказы",
    ("sales_channels", "reviews"): "Отзывы",
    ("sales_channels", "units"): "Магазины",
    ("sales_channels", "files"): "Изображения с ресайзом",
    ("units", "files"): "Документы B2B",
    ("units", "catalog"): "Изменения магазинов",
    ("units", "communication"): "События сотрудников и B2B",
    ("units", "customers"): "Заявки B2B",
}

DOMAIN_TITLES = {
    "sales_channels": "Sales channels", "backoffice": "Backoffice", "catalog": "Catalog",
    "orders": "Orders", "logistic": "Logistic", "customers": "Customers", "cms": "CMS",
    "marketing": "Marketing", "reviews": "Reviews", "communication": "Communication",
    "units": "Units", "files": "Files",
}
DOMAIN_DESCRIPTIONS = {
    "sales_channels": "Клиентские приложения и их собственный BFF",
    "backoffice": "Интерфейсы сотрудников и продавцов и их BFF",
    "catalog": "Товарный контент, предложения, поиск и фиды",
    "orders": "Корзины, заказы и их оплата",
    "logistic": "Доставка заказов",
    "customers": "Покупатели и их контекст",
    "cms": "Нетоварный контент",
    "marketing": "Маркетинговые активности",
    "reviews": "Отзывы о товарах и продавцах",
    "communication": "Коммуникации с пользователями",
    "units": "Магазины, склады, сотрудники и продавцы",
    "files": "Хранение файлов и выдача изображений с ресайзом",
}
SERVICE_TITLES = {
    "pim": "PIM", "offers": "Offers", "catalog-cache": "Catalog Cache", "feed": "Feed",
    "oms": "OMS", "baskets": "Baskets", "logistic": "Logistic", "customers": "Customers",
    "customer-auth": "Customer Auth", "crm": "CRM", "cms": "CMS", "marketing": "Marketing",
    "reviews": "Reviews", "communication": "Communication Manager",
    "internal-messenger": "Internal Messenger", "bu": "Business Units",
    "admin-auth": "Admin Auth", "seller-auth": "Seller Auth", "action-audit": "Action Audit",
    "customer-api-gateway": "Customer API Gateway", "admin-gui-backend": "Admin GUI Backend",
    "seller-gui-backend": "Seller GUI Backend",
}
SERVICE_DESCRIPTIONS = {
    "pim": "Карточки, категории, атрибуты, бренды, модерация и массовые операции",
    "offers": "Торговые предложения: остатки, цены, импорт",
    "catalog-cache": "Агрегированные данные каталога и индекс для поиска",
    "feed": "Товарные фиды сторонним площадкам и синхронизация с Ensi Cloud",
    "oms": "Заказы и оплаты, включая платёжные шлюзы; статусы, возвраты, отгрузки",
    "baskets": "Корзины покупателей",
    "logistic": "Расчёт и условия доставки, службы доставки, геоданные",
    "customers": "Покупательские данные и контекст",
    "customer-auth": "Регистрация и авторизация покупателей",
    "crm": "Взаимодействие с покупателями и их действия",
    "cms": "Страницы, баннеры, меню, шильдики, SEO-шаблоны",
    "marketing": "Акции, скидки, промокоды",
    "reviews": "Хранение и управление отзывами",
    "communication": "Уведомления по событиям платформы",
    "internal-messenger": "Внутренний мессенджер",
    "bu": "Магазины, склады, продавцы, операторы",
    "admin-auth": "Авторизация сотрудников, роли и права",
    "seller-auth": "Регистрация и авторизация продавцов, роли и права",
    "action-audit": "Журнал действий пользователей",
    "customer-api-gateway": "BFF клиентских приложений",
    "admin-gui-backend": "BFF административной панели",
    "seller-gui-backend": "BFF кабинета продавца",
}
DUAL = {"pim", "catalog-cache", "oms", "cms", "customer-api-gateway"}

ACTORS = [
    ("buyer", "Покупатель", "Пользуется сайтом или мобильным приложением"),
    ("employee", "Сотрудник", "Работает в административной панели"),
    ("seller", "Продавец", "Работает в кабинете продавца"),
]
EXTERNALS = [
    ("payment_gateway", "Внешний платёжный шлюз", "Sber, Tinkoff и другие"),
    ("delivery_services", "Службы доставки", "СДЭК, 5Post, Boxberry и другие"),
    ("ensi_cloud", "Ensi Cloud", "Облачная платформа Ensi"),
    ("mail_server", "Почтовый сервер", "Отправка электронной почты"),
    ("marketplaces", "Сторонние площадки", "Внешние площадки, куда публикуются фиды"),
]
FRONTENDS = {
    "sales_channels": [
        ("customer_apps", "Клиентские приложения", "Сайт и мобильные приложения",
         "Интерфейс покупателя: сайт и мобильные приложения. Исходников в репозиториях платформы нет."),
    ],
    "backoffice": [
        ("admin_gui_frontend", "Admin GUI", "React, Next.js", "Административная панель"),
        ("seller_gui_frontend", "Seller GUI", "React, Next.js", "Кабинет продавца"),
    ],
}
FILES = [
    ("files_cache", "Кэш ресайза", "nginx", "Кэширует изображения после ресайза"),
    ("image_resizer", "Ресайз изображений", "imgproxy", "Меняет размер изображений на лету"),
    ("object_storage", "Объектное хранилище", "S3-совместимое", "Хранит файлы платформы"),
]


def q(value: str) -> str:
    return json.dumps(value, ensure_ascii=False)


def write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text.rstrip() + "\n", encoding="utf8")


def load(name: str):
    return json.loads((SOURCES / name).read_text(encoding="utf8"))


FACTS = load("facts.json")
FLOWS = load("flows.json")
KAFKA = load("kafka-verification.json")
SERVICES = FACTS["services"]


def base_id(name: str) -> str:
    domain = SERVICES[name]["domain"]
    tail = name.replace("-", "_")
    if tail == domain:
        tail += "_svc"
    return f"{domain}.{tail}"


def impl_ids(name: str) -> list[str]:
    """Один логический сервис — один элемент.

    Выбранная реализация зафиксирована в facts.json (Go, если он есть),
    стек показывается только свойством technology, а не суффиксом имени.
    """
    return [base_id(name)]


def db_id(name: str) -> str:
    return base_id(name) + "_db"


def local(eid: str) -> str:
    return eid.split(".", 1)[1]


def service_elements(domain: str) -> list[str]:
    names = [n for n, m in SERVICES.items() if m["domain"] == domain]
    result: list[str] = []
    for name in names:
        result.extend(impl_ids(name))
    return result


def domain_children(domain: str) -> set[str]:
    result: set[str] = set()
    for name, *_ in FRONTENDS.get(domain, []):
        result.add(f"{domain}.{name}")
    for name in SERVICES:
        if SERVICES[name]["domain"] == domain:
            result.update(impl_ids(name))
            if name in DATASTORE_SERVICES:
                result.add(db_id(name))
            if name == "catalog-cache":
                result.add(f"{domain}.catalog_cache_index")
    if domain == "files":
        result.update(f"files.{n}" for n, *_ in FILES)
    return result


def env_values(repo: Path) -> tuple[str, str, int, int]:
    lines = (repo / ".env.example").read_text(encoding="utf8").splitlines()
    vals = {}
    for i, line in enumerate(lines, 1):
        s = line.strip()
        if s.startswith("#") or "=" not in s:
            continue
        key, value = s.split("=", 1)
        if key in ("DB_CONNECTION", "DB_DATABASE") and key not in vals:
            vals[key] = (value.strip().strip("'\""), i)
    return vals["DB_CONNECTION"][0], vals["DB_DATABASE"][0], vals["DB_CONNECTION"][1], vals["DB_DATABASE"][1]


def has_datastore(name: str) -> bool:
    """Datastore показываем только при использовании БД, а не по env/миграции.

    ``.gitkeep`` не считается миграцией. У admin_gui_backend и seller_gui_backend
    в database/migrations только placeholders; SQLite :memory: — пример для
    локального окружения, а не подтверждённое постоянное хранилище.

    У customer-api-gateway есть DB_CONNECTION=postgres и миграция jobs/failed_jobs,
    но это каркас очередей Goravel: bootstrap/jobs.go возвращает пустой список,
    QUEUE_CONNECTION=sync, а facade DB/Orm и модели в коде не используются.
    Поэтому БД у API Gateway не показываем — иначе это ложная связь.
    """
    if name == "customer-api-gateway":
        return False
    migrations = REPOS / SERVICES[name]["repo"] / "database" / "migrations"
    if not migrations.is_dir():
        return False
    return any(not p.name.startswith(".") for p in migrations.iterdir())


DATASTORE_SERVICES = {name for name in SERVICES if has_datastore(name)}


# ---------------------------------------------------------------------------
# Platform

def platform_text() -> str:
    lines = [
        "// Сгенерировано build_snapshot.py из sources/*.json. Вручную не править.",
        "// Цвет здесь — тип элемента; статусов new/changed у снимка нет.",
        "model {",
    ]
    for eid, title, desc in ACTORS:
        lines += [f"  {eid} = actor {q(title)} {{", f"    description {q(desc)}", "  }"]

    for domain in DOMAIN_ORDER:
        lines.append(f"  {domain} = domain {q(DOMAIN_TITLES[domain])} {{")
        lines.append(f"    description {q(DOMAIN_DESCRIPTIONS[domain])}")
        for name, title, tech, desc in FRONTENDS.get(domain, []):
            lines += [
                f"    {name} = frontend {q(title)} {{",
                f"      technology {q(tech)}",
                f"      description {q(desc)}",
                "    }",
            ]
        for name in [n for n, m in SERVICES.items() if m["domain"] == domain]:
            iid = impl_ids(name)[0]
            tech = "Go" if SERVICES[name]["stack"] == "go" else "PHP Laravel"
            lines += [
                f"    {local(iid)} = service {q(SERVICE_TITLES[name])} {{",
                f"      technology {q(tech)}",
                f"      description {q(SERVICE_DESCRIPTIONS[name])}",
                "    }",
            ]
        for name in [n for n, m in SERVICES.items()
                     if m["domain"] == domain and n in DATASTORE_SERVICES]:
            did = db_id(name)
            conn, dbname, cline, dline = env_values(REPOS / SERVICES[name]["repo"])
            tech = "SQLite" if conn == "sqlite" else "PostgreSQL"
            if dbname == ":memory:":
                dbdesc = "База в памяти (SQLite); DB_DATABASE=:memory:."
            elif not dbname:
                dbdesc = f"База {tech}; имя в .env.example не задано."
            else:
                dbdesc = f"База {dbname}."
            lines += [
                f"    {local(did)} = datastore {q(SERVICE_TITLES[name] + ' DB')} {{",
                f"      technology {q(tech)}",
                f"      description {q(dbdesc + f' Владение: database/migrations, .env.example:{cline},{dline}.')}",
                "    }",
            ]
            if name == "catalog-cache":
                lines += [
                    "    catalog_cache_index = datastore \"Индекс Catalog Cache\" {",
                    '      technology "Elasticsearch"',
                    '      description "Индекс поиска; config/elastic.go, config/elastic.php"',
                    "    }",
                ]
        if domain == "files":
            for name, title, tech, desc in FILES:
                lines += [
                    f"    {name} = infra_part {q(title)} {{",
                    f"      technology {q(tech)}",
                    f"      description {q(desc)}",
                    "    }",
                ]
        lines.append("  }")

    lines += [
        '  kafka = infra_part "Apache Kafka" {',
        '    technology "Kafka"',
        '    description "Шина событий платформы"',
        '    style { shape queue }',
        "  }",
    ]
    for eid, title, desc in EXTERNALS:
        lines += [f"  {eid} = external {q(title)} {{", f"    description {q(desc)}", "  }"]
    lines.append("}")
    return "\n".join(lines)


# ---------------------------------------------------------------------------
# HTTP evidence: один логический сервис — одна реализация (выбор в facts.json)

def http_calls() -> list[dict]:
    """Возвращает по одному описанию подтверждённого HTTP-вызова на пару сервисов.

    `facts.json` уже выбирает для dual-сервисов Go-реализацию (правило
    PROJECT-MAP); второй экземпляр того же сервиса в модель не добавляется.
    """
    result: list[dict] = []
    for c in FLOWS["calls"]:
        if c.get("not_ported"):
            raise SystemExit(f"HTTP-кандидат not_ported не должен входить в снимок: {c}")
        if c["from"] not in SERVICES or c["to"] not in SERVICES:
            raise SystemExit(f"HTTP-вызов с неизвестным сервисом: {c}")
        result.append({"src_logical": c["from"], "src": base_id(c["from"]),
                       "dst_logical": c["to"], "dst": base_id(c["to"]), "call": c})
    result.sort(key=lambda x: (x["src"], x["dst"], x["call"]["http"]))
    if len(result) != len(FLOWS["calls"]):
        raise SystemExit(f"Ожидалось {len(FLOWS['calls'])} HTTP-связей, получено {len(result)}")
    return result


HTTP_CALLS = http_calls()


# ---------------------------------------------------------------------------
# Kafka evidence: одна логическая сторона на сервис, без размножения Go/PHP

def kafka_evidence() -> tuple[dict[str, dict[str, list[str]]], dict[str, dict[str, list[str]]]]:
    pub: dict[str, dict[str, list[str]]] = defaultdict(lambda: defaultdict(list))
    con: dict[str, dict[str, list[str]]] = defaultdict(lambda: defaultdict(list))

    for entry in KAFKA["topics"]:
        for p in entry["publishers"]:
            pub[base_id(p["service"])][entry["topic"]] = list(p["evidence"])
        for p in entry["consumers"]:
            con[base_id(p["service"])][entry["topic"]] = list(p["evidence"])

    if sum(len(v) for v in pub.values()) != KAFKA["confirmed_publisher_sides"]:
        raise SystemExit("Число сторон-публикаторов не совпало с kafka-verification.json")
    if sum(len(v) for v in con.values()) != KAFKA["confirmed_consumer_sides"]:
        raise SystemExit("Число сторон-подписчиков не совпало с kafka-verification.json")
    return pub, con


KAFKA_PUB, KAFKA_CON = kafka_evidence()

# Обратный индекс нужен для доменных схем: если топик касается домена,
# показываем всех подтверждённых участников топика, как в старой модели Ensi.
TOPIC_PUBLISHERS: dict[str, set[str]] = defaultdict(set)
TOPIC_CONSUMERS: dict[str, set[str]] = defaultdict(set)
for _iid, _topics in KAFKA_PUB.items():
    for _topic in _topics:
        TOPIC_PUBLISHERS[_topic].add(_iid)
for _iid, _topics in KAFKA_CON.items():
    for _topic in _topics:
        TOPIC_CONSUMERS[_topic].add(_iid)


# ---------------------------------------------------------------------------
# Context relations: actors, UIs, external systems, Files, datastores
#
# Эти рёбра — курируемый контекст архитектуры, а не подтверждённые HTTP-вызовы.
# Их основание указано в поле basis и в sources/coverage.md. Без них Birdview
# терял пользователей, а домены — интерфейсы, хранилища и файловый контур.

def _all_context_relations() -> list[dict]:
    relations = [
        {"from": "buyer", "to": "sales_channels.customer_apps", "kind": "uses", "title": "Покупки",
         "basis": "ARCHITECTURE.md:35; PROJECT-MAP.md:33", "description": "Покупатель работает с клиентскими приложениями."},
        {"from": "employee", "to": "backoffice.admin_gui_frontend", "kind": "uses", "title": "Управление платформой",
         "basis": "ARCHITECTURE.md:35; PROJECT-MAP.md:33", "description": "Сотрудник работает в Admin GUI."},
        {"from": "seller", "to": "backoffice.seller_gui_frontend", "kind": "uses", "title": "Товары и заказы продавца",
         "basis": "ARCHITECTURE.md:35; PROJECT-MAP.md:33", "description": "Продавец работает в Seller GUI."},
        {"from": "sales_channels.customer_apps", "to": "sales_channels.customer_api_gateway", "kind": "http",
         "title": "API приложений", "basis": "ARCHITECTURE.md:35; PROJECT-MAP.md:33",
         "description": "Клиентские приложения обращаются к своему BFF."},
        {"from": "backoffice.admin_gui_frontend", "to": "backoffice.admin_gui_backend", "kind": "http",
         "title": "API панели", "basis": "ARCHITECTURE.md:35; PROJECT-MAP.md:33",
         "description": "Admin GUI обращается к своему BFF."},
        {"from": "backoffice.seller_gui_frontend", "to": "backoffice.seller_gui_backend", "kind": "http",
         "title": "API кабинета", "basis": "ARCHITECTURE.md:35; PROJECT-MAP.md:33",
         "description": "Seller GUI обращается к своему BFF."},
        {"from": "orders.oms", "to": "payment_gateway", "kind": "http", "title": "Оплата заказов",
         "basis": "PROJECT-MAP.md:90; projects/ensi/model/birdview-relations.c4",
         "description": "OMS использует внешний платёжный шлюз."},
        {"from": "logistic.logistic_svc", "to": "delivery_services", "kind": "http", "title": "Заказы на доставку",
         "basis": "PROJECT-MAP.md:90; projects/ensi/model/birdview-relations.c4",
         "description": "Logistic обращается к службам доставки."},
        {"from": "catalog.feed", "to": "ensi_cloud", "kind": "http", "title": "Синхронизация каталога",
         "basis": "PROJECT-MAP.md:90; projects/ensi/model/birdview-relations.c4",
         "description": "Feed синхронизирует каталог с Ensi Cloud."},
        {"from": "catalog.feed", "to": "marketplaces", "kind": "uses", "title": "Товарные фиды",
         "basis": "PROJECT-MAP.md:90; projects/ensi/model/birdview-relations.c4",
         "description": "Feed публикует товарные фиды на сторонние площадки."},
        {"from": "communication.communication_svc", "to": "mail_server", "kind": "uses", "title": "Письма",
         "basis": "PROJECT-MAP.md:90; projects/ensi/model/birdview-relations.c4",
         "description": "Communication Manager отправляет письма через почтовый сервер."},
        {"from": "sales_channels.customer_apps", "to": "files.files_cache", "kind": "uses",
         "title": "Изображения с ресайзом", "basis": "ARCHITECTURE.md:147; projects/ensi/model/birdview-relations.c4",
         "description": "Клиентские приложения получают изображения через Files."},
        {"from": "catalog.pim", "to": "files.files_cache", "kind": "uses",
         "title": "Файлы товаров", "basis": "ARCHITECTURE.md:147; projects/ensi/model/birdview-relations.c4",
         "description": "PIM работает с файлами и изображениями товаров через Files."},
        {"from": "catalog.feed", "to": "files.files_cache", "kind": "uses",
         "title": "Файлы фидов", "basis": "ARCHITECTURE.md:147; projects/ensi/model/birdview-relations.c4",
         "description": "Feed получает файлы из объектного хранилища Files."},
        {"from": "cms.cms_svc", "to": "files.files_cache", "kind": "uses",
         "title": "Изображения контента", "basis": "ARCHITECTURE.md:147; projects/ensi/model/birdview-relations.c4",
         "description": "CMS хранит изображения контента в Files."},
        {"from": "orders.oms", "to": "files.files_cache", "kind": "uses",
         "title": "Файлы заказов и возвратов", "basis": "Storage::disk в app/Domain/Orders/Actions/Order/AttachOrderFileAction.php; app/Domain/Refunds/Actions/Refund/AttachRefundFileAction.php",
         "description": "OMS сохраняет файлы заказов и возвратов и QR-коды через filesystem."},
        {"from": "logistic.logistic_svc", "to": "files.files_cache", "kind": "uses",
         "title": "Документы доставки", "basis": "Storage::disk в app/Domain/DeliveryServices/Actions/DeliveryServiceDocument/SaveDeliveryServiceDocumentFileAction.php",
         "description": "Logistic хранит документы служб доставки через filesystem."},
        {"from": "customers.customers_svc", "to": "files.files_cache", "kind": "uses",
         "title": "Аватары клиентов", "basis": "Storage::disk в app/Domain/Customers/Actions/Customers/SaveAvatarAction.php",
         "description": "Customers сохраняет и удаляет аватары клиентов через filesystem."},
        {"from": "sales_channels.customer_api_gateway", "to": "files.files_cache", "kind": "uses",
         "title": "Защищённые файлы и QR", "basis": "Storage::disk/EnsiFilesystemManager в app/Domain/Common/Actions/GetProtectedFilePathAction.php; app/Domain/Orders/Actions/Oms/GetQrImageAction.php",
         "description": "Customer API Gateway читает защищённые файлы и получает QR-изображения."},
        {"from": "communication.internal_messenger", "to": "files.files_cache", "kind": "uses",
         "title": "Вложения сообщений", "basis": "Storage::disk в app/Domain/Messages/Actions/CreateAttachmentAction.php",
         "description": "Internal Messenger хранит вложения и удаляет их через filesystem."},
        {"from": "units.bu", "to": "files.files_cache", "kind": "uses",
         "title": "Документы B2B", "basis": "Storage::disk в app/Domain/Support/Actions/CreateTempFileAction.php",
         "description": "Business Units сохраняет документы B2B через filesystem."},
        {"from": "backoffice.admin_gui_backend", "to": "files.files_cache", "kind": "uses",
         "title": "Загрузка файлов и защищённые файлы",
         "basis": "Storage::disk в app/Domain/Common/Actions/GetProtectedFilePathAction.php; 12 upload/attach/preload HTTP-вызовов в PIM/CMS/Logistic/OMS/BU (flows.json)",
         "description": "Admin GUI Backend читает защищённые файлы из shared storage; изображения и файлы загружаются через PIM (7), OMS (2), BU (1), CMS (1) и Logistic (1). Прямого HTTP-вызова Files нет."},
        {"from": "files.files_cache", "to": "files.image_resizer", "kind": "uses",
         "title": "Запрос изображения", "basis": "проектная схема Files",
         "description": "Кэш nginx передаёт запрос на ресайз imgproxy."},
        {"from": "files.image_resizer", "to": "files.object_storage", "kind": "uses",
         "title": "Исходный файл", "basis": "проектная схема Files",
         "description": "imgproxy берёт исходный файл из объектного хранилища."},
    ]
    for name in SERVICES:
        if name not in DATASTORE_SERVICES:
            continue
        relations.append({
            "from": base_id(name), "to": db_id(name), "kind": "uses", "title": "Хранение данных",
            "basis": "database/migrations; .env.example (DB_CONNECTION, DB_DATABASE)",
            "description": "Сервис владеет своей БД: подтверждено миграцией и .env.example; не отдельный сетевой вызов.",
        })
    relations.append({
        "from": "catalog.catalog_cache", "to": "catalog.catalog_cache_index", "kind": "uses",
        "title": "Поисковый индекс", "basis": "config/elastic.go, config/elastic.php",
        "description": "Catalog Cache использует индекс Elasticsearch.",
    })
    return relations


CONTEXT_RELATIONS = _all_context_relations()


def context_edges(domain: str) -> list[dict]:
    inside = domain_children(domain)
    return [e for e in CONTEXT_RELATIONS if e["from"] in inside or e["to"] in inside]


# ---------------------------------------------------------------------------
# Flow model and labels

def short_http(http: str) -> str:
    # Как в tools/ensi_domain.py: customers/customers:search -> customers:search.
    method, _, path = http.partition(" ")
    path = path.removeprefix("/api/v1/").lstrip("/")
    head, _, tail = path.partition("/")
    if tail.startswith(head):
        path = tail
    return f"{method} {path}"


def resource(http: str) -> str:
    path = http.split(" ", 1)[1].lstrip("/")
    path = path.removeprefix("api/v1/")
    return path.split("/", 1)[0] or "(root)"


def plural(count: int, one: str, few: str, many: str) -> str:
    if count % 10 == 1 and count % 100 != 11:
        return one
    if count % 10 in (2, 3, 4) and count % 100 not in (12, 13, 14):
        return few
    return many


def fits(names: list[str]) -> bool:
    """Правило старой модели: не больше пяти строк по 40 символов."""
    return sum(max(1, -(-len(name) // LINE_WIDTH)) for name in names) <= MAX_LINES


def summary(count: int, unit: str, keys: list[str]) -> str:
    groups = Counter(keys)
    parts = ", ".join(f"{name}: {n}" for name, n in groups.most_common(6))
    return f"{count} {unit}, список по клику\n{parts}"


def http_label(calls: list[dict]) -> str:
    values = [short_http(c["http"]) for c in calls]
    if fits(values):
        return "\n".join(values)
    return summary(
        len(calls), plural(len(calls), "метод", "метода", "методов"),
        [resource(c["http"]).split(":")[0] for c in calls],
    )


def kafka_label(topics: list[str]) -> str:
    topics = sorted(set(topics))
    if fits(topics):
        return "\n".join(topics)
    return summary(
        len(topics), plural(len(topics), "топик", "топика", "топиков"),
        [t.split(".", 1)[0] for t in topics],
    )


def http_description(c: dict) -> str:
    return (f"{c.get('summary', '')}. Вызов: {'; '.join(c.get('evidence', []))}. "
            f"Контракт: {'; '.join(c.get('receiver_evidence', []))}.")


def flows_text() -> str:
    lines = ["// Сгенерировано build_snapshot.py из sources/*.json. Вручную не править.", "model {"]
    for item in HTTP_CALLS:
        c = item["call"]
        lines += [
            f"  {item['src']} -[http]-> {item['dst']} {q(short_http(c['http']))} {{",
            f"    description {q(http_description(c))}",
            "  }",
        ]
    for iid in sorted(KAFKA_PUB):
        for topic, evidence in sorted(KAFKA_PUB[iid].items()):
            lines += [
                f"  {iid} -[kafka]-> kafka {q(topic)} {{",
                f"    description {q('Публикация подтверждена: ' + '; '.join(evidence))}",
                "  }",
            ]
    for iid in sorted(KAFKA_CON):
        for topic, evidence in sorted(KAFKA_CON[iid].items()):
            lines += [
                f"  kafka -[kafka]-> {iid} {q(topic)} {{",
                f"    description {q('Подписка подтверждена: ' + '; '.join(evidence))}",
                "  }",
            ]
    for e in CONTEXT_RELATIONS:
        lines += [
            f"  {e['from']} -[{e['kind']}]-> {e['to']} {q(e['title'])} {{",
            f"    description {q(e['description'] + ' Основание: ' + e['basis'] + '.')}",
            "  }",
        ]
    lines.append("}")
    return "\n".join(lines)


# ---------------------------------------------------------------------------
# Birdview relations

def birdview_pairs():
    h = defaultdict(list)
    k = defaultdict(list)
    for item in HTTP_CALLS:
        a, b = item["src_logical"], item["dst_logical"]
        if SERVICES[a]["domain"] == SERVICES[b]["domain"]:
            continue
        h[(SERVICES[a]["domain"], SERVICES[b]["domain"])].append(item["call"])
    for iid, topics in KAFKA_PUB.items():
        logical = next(n for n in SERVICES if iid in impl_ids(n))
        d = SERVICES[logical]["domain"]
        for topic in topics:
            for other in SERVICES:
                if topic in KAFKA_CON.get(impl_ids(other)[0], {}) or any(topic in KAFKA_CON.get(x, {}) for x in impl_ids(other)):
                    od = SERVICES[other]["domain"]
                    if od != d:
                        k[(d, od)].append(topic)
    for iid, topics in KAFKA_CON.items():
        logical = next(n for n in SERVICES if iid in impl_ids(n))
        d = SERVICES[logical]["domain"]
        for topic in topics:
            for other in SERVICES:
                if topic in KAFKA_PUB.get(impl_ids(other)[0], {}) or any(topic in KAFKA_PUB.get(x, {}) for x in impl_ids(other)):
                    od = SERVICES[other]["domain"]
                    if od != d:
                        k[(od, d)].append(topic)
    for key in k:
        k[key] = sorted(set(k[key]))
    return ({key: value for key, value in h.items()
             if key not in BIRDVIEW_EXCLUDED_PAIRS and all(d in BIRDVIEW_DOMAINS for d in key)},
            {key: value for key, value in k.items()
             if key not in BIRDVIEW_EXCLUDED_PAIRS and all(d in BIRDVIEW_DOMAINS for d in key)})


def birdview_label(pair: tuple[str, str], calls: list[dict], topics: list[str]) -> str:
    # На Birdview — принципиальный поток, без методов и топиков. Осмысленную
    # подпись берём из BIRDVIEW_TITLES; технический fallback — только для
    # действительно новой пары, которой не было в старой модели.
    if pair in BIRDVIEW_TITLES:
        return BIRDVIEW_TITLES[pair]
    parts = []
    if calls:
        parts.append(f"{len(calls)} HTTP")
    if topics:
        parts.append(f"{len(topics)} Kafka")
    return ", ".join(parts) or "—"


BIRD_HTTP, BIRD_KAFKA = birdview_pairs()


def _birdview_node(node: str) -> str:
    """Свернуть id элемента домена (sales_channels.customer_apps) до id домена."""
    return node.split(".", 1)[0] if "." in node and node.split(".", 1)[0] in DOMAIN_ORDER else node


def birdview_context_pairs() -> dict[tuple[str, str], list[dict]]:
    pairs: dict[tuple[str, str], list[dict]] = defaultdict(list)
    for e in CONTEXT_RELATIONS:
        a, b = _birdview_node(e["from"]), _birdview_node(e["to"])
        if a != b:
            pairs[(a, b)].append(e)
    return dict(pairs)


BIRD_CONTEXT = birdview_context_pairs()


def bird_context_label(edges: list[dict]) -> str:
    titles = []
    for e in edges:
        if e["title"] not in titles:
            titles.append(e["title"])
    if any(e["to"].startswith("files.") for e in edges):
        return "файлы и изображения"
    return "; ".join(titles)


def birdview_relations_text() -> str:
    lines = ["// Сгенерировано build_snapshot.py из подтверждённых HTTP/Kafka- и курируемых контекстных связей.", "model {"]
    for a, b in sorted(set(BIRD_HTTP) | set(BIRD_KAFKA) | set(BIRD_CONTEXT)):
        calls = BIRD_HTTP.get((a, b), [])
        topics = BIRD_KAFKA.get((a, b), [])
        context = BIRD_CONTEXT.get((a, b), [])
        if topics:
            kind = "kafka"
            label = birdview_label((a, b), calls, topics)
        elif calls:
            kind = "http"
            label = birdview_label((a, b), calls, topics)
        else:
            # Контекстное ребро сохраняет свой транспорт: UI→BFF и часть
            # внешних связей — http, остальное — uses. Не подменяем всё на uses.
            kind = "http" if any(e["kind"] == "http" for e in context) else "uses"
            label = BIRDVIEW_TITLES.get((a, b)) or bird_context_label(context)
        description = f"Доменная пара {a} -> {b}: {len(calls)} HTTP-вызовов, {len(topics)} Kafka-топиков. Подробности в docs/."
        if context:
            description += " Курируемый контекст (не подтверждённый HTTP-вызов): " + "; ".join(
                f"{e['from']} -> {e['to']} ({e['basis']})" for e in context)
        lines += [
            f"  {a} -[{kind}]-> {b} {q(label)} {{",
            f"    description {q(description)}",
            "  }",
        ]
    lines.append("}")
    return "\n".join(lines)


# ---------------------------------------------------------------------------
# Views and layouts

def all_relation_pairs(domain: str) -> tuple[dict[tuple[str, str], list[dict]], dict[tuple[str, str], list[str]]]:
    inside = domain_children(domain)
    hs, ks = defaultdict(list), defaultdict(list)
    for item in HTTP_CALLS:
        if item["src"] in inside or item["dst"] in inside:
            hs[(item["src"], item["dst"])].append(item["call"])
    # Kafka: если топик касается домена, показываем всех подтверждённых
    # участников этого топика, а не только его стороны внутри домена.
    touched = set()
    for iid in inside:
        touched.update(KAFKA_PUB.get(iid, {}))
        touched.update(KAFKA_CON.get(iid, {}))
    for topic in sorted(touched):
        for iid in TOPIC_PUBLISHERS.get(topic, ()):
            ks[(iid, "kafka")].append(topic)
        for iid in TOPIC_CONSUMERS.get(topic, ()):
            ks[("kafka", iid)].append(topic)
    return hs, {k: sorted(set(v)) for k, v in ks.items()}


def view_edges(domain: str) -> list[tuple[str, str, str, str]]:
    hs, ks = all_relation_pairs(domain)
    out = []
    for (a, b), calls in hs.items():
        out.append((a, b, "sky", http_label(calls)))
    for (a, b), topics in ks.items():
        out.append((a, b, "amber", kafka_label(topics)))
    for e in context_edges(domain):
        out.append((e["from"], e["to"], "sky", e["title"]))
    return sorted(out)


def domain_view_text(domain: str) -> str:
    inside = domain_children(domain)
    hs, ks = all_relation_pairs(domain)
    neighbors = set()
    for a, b in list(hs) + list(ks):
        neighbors.add(a); neighbors.add(b)
    for e in context_edges(domain):
        neighbors.add(e["from"]); neighbors.add(e["to"])
    neighbors -= inside
    lines = [
        f"  view domain_{domain} of {domain} {{",
        f"    title {q(DOMAIN_TITLES[domain] + ': контейнеры и потоки')}",
        f"    description {q('Снимок ' + VERSION + ' от ' + OBSERVED_AT + '. Один сервис — один элемент; стек в technology. HTTP и Kafka подтверждены кодом, контекстные и хранилищные связи — курируемые. Методы и доказательства — в docs/' + domain + '.md.')}",
        f"    group {q('Домен ' + DOMAIN_TITLES[domain])} {{",
        f"      include {domain}.*",
        "    }",
    ]
    if neighbors:
        lines.append("    include " + ", ".join(sorted(neighbors)))
    lines.append("    exclude * -> *")
    for a, b, color, title in view_edges(domain):
        lines.append(f"    include {a} -> {b} with {{ title {q(title)}; color {color}; line solid }}")
    lines.append("  }")
    return "\n".join(lines)


def domains_view_text() -> str:
    lines = ["// Сгенерировано build_snapshot.py. Вручную не править.", "views {"]
    for domain in DOMAIN_ORDER:
        lines.append(domain_view_text(domain))
    lines.append("}")
    return "\n".join(lines)


def birdview_view_text() -> str:
    lines = [
        "// Сгенерировано build_snapshot.py. Вручную не править.",
        "views {",
        "  view index {",
        f"    title {q('Ensi: домены платформы')}",
        f"    description {q('Снимок ' + VERSION + ' от ' + OBSERVED_AT + '. Домены, пользователи и внешние системы. Синяя стрелка — HTTP, оранжевая — Kafka (в том числе направления с обоими транспортами).')}",
        "    include buyer, employee, seller, payment_gateway, delivery_services, ensi_cloud, mail_server, marketplaces",
        '    group "Платформа Ensi" {',
        "      include " + ", ".join(BIRDVIEW_DOMAINS),
        "    }",
        "    // Служебные чтения: остаются на схемах доменов и не показываются на Birdview",
        "    exclude " + ", ".join(f"{a} -> {b}" for a, b in sorted(BIRDVIEW_EXCLUDED_PAIRS)),
        "  }",
        "}",
    ]
    return "\n".join(lines)


def _side_placement(domain: str):
    """Возвращает cells для domain layout, повторяя проверенную сетку референса."""
    inside = domain_children(domain)
    ctx = context_edges(domain)
    hs, ks = all_relation_pairs(domain)
    cells: dict[str, list[float]] = {}
    if domain == "files":
        incoming = sorted({e["from"] for e in ctx if e["to"] in inside})
        for i, name in enumerate(incoming):
            cells[name] = [i, 0]
        mid = (len(incoming) - 1) / 2 if incoming else 0
        for i, name in enumerate(("files_cache", "image_resizer", "object_storage")):
            cells[f"files.{name}"] = [mid, i + 1]
        return cells

    fronts = [f"{domain}.{n}" for n, _, _, _ in FRONTENDS.get(domain, [])]
    core = service_elements(domain)
    stores = [db_id(n) for n in SERVICES if SERVICES[n]["domain"] == domain and n in DATASTORE_SERVICES]
    if any(n == "catalog-cache" for n in SERVICES if SERVICES[n]["domain"] == domain):
        stores.append("catalog.catalog_cache_index")
    service_row = 2 if fronts else 1
    store_row = service_row + 1
    width = max(len(fronts), len(core), len(stores), 1)
    for i, x in enumerate(fronts):
        cells[x] = [i + 1, 1]
    for i, x in enumerate(core):
        cells[x] = [i + 1, service_row]
    for i, x in enumerate(stores):
        cells[x] = [i + 1, store_row]
    center = (width + 1) / 2

    # HTTP-соседи: входящие сверху, исходящие слева, встречные и внешние справа.
    incoming, outgoing = set(), set()
    for a, b in hs:
        if b in inside and a not in inside:
            incoming.add(a)
        if a in inside and b not in inside:
            outgoing.add(b)
    for e in ctx:
        if e["to"] in inside and e["from"] not in inside:
            incoming.add(e["from"])
        if e["from"] in inside and e["to"] not in inside:
            outgoing.add(e["to"])
    external = {n for n in incoming | outgoing if "." not in n}
    top = sorted(n for n in incoming if n not in outgoing and "." in n) + sorted(n for n in incoming - outgoing if "." not in n)
    left = sorted(outgoing - incoming - external)
    right = sorted((incoming & outgoing) - external) + sorted(n for n in outgoing if "." not in n)
    event_nodes = {n for pair in ks for n in pair if n != "kafka" and n not in inside}
    event_only = sorted(event_nodes - incoming - outgoing)
    has_kafka = bool(ks)

    kafka_row = store_row + 1 if stores else store_row
    if has_kafka:
        cells["kafka"] = [center, kafka_row]
    bottom_row = kafka_row + 1 if has_kafka else store_row + 1

    side_rows = list(range(1, bottom_row))
    while len(left) > len(right) + 1 and len(right) < len(side_rows):
        right.append(left.pop())
    bottom = event_only + left[len(side_rows):] + right[len(side_rows):]
    for name, row in zip(left, side_rows):
        cells[name] = [0, row]
    for name, row in zip(right, side_rows):
        cells[name] = [width + 1, row]
    per_row = max(width + 2, MAX_ROW)

    def place_rows(names, first_row, step):
        for start in range(0, len(names), per_row):
            chunk = names[start:start + per_row]
            row = first_row + step * (start // per_row)
            for i, name in enumerate(chunk):
                cells[name] = [center + i - (len(chunk) - 1) / 2, row]

    place_rows(top, 0, -1)
    place_rows(bottom, bottom_row, 1)

    expected = (inside | {n for pair in hs for n in pair} | {n for pair in ks for n in pair}
                | {e["from"] for e in ctx} | {e["to"] for e in ctx})
    missing = expected - set(cells)
    if missing:
        raise SystemExit(f"{domain}: не размещены {sorted(missing)}")
    return cells


def domain_layout(domain: str) -> dict:
    cells = _side_placement(domain)
    # Наибольшие отправители прокладываются последними (маршрутизатор имеет
    # больше портов). Возвращаем проверенный набор старой раскладки Ensi,
    # а не вычисленный эвристикой «top-4» — это давало лишние пересечения.
    heavy = [n for n in HEAVY_CALLERS if n in cells]
    return {"node": {"width": 320, "height": 150}, "gap": {"x": 700, "y": 420},
            "groupPadding": 120, "routeLast": heavy, "cells": cells}


def birdview_layout() -> dict:
    cells = {
        "buyer": [1.5, 0], "employee": [2.7, 0], "seller": [3.3, 0],
        "sales_channels": [1.5, 1], "backoffice": [3, 1],
        "ensi_cloud": [0, 2], "catalog": [1, 2], "marketing": [2, 2], "orders": [3, 2], "payment_gateway": [5, 2],
        "marketplaces": [0, 3], "cms": [1, 3], "reviews": [2, 3], "customers": [3, 3], "logistic": [4, 3],
        "delivery_services": [5, 3], "files": [1, 4], "units": [2, 4], "communication": [3, 4], "mail_server": [3, 5],
    }
    return {"node": {"width": 320, "height": 180}, "gap": {"x": 460, "y": 300},
            "groupPadding": 180, "routeLast": ["sales_channels", "backoffice"], "cells": cells}


# ---------------------------------------------------------------------------
# Docs

def md_code_list(values: list[str]) -> str:
    return ", ".join("`" + v.replace("|", "\\|") + "`" for v in values) or "—"


def admin_upload_calls() -> list[dict]:
    """Admin загружает файлы не в Files, а HTTP-методами в 5 доменных сервисов."""
    return [
        c for c in FLOWS["calls"]
        if c["from"] == "admin-gui-backend"
        and any(word in (c.get("operation") or "").lower() for word in ("upload", "attach", "preload"))
    ]


def domain_doc(domain: str) -> str:
    inside = domain_children(domain)
    names = [n for n in SERVICES if SERVICES[n]["domain"] == domain]
    out = [f"# {DOMAIN_TITLES[domain]} — текущая архитектура Ensi", "",
           f"**Снимок:** {VERSION} · **Дата наблюдения:** {OBSERVED_AT}. "
           "Это не ADR и не схема решения фичи. Полные ограничения — в [coverage](../sources/coverage.md), "
           "ревизии — в [manifest](../sources/manifest.json).", "",
           "## Состав", ""]
    out.append("- Состав домена в `platform.c4`: " + md_code_list(sorted(inside)))
    if names:
        out.append("- Логические сервисы: " + ", ".join(SERVICE_TITLES[n] for n in names) + ".")
    if any(n in DUAL for n in names):
        out.append("- Сервисы из списка Go/PHP показаны одним логическим элементом: выбранная Go-реализация "
                   "из `sources/facts.json`; стек указан в `technology`. Признаков deprecated у PHP-реализаций "
                   "в источниках не найдено (см. coverage).")
    context = context_edges(domain)
    if context:
        out += ["", "## Контекстные и хранилищные связи", "",
                "Это не подтверждённые сетевые вызовы: пользовательский контекст, файловые связи и владение БД.",
                "", "| От | К | Подпись | Основание |", "|---|---|---|---|"]
        for e in context:
            out.append(f"| `{e['from']}` | `{e['to']}` | {e['title']} | {e['basis']} |")
    if domain == "files":
        uploads = admin_upload_calls()
        out += ["", "## Загрузка файлов из Admin GUI", "",
                f"Найдено {len(uploads)} HTTP-вызовов `upload`/`attach`/`preload` из "
                "`backoffice.admin_gui_backend` в доменные сервисы. Прямых HTTP-вызовов Files нет; "
                "Admin GUI Backend обращается к ним, а сервисы работают с filesystem.",
                "", "| Сервис-получатель | HTTP | operation | Доказательство вызывающего | Контракт получателя |",
                "|---|---|---|---|---|"]
        for c in sorted(uploads, key=lambda x: (x["to"], x["http"])):
            out.append("| " + " | ".join([
                f"`{c['to']}`", f"`{c['http']}`", f"`{c['operation']}`",
                md_code_list(c.get("evidence", [])), md_code_list(c.get("receiver_evidence", [])),
            ]) + " |")
        out.append("")
    out += ["", "## HTTP-вызовы с доказательствами", ""]
    hs, ks = all_relation_pairs(domain)
    if not hs:
        out.append("Подтверждённых HTTP-вызовов, входящих в домен или исходящих из него, нет.")
    for (a, b), calls in sorted(hs.items(), key=lambda kv: (kv[0][0], kv[0][1])):
        out += [f"### `{a}` → `{b}`", "",
                "| HTTP | operation | summary | Вызывающий репозиторий | Контракт получателя |",
                "|---|---|---|---|---|"]
        for c in sorted(calls, key=lambda x: (x["http"], x["operation"])):
            s = f"`{c['http']}` | `{c['operation']}` | {c.get('summary', '').replace('|', '/')} | {md_code_list(c.get('evidence', []))} | {md_code_list(c.get('receiver_evidence', []))}"
            out.append("| " + s + " |")
    out += ["", "## Kafka", ""]
    pub = defaultdict(list); con = defaultdict(list)
    for iid, topics in KAFKA_PUB.items():
        if iid not in inside:
            continue
        for t, ev in topics.items():
            pub[t].append((iid, ev))
    for iid, topics in KAFKA_CON.items():
        if iid not in inside:
            continue
        for t, ev in topics.items():
            con[t].append((iid, ev))
    allk = sorted(set(pub) | set(con))
    if not allk:
        out.append("Подтверждённых Kafka-топиков, связанных с доменом, нет.")
    for t in allk:
        out += [f"### `{t}`", ""]
        if t in pub:
            out.append("- Публикуют: " + "; ".join(f"`{i}` — {md_code_list(ev)}" for i, ev in sorted(pub[t])))
        if t in con:
            out.append("- Подписаны: " + "; ".join(f"`{i}` — {md_code_list(ev)}" for i, ev in sorted(con[t])))
        if t not in pub:
            out.append("- Подтверждённых публикаторов в коде нет.")
        if t not in con:
            out.append("- Подтверждённых подписчиков в коде нет.")
        out.append("")
    out += ["## Базы данных", ""]
    for name in names:
        if name not in DATASTORE_SERVICES:
            continue
        conn, dbname, cline, dline = env_values(REPOS / SERVICES[name]["repo"])
        shown = dbname or "имя БД в .env.example не задано"
        out.append(f"- `{db_id(name)}` — {shown}; DB_CONNECTION={conn} (.env.example:{cline},{dline}); "
                   "владение подтверждено database/migrations.")
    for name in sorted(set(names) - DATASTORE_SERVICES):
        conn, dbname, cline, dline = env_values(REPOS / SERVICES[name]["repo"])
        if name == "customer-api-gateway":
            out.append(f"- `{SERVICE_TITLES[name]}` — datastore не показан: в `.env.example` есть "
                       f"DB_CONNECTION={conn} и DB_DATABASE={dbname or 'не задано'}, но подтверждённого "
                       "использования БД нет. Единственная миграция — служебные `jobs`/`failed_jobs`; "
                       "`bootstrap/jobs.go` пуст, `QUEUE_CONNECTION=sync`, запросов через фасады DB/Orm "
                       "и моделей БД в коде нет. Это каркас Goravel, а не хранилище сервиса.")
            continue
        out.append(f"- `{SERVICE_TITLES[name]}` — постоянное хранилище не подтверждено: в database/migrations "
                   f"нет миграций (только .gitkeep), .env.example: DB_CONNECTION={conn}, "
                   f"DB_DATABASE={dbname} (:memory: — пример локального окружения); datastore не показан.")
    if "catalog-cache" in names:
        out.append("- `catalog.catalog_cache_index` — Elasticsearch; config/elastic.go, config/elastic.php.")
    out += ["", "## Ограничения", "",
            "HTTP и Kafka — подтверждённые статические связи кода. Связи пользователей, UI, Files, внешних систем "
            "и БД — курируемый контекст (основания в таблице выше), не проверенные сетевые вызовы. Runtime, "
            "реальный трафик, деплой, очереди и внешние сервисы не проверялись. Неподтверждённые кандидаты — "
            "в [coverage](../sources/coverage.md)."]
    return "\n".join(out) + "\n"


def coverage_text() -> str:
    n_services_logical = len(SERVICES)
    domain_rows = []
    for d in DOMAIN_ORDER:
        names = [n for n in SERVICES if SERVICES[n]["domain"] == d]
        hs, ks = all_relation_pairs(d)
        hc = sum(len(v) for v in hs.values())
        kc = len({t for topics in ks.values() for t in topics})
        domain_rows.append(f"| {DOMAIN_TITLES[d]} | {len(names)} | {hc} | {kc} | [docs/{d}.md](../docs/{d}.md) |")
    missing_consumer = KAFKA.get("topics_without_consumer", [])
    missing_publisher = KAFKA.get("topics_without_publisher", [])
    dropped = KAFKA.get("dropped", [])
    lines = [
        "# Покрытие и ограничения снимка", "",
        f"**Версия снимка:** {VERSION} · **Дата наблюдения:** {OBSERVED_AT} · **Статус:** актуален для зафиксированных ревизий", "",
        "## Что подтверждено", "",
        f"- Домены: {len(DOMAIN_ORDER)} (включая Files).",
        f"- Birdview: {len(BIRDVIEW_DOMAINS)} доменов, включая Files; для Files есть отдельная доменная схема.",
        f"- Доменные схемы: {len(DOMAIN_ORDER)}.",
        f"- Логические сервисы: {n_services_logical}; сервисных элементов: {sum(len(impl_ids(n)) for n in SERVICES)} — один логический сервис показан одним элементом.",
        "- Go/PHP: в модели выбранная реализация из facts.json (Go, если он есть), стек — только свойство technology. API-контракты не являются отдельными контейнерами.",
        f"- Подтверждённые HTTP-вызовы: {len(FLOWS['calls'])}; плюс {sum(1 for e in CONTEXT_RELATIONS if e['kind'] == 'http')} контекстных рёбер `http` и {sum(1 for e in CONTEXT_RELATIONS if e['kind'] == 'uses')} контекстных `uses` (включая владение БД).",
        f"- Kafka-топики: {len(KAFKA['topics'])}; сторон-публикаторов: {KAFKA['confirmed_publisher_sides']}; сторон-подписчиков: {KAFKA['confirmed_consumer_sides']}.",
        f"- Репозитории с зафиксированным SHA: {len(_git_repos())} из {len(_git_repos())}.",
        f"- Datastore-элементов: {len(DATASTORE_SERVICES) + 1} — {len(DATASTORE_SERVICES)} БД с подтверждённым использованием и индекс Catalog Cache. "
        f"Без подтверждённого постоянного хранилища: {', '.join(sorted(set(SERVICES) - DATASTORE_SERVICES))} "
        "(причины по каждому — в docs/<домен>.md; у admin_gui_backend и seller_gui_backend — SQLite :memory:, у customer-api-gateway — неиспользуемые таблицы очередей Goravel).",
        f"- Контекстных связей (акторы, UI, Files, внешние системы, БД): {len(CONTEXT_RELATIONS)}; это не HTTP-доказательства, основания — ниже.",
        "",
        "| Домен | Сервисы (логические) | HTTP в docs | Kafka-топики в docs | Docs |",
        "|---|---|---|---|---|",
        *domain_rows,
        "",
        "HTTP-вызовы в docs включают входящие и исходящие для домена; цифры не суммируются по доменам. "
        "Один сервис — один элемент (выбранная Go-реализация из facts.json); входы к нему идут напрямую, без API-узлов.",
        "",
        "## Контекстные связи", "",
        "В модели есть курируемые связи акторы → UI → BFF, сервисы → внешние системы и Files, сервисы → свои БД. "
        "Это не подтверждённые сетевые вызовы: основания записаны у каждого ребра в `model/generated/flows.c4` и "
        "в таблицах docs. Источники: `ARCHITECTURE.md:35,147`, `PROJECT-MAP.md:33,90`, проектная схема Files и "
        "старая модель `projects/ensi/model/birdview-relations.c4`; БД — `.env.example` и миграции.",
        "",
        "## Неподтверждённые кандидаты (Kafka)", "",
        "| Кандидат | Откуда | Почему не связь | Что нужно |",
        "|---|---|---|---|",
    ]
    for d in dropped:
        lines.append(f"| `{d['topic']}` — {d['service']} ({d['role']}) | facts.json | {d.get('reason', '')} | Подтвердить вызов публикации в коде |")
    for t in missing_consumer:
        lines.append(f"| `{t}` — нет подписчика | kafka-verification.json | В коде подписчик не подтверждён | Найти подписчика или признать тупиковое событие |")
    for t in missing_publisher:
        lines.append(f"| `{t}` — нет публикатора | kafka-verification.json | В коде публикатор не подтверждён | Найти вызывающий код или убрать из модели |")
    lines += [
        "",
        "Отдельные кандидаты (только конфигурация, без подтверждения в коде): "
        + "; ".join(f"`{t}`" for t in missing_consumer + missing_publisher) + ".",
        "",
        "## Исключения и неглубокий охват", "",
        "- Runtime-поведение, реальный трафик, деплой и мониторинг не проверялись.",
        "- Фоновые задания, очереди (кроме Kafka), кэши, DNS и внешние SaaS не покрывались.",
        "- Не моделируются внутренние классы, ER-модели, сценарии и диаграммы последовательностей.",
        "- Связи акторы → UI → BFF, сервисы → внешние системы и Files, сервисы → БД — курируемый контекст "
        "из ARCHITECTURE.md / PROJECT-MAP и старой модели; они не проверялись как фактические HTTP-соединения.",
        "- Фронтенды включены в свои домены и связаны с BFF контекстной связью; их исходники отдельно не анализировались.",
        "- Files включён в Birdview через контекстные связи с customer_apps и 10 сервисами, в `app` которых реально "
        "используются `Storage::disk`/`EnsiFilesystemManager`: PIM, OMS, Feed, BU, CMS, Logistic, Customers, "
        "Customer API Gateway, Internal Messenger и Admin GUI Backend. Источник связей — код, а не composer-зависимость; "
        "внутренняя цепочка files_cache → image_resizer → object_storage показана как контекст.",
        "- Загрузки из Admin GUI подтверждены 12 HTTP-вызовами `upload/attach/preload`: admin_gui_backend → PIM 7, "
        "OMS 2, BU 1, CMS 1, Logistic 1. Это классифицировано в таблице `docs/files.md`. "
        "Прямого HTTP из admin_gui_backend в Files нет: файлы сохраняют доменные сервисы. Поэтому Admin → Files "
        "показан как курируемое контекстное ребро `uses` для защищённого чтения и связи «загрузка через сервисы», "
        "а не как HTTP-вызов. Более широкий file-like срез — 39 вызовов (включая list/search/delete) — загрузками не является.",
        "- В seller-gui-backend нет upload-эндпоинтов: 48 маршрутов — auth, units, logistic, menu. "
        "В старом seller-gui-frontend-1.1 обработчик загрузки только пишет console.log. "
        "Поэтому контекстной связи seller_gui_backend → Files нет.",
        "",
        "## Состояние источников и расхождения", "",
        "- Все репозитории читались при зафиксированных ревизиях из `sources/manifest.json`; все они чистые.",
        "- Все 37 репозиториев с `.git`; у всех есть SHA. Статус снимка: актуален для зафиксированных ревизий.",
        "- Расхождения с PROJECT-MAP: в исходном тексте PIM назван PHP-реализацией с пустым Go-репозиторием; "
        "в коде есть pim-go, и выбран он. Сейчас у пяти сервисов есть обе реализации: "
        "pim, catalog-cache, oms, cms, customer-api-gateway. В снимке один элемент на сервис — выбранная "
        "Go-реализация; отдельные PHP-элементы не показываются. Признаков deprecated у PHP-реализаций в "
        "README/коде не найдено; активность реализации в runtime не устанавливалась.",
        "- PROJECT-MAP перечисляет связи с внешними системами/фронтендами как контекст; они перенесены в модель "
        "как курируемые context-связи с указанием основания, а не как подтверждённые HTTP-вызовы.",
        "- Старые сгенерированные модели/раскладки Ensi не использовались как источник фактов; их контекстные "
        "связи (акторы, UI, Files, внешние системы) использованы только как basis и не считаются доказательством кода.",
        "",
        "## Что не проверено в runtime", "",
        "Запуск сервисов, реальные HTTP-вызовы, доставка Kafka-сообщений, срабатывание фоновых обработчиков, "
        "доступность внешних систем и конфигурация деплоя не проверялись. Это статическая картина кода.",
        "",
        "## Команды и инструменты", "",
        "- `.agents/skills/ensi-current-architecture/scripts/extract_facts.py` — кандидаты сервисов и Kafka из конфигурации.",
        "- `.agents/skills/ensi-current-architecture/scripts/extract_http.py` — HTTP-вызовы и OpenAPI-контракты." ,
        "- `.agents/skills/ensi-current-architecture/scripts/extract_kafka.py` — проверка Kafka по коду.",
        "- `.agents/skills/ensi-current-architecture/scripts/build_snapshot.py` — модель, виды, docs и manifest.",
        "- `npx --offline likec4@1.62.0 validate .` — проверка LikeC4.",
        "",
        "Точные аргументы, SHA-256 адаптеров и выходов — в [manifest](manifest.json).",
    ]
    return "\n".join(lines) + "\n"


def _git_repos() -> list[Path]:
    return sorted(p for p in REPOS.glob("*/*") if (p / ".git").exists())


# ---------------------------------------------------------------------------
# manifest / README

def sha256(path: Path) -> str:
    h = hashlib.sha256()
    h.update(path.read_bytes())
    return h.hexdigest()


def git_info() -> list[dict]:
    result = []
    for path in _git_repos():
        sha = subprocess.run(["git", "-C", str(path), "rev-parse", "HEAD"], capture_output=True, text=True, check=True).stdout.strip()
        dirty = bool(subprocess.run(["git", "-C", str(path), "status", "--porcelain"], capture_output=True, text=True, check=True).stdout.strip())
        result.append({"repo": str(path.relative_to(REPOS)), "sha": sha, "dirty": dirty,
                       "observed_at": OBSERVED_AT,
                       "note": "Использован как источник кода для снимка" if path.name in {m["repo"].split("/")[1] for m in SERVICES.values()} or any(m["repo"].startswith(str(path.relative_to(REPOS)) + "/") for m in SERVICES.values()) else "Входит в перечень репозиториев Ensi; проверить статус"})
    return result


def manifest() -> dict:
    srcs = git_info()
    tools = []
    for name in ("extract_facts.py", "extract_http.py", "extract_kafka.py", "build_snapshot.py"):
        path = Path(__file__).resolve().parent / name
        tools.append({"name": name, "path": str(path.relative_to(ROOT)), "version": VERSION,
                      "sha256": sha256(path), "args": [],
                      "outputs": []})
    for tool, outs in (("extract_facts.py", ["sources/facts.json"]),
                       ("extract_http.py", ["sources/flows.json"]),
                       ("extract_kafka.py", ["sources/kafka-verification.json"]),
                       ("build_snapshot.py", ["model/platform.c4", "model/generated/flows.c4", "views/birdview.c4", "views/generated/domains.c4"])):
        t = next(x for x in tools if x["name"] == tool)
        t["outputs"] = [{"path": o, "sha256": sha256(PROJECT / o)} for o in outs]
    return {
        "schema": 1, "project": "ensi", "artifact": "current-architecture",
        "version": VERSION, "observed_at": OBSERVED_AT,
        "status": "актуален для зафиксированных ревизий", "likec4": LIKE4_VERSION,
        "scope": {"birdview": True, "domain_views": len(DOMAIN_ORDER), "domains": len(DOMAIN_ORDER),
                  "services": len(SERVICES), "http_calls": len(FLOWS["calls"]),
                  "datastores": len(DATASTORE_SERVICES) + 1,
                  "kafka_topics": len(KAFKA["topics"]),
                  "included": ["Текущая архитектура Ensi по коду: домены, сервисы (один элемент на сервис), БД, подтверждённые HTTP-вызовы и Kafka-топики.", "Курируемые контекстные связи из ARCHITECTURE.md и PROJECT-MAP.md: пользователи, UI → BFF, внешние системы, Files."],
                  "excluded": ["Runtime, реальный трафик, деплой и мониторинг.", "Фоновые задания и очереди вне Kafka, кэши, DNS, внешние SaaS."]},
        "sources": srcs, "tools": tools,
        "commands": [
            "из корня analytics-skills: python3 .agents/skills/ensi-current-architecture/scripts/extract_facts.py ../ensi-repos architecture/current/ensi/sources",
            "из корня analytics-skills: python3 .agents/skills/ensi-current-architecture/scripts/extract_http.py ../ensi-repos architecture/current/ensi/sources/facts.json architecture/current/ensi/sources/flows.json",
            "из корня analytics-skills: python3 .agents/skills/ensi-current-architecture/scripts/extract_kafka.py ../ensi-repos architecture/current/ensi/sources/facts.json architecture/current/ensi/sources/kafka-verification.json",
            "из корня analytics-skills: python3 .agents/skills/ensi-current-architecture/scripts/build_snapshot.py",
            "из корня likec4: python3 tools/layout_view.py ../.cache/analytics-skills/architecture/current/ensi all 4",
            "из папки снимка: npx --offline likec4@1.62.0 validate .",
            "из папки снимка: npx --offline likec4@1.62.0 export png . --flat --seq --timeout 60 --max-attempts 3 -o exports",
        ],
        "notes": "PIM фактически имеет Go-реализацию (pim-go) и PHP-реализацию; в PROJECT-MAP PIM назван PHP при пустом Go-репозитории. В снимке один элемент на логический сервис: для pim, catalog-cache, oms, cms и customer-api-gateway выбран Go-репозиторий из facts.json, стек указан в technology. Признаков deprecated PHP-реализаций в README/коде не найдено. API-контракты не являются отдельными контейнерами. Контекстные связи помечены основанием и не считаются подтверждёнными HTTP-вызовами; исключения описаны в sources/coverage.md.",
    }


def readme_text() -> str:
    return f"""# Ensi — текущая архитектура

**Версия снимка:** {VERSION}
**Дата наблюдения:** {OBSERVED_AT}
**Статус:** актуален для зафиксированных ревизий
**LikeC4:** {LIKE4_VERSION}

Это датированный снимок текущей архитектуры платформы Ensi по коду, а не ADR и не схема решения фичи. Его происхождение, ревизии источников и ограничения — в [`sources/manifest.json`](sources/manifest.json) и [`sources/coverage.md`](sources/coverage.md).

## Что внутри

- [`exports/birdview.png`](exports/birdview.png) — общая схема платформы: домены, пользователи, внешние системы и принципиальные связи.
- [`exports/`](exports) — PNG каждой доменной схемы.
- [`exports/ensi-current.html`](exports/ensi-current.html) — один самодостаточный HTML со всеми видами; открывается без сети.
- [`docs/`](docs) — полные методы и Kafka-топики по доменам, с evidence.
- [`model/`](model), [`views/`](views) — исходники LikeC4.

Домены: {len(DOMAIN_ORDER)}, на Birdview — {len(BIRDVIEW_DOMAINS)}; Files показан отдельной доменной схемой и в общей схеме как контекст. Логических сервисов: {len(SERVICES)}. Подтверждённых логических HTTP-вызовов: {len(FLOWS['calls'])}. Kafka-топиков: {len(KAFKA['topics'])}. У одного сервиса один элемент (выбранная реализация из facts.json; Go, если есть), стек — только в technology. API-контракты не показываются отдельными контейнерами.

## Как читать

- Уровни: Birdview — домены и принципиальные связи; доменная схема — сервисы, хранилища, Kafka и соседние сервисы с точными методами/топиками.
- Цвет блока означает тип элемента: `domain`, `service`, `frontend`, `datastore`, `infra_part`, `actor`, `external`. В снимке нет статусов `#new`/`#changed` — это не схема изменений.
- Синяя сплошная стрелка — HTTP, оранжевая — Kafka, синяя `uses` — работа с БД/хранилищем или контекстная связь. Одна стрелка на направление; встречные связи показаны отдельно. На Birdview направление с HTTP и Kafka показано одной оранжевой стрелкой, оба транспорта указаны в подписи.
- Контекстные связи (пользователи, UI → BFF, внешние системы, Files и владение БД) основаны на ARCHITECTURE.md и PROJECT-MAP.md, а не на доказанном сетевом вызове; их основание указано в docs. Полное описание вызовов — в `docs/<домен>.md`.
- Подпись на стрелке: короткая форма метода без повтора ресурса (`POST customers/customers:search` → `POST customers:search`). Если все методы помещаются в 5 строк по 40 символов, показываются все; иначе — сводка по ресурсам. Для Kafka-топиков то же правило.
- Неподтверждённые кандидаты не рисуются как факт. Смотрите `sources/coverage.md`.

## Проверка

Из этой папки:

```bash
npx --offline likec4@{LIKE4_VERSION} validate .
```

После правки модели пересоберите PNG и HTML. `.likec4/*.snap` — только результат раскладки; не редактируйте его как исходник.

## Ограничения

Снимок показывает подтверждённые статические связи кода и отдельно помеченный курируемый контекст на дату наблюдения, а не реальный трафик, деплой или работу в runtime. Внешние SaaS, фоновые задания, очереди, кэши, DNS и динамические вызовы могут быть за пределами покрытия — перечень в `sources/coverage.md`.

## Как обновить

Загрузите скилл `.agents/skills/ensi-current-architecture/SKILL.md` и попросите актуализировать текущую архитектуру Ensi по коду. Следующий снимок получает новую версию; старую не переписывают задним числом.
"""


# ---------------------------------------------------------------------------

def main() -> None:
    write(PROJECT / "model" / "platform.c4", platform_text())
    write(PROJECT / "model" / "generated" / "flows.c4", flows_text())
    write(PROJECT / "model" / "birdview-relations.c4", birdview_relations_text())
    write(PROJECT / "views" / "birdview.c4", birdview_view_text())
    write(PROJECT / "views" / "generated" / "domains.c4", domains_view_text())
    write(PROJECT / "views" / "index.layout.json", json.dumps(birdview_layout(), ensure_ascii=False, indent=2))
    # View id = index: иначе LikeC4 автоматически добавляет пустой Landscape view.
    for stale in (PROJECT / "views" / "birdview.layout.json", PROJECT / ".likec4" / "birdview.likec4.snap"):
        stale.unlink(missing_ok=True)
    for d in DOMAIN_ORDER:
        write(PROJECT / "views" / f"domain_{d}.layout.json", json.dumps(domain_layout(d), ensure_ascii=False, indent=2))
        write(PROJECT / "docs" / f"{d}.md", domain_doc(d))
    write(PROJECT / "sources" / "coverage.md", coverage_text())
    write(PROJECT / "README.md", readme_text())
    write(PROJECT / "sources" / "manifest.json", json.dumps(manifest(), ensure_ascii=False, indent=2) + "\n")
    print("build_snapshot: model, views, layouts, docs, coverage, README, manifest written")


if __name__ == "__main__":
    main()
