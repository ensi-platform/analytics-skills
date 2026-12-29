#!/usr/bin/env python3
"""Собирает точные вызовы методов между сервисами Ensi из локальных клонов.

python3 tools/ensi_flows.py <папка клонов> <facts.json> <файл результата>

Имя метода в коде клиента сопоставляется с operationId в OpenAPI сервиса, откуда
берутся HTTP-метод и путь. Учитывается только код приложения, без тестов.
"""
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

import yaml

CLIENTS = {
    "pim": "pim-client", "offers": "offers-client", "catalog-cache": "catalog-cache-client", "feed": "feed-client",
    "oms": "oms-client", "baskets": "baskets-client", "packing": "packing-client", "logistic": "logistic-client",
    "customers": "customers-client", "customer-auth": "customer-auth-client", "crm": "crm-client", "cms": "cms-client",
    "marketing": "marketing-client", "reviews": "reviews-client", "communication": "communication-manager-client",
    "internal-messenger": "internal-messenger-client", "bu": "bu-client", "admin-auth": "admin-auth-client",
    "seller-auth": "seller-auth-client", "action-audit": "action-audit-client",
}
FACADES = {"Pim": "pim", "Offers": "offers", "CatalogCache": "catalog-cache", "Feed": "feed", "Oms": "oms", "Baskets": "baskets",
           "Logistic": "logistic", "Customers": "customers", "CustomerAuth": "customer-auth", "Crm": "crm", "Cms": "cms",
           "Marketing": "marketing", "Reviews": "reviews", "Communication": "communication", "CommunicationManager": "communication",
           "Bu": "bu", "AdminAuth": "admin-auth", "SellerAuth": "seller-auth", "ActionAudit": "action-audit"}
SKIP = {"vendor", "node_modules", "tests", "Tests", "OpenApiGenerated", "clients"}
HTTP_METHODS = {"get", "post", "put", "patch", "delete"}


def camel(name):
    return "".join(part.capitalize() for part in name.split("-"))


def load_operations(repos, services):
    """OpenAPI is the receiver-side contract; keep the file and line of each operationId.

    Контракт берётся из выбранного репозитория: у Go-реализации он лежит в
    resources/openapi/index.yaml, у PHP — в public/api-docs/v1/index.yaml.
    """
    operations = {}
    for service, meta in services.items():
        repo_rel = meta.get("repo")
        if not repo_rel:
            continue
        repo_path = repos / repo_rel
        if meta.get("stack") == "go":
            index = repo_path / "resources" / "openapi" / "index.yaml"
        else:
            index = repo_path / "public" / "api-docs" / "v1" / "index.yaml"
        ops = {}
        if index.exists():
            base = index.parent
            root = yaml.safe_load(index.read_text(encoding="utf8"))
            prefix = (root.get("servers") or [{}])[0].get("url", "/api/v1")
            for path, ref in (root.get("paths") or {}).items():
                item = ref
                source = index
                if "$ref" in ref:
                    file_part, _, pointer = ref["$ref"].partition("#/")
                    source = base / file_part
                    item = yaml.safe_load(source.read_text(encoding="utf8")).get(pointer, {})
                for verb, operation in item.items():
                    if verb in HTTP_METHODS and isinstance(operation, dict) and operation.get("operationId"):
                        op_id = operation["operationId"]
                        line_no = next((i for i, line in enumerate(source.read_text(encoding="utf8").splitlines(), 1)
                                        if "operationId:" in line and line.split("operationId:", 1)[1].strip().strip("'\"") == op_id), None)
                        ev = str(source.relative_to(repo_path)) + (f":{line_no}" if line_no else "")
                        ops[op_id.lower()] = {
                            "http": f"{verb.upper()} {prefix.rstrip('/')}{path}",
                            "summary": operation.get("summary") or operation.get("description") or "",
                            "operation": op_id,
                            "receiver_evidence": [ev],
                        }
        operations[service] = ops
    return operations


