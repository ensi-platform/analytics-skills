#!/usr/bin/env python3
"""Собирает КАНДИДАТОВ по сервисам, Kafka и стекам Ensi из локальных клонов.

python3 extract_facts.py <папка клонов> <папка результата>

Кандидаты Kafka из конфигов не являются доказательством: их подтверждает
и дополняет extract_kafka.py по коду. HTTP-вызовы собирает extract_http.py.
"""
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

# Packing и Geo не включены: это заготовки без бизнес-логики, их никто не вызывает
# Сервис -> (домен, варианты репозитория по приоритету, имя клиента)
SERVICES = {
    "pim": ("catalog", ["catalog/pim-go", "catalog/pim"], "pim-client"),
    "offers": ("catalog", ["catalog/offers"], "offers-client"),
    "catalog-cache": ("catalog", ["catalog/catalog-cache-go", "catalog/catalog-cache"], "catalog-cache-client"),
    "feed": ("catalog", ["catalog/feed"], "feed-client"),
    "oms": ("orders", ["orders/oms-go", "orders/oms"], "oms-client"),
    "baskets": ("orders", ["orders/baskets"], "baskets-client"),
    "logistic": ("logistic", ["logistic/logistic"], "logistic-client"),
    "customers": ("customers", ["customers/customers"], "customers-client"),
    "customer-auth": ("customers", ["customers/customer-auth"], "customer-auth-client"),
    "crm": ("customers", ["customers/crm"], "crm-client"),
    "cms": ("cms", ["cms/cms-go", "cms/cms"], "cms-client"),
    "marketing": ("marketing", ["marketing/marketing"], "marketing-client"),
    "reviews": ("reviews", ["reviews/reviews"], "reviews-client"),
    "communication": ("communication", ["communication/communication"], "communication-manager-client"),
    "internal-messenger": ("communication", ["communication/internal-messenger"], "internal-messenger-client"),
    "bu": ("units", ["units/bu"], "bu-client"),
    "admin-auth": ("units", ["units/admin-auth"], "admin-auth-client"),
    "seller-auth": ("units", ["units/seller-auth"], "seller-auth-client"),
    "action-audit": ("units", ["units/action-audit"], "action-audit-client"),
    "customer-api-gateway": ("sales_channels", ["customer-gui/customer-api-gateway-go", "customer-gui/customer-api-gateway"], None),
    "admin-gui-backend": ("backoffice", ["admin-gui/admin-gui-backend"], None),
    "seller-gui-backend": ("backoffice", ["seller-gui/seller-gui-backend"], None),
}
# В конфиге шлюза перечислены топики OMS, но кода, который их обрабатывает, нет
KAFKA_CONFIG_ONLY = {"customer-api-gateway"}


def has_code(path):
    return (path / "composer.json").exists() or (path / "go.mod").exists()


def without_comments(path):
    return re.sub(r"^\s*(//|#).*$", "", path.read_text(encoding="utf8"), flags=re.M)


def kafka_topics(repo, kind):
    """Возвращает (все топики ключ -> имя, ключи читаемых топиков)."""
    if kind == "go":
        config = repo / "config" / "kafka.go"
        if not config.exists():
            return {}, set()
        text = config.read_text(encoding="utf8")
        topics = dict(re.findall(r'"([\w-]+)":\s*contour \+ "\.([\w.-]+)"', text))
        block = re.search(r'"listen":\s*\[\]string\{(.*?)\}', text, re.S)
        return topics, set(re.findall(r'"([\w-]+)"', block.group(1))) if block else set()
    config = repo / "config" / "kafka.php"
    consumer = repo / "config" / "kafka-consumer.php"
    topics = {}
    if config.exists():
        topics = dict(re.findall(r"'([\w-]+)'\s*=>\s*\$contour\s*\.\s*'\.([\w.-]+)'", without_comments(config)))
    consumed = set()
    if consumer.exists():
        consumed = set(re.findall(r"'topic'\s*=>\s*'([\w-]+)'", without_comments(consumer)))
    return topics, consumed


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    repos, out = Path(sys.argv[1]), Path(sys.argv[2])
    out.mkdir(parents=True, exist_ok=True)
    facts = {"services": {}, "kafka": []}
    publishers, consumers = defaultdict(set), defaultdict(set)

    for name, (domain, variants, _) in SERVICES.items():
        repo_name = next((v for v in variants if has_code(repos / v)), None)
        if repo_name is None:
            facts["services"][name] = {"domain": domain, "repo": None}
            continue
        repo = repos / repo_name
        kind = "go" if (repo / "go.mod").exists() else "php"
        facts["services"][name] = {"domain": domain, "repo": repo_name, "stack": kind,
                                   "fallback": repo_name != variants[0]}
        if name in KAFKA_CONFIG_ONLY:
            continue
        topics, consumed = kafka_topics(repo, kind)
        for key, topic in topics.items():
            if ".examples." not in f".{topic}":
                (consumers if key in consumed else publishers)[topic].add(name)

    for topic in sorted(set(publishers) | set(consumers)):
        facts["kafka"].append({"topic": topic, "publishers": sorted(publishers[topic]), "consumers": sorted(consumers[topic])})

    facts["topics_without_consumer"] = [k["topic"] for k in facts["kafka"] if not k["consumers"]]
    facts["topics_without_publisher"] = [k["topic"] for k in facts["kafka"] if not k["publishers"]]
    (out / "facts.json").write_text(json.dumps(facts, ensure_ascii=False, indent=1), encoding="utf8")


if __name__ == "__main__":
    main()