def source_files(repo, suffix):
    root = repo / "app"
    if not root.exists():
        return
    for path in root.rglob(f"*{suffix}"):
        if not SKIP & set(path.relative_to(repo).parts) and not path.name.endswith("_test.go"):
            yield path


def php_calls(repo, operations):
    found = defaultdict(set)
    namespaces = {f"Ensi\\{camel(client)}\\Api\\": service for service, client in CLIENTS.items()}
    for path in source_files(repo, ".php"):
        text = path.read_text(encoding="utf8", errors="ignore")
        classes = {}
        for full, alias in re.findall(r"^use\s+(Ensi\\\w+\\Api\\\w+)(?:\s+as\s+(\w+))?;", text, re.M):
            for namespace, service in namespaces.items():
                if full.startswith(namespace):
                    classes[alias or full.rsplit("\\", 1)[1]] = service
        for local, service in classes.items():
            variables = set(re.findall(rf"\b{local}\s+\$(\w+)", text))
            variables |= set(re.findall(rf"\$(\w+)\s*=\s*(?:resolve|app)\({local}::class\)", text))
            methods = re.findall(rf"\b{local}::class\)->(\w+)\(", text)
            for var in variables:
                methods += re.findall(rf"\$(?:this->)?{var}->(\w+)\(", text)
            for method in methods:
                key = re.sub(r"(WithHttpInfo)?(Async)?$", "", method).lower()
                if key in operations[service]:
                    found[service].add((key, str(path.relative_to(repo))))
    return found


def go_calls(repo, operations):
    found = defaultdict(set)
    imports = {f"clients/{client}-go": service for service, client in CLIENTS.items()}
    for path in source_files(repo, ".go"):
        text = path.read_text(encoding="utf8", errors="ignore")
        services = {service for marker, service in imports.items() if marker in text}
        services |= {FACADES[n] for n in re.findall(r"facades\.(\w+)\(\)", text) if n in FACADES}
        for method in re.findall(r"\.([A-Z]\w+)\(", text):
            key = re.sub(r"Execute$", "", method).lower()
            for service in services:
                if key in operations[service]:
                    found[service].add((key, str(path.relative_to(repo))))
    return found


def main():
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    repos, facts_path, out = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
    facts = json.loads(facts_path.read_text(encoding="utf8"))
    operations = load_operations(repos, facts["services"])
    result = {"operations_count": {k: len(v) for k, v in operations.items()}, "calls": []}
    for caller, meta in facts["services"].items():
        if not meta.get("repo"):
            continue
        repo = repos / meta["repo"]
        calls = go_calls(repo, operations) if meta["stack"] == "go" else php_calls(repo, operations)
        legacy = {}
        if meta["stack"] == "go":
            php_repo = repos / meta["repo"].removesuffix("-go")
            if (php_repo / "composer.json").exists():
                legacy = php_calls(php_repo, operations)
        for callee in set(calls) | set(legacy):
            if callee == caller:
                continue
            by_operation = defaultdict(list)
            for key, file in calls.get(callee, ()):
                by_operation[key].append(file)
            not_ported = defaultdict(list)
            for key, file in legacy.get(callee, ()):
                if key not in by_operation:
                    not_ported[key].append(file)
            for key, files, flag in [(k, v, False) for k, v in by_operation.items()] + [(k, v, True) for k, v in not_ported.items()]:
                op = operations[callee][key]
                result["calls"].append({"from": caller, "to": callee, "http": op["http"], "operation": op["operation"],
                                        "summary": op["summary"], "not_ported": flag, "evidence": sorted(files)[:3],
                                        "receiver_repo": facts["services"][callee]["repo"], "receiver_evidence": op["receiver_evidence"]})
    result["calls"].sort(key=lambda c: (c["from"], c["to"], c["http"]))
    out.write_text(json.dumps(result, ensure_ascii=False, indent=1), encoding="utf8")


if __name__ == "__main__":
    main()
