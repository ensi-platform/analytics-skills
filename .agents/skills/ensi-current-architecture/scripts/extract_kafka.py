#!/usr/bin/env python3
"""Проверяет Kafka-выводы прототипа по коду и сохраняет доказательства.

python3 extract_kafka.py <папка клонов> <facts.json> <kafka-verification.json>

Кандидаты берутся из facts.json. Кандидат становится подтверждённой стороной
только при наличии доказательства в коде:

* Go: семантически найденные Produce(...) и registry.Register(...) с
  разрешёнными импортами и константами;
* PHP: message/action с ключом топика либо процессор в
  config/kafka-consumer.php и существующий класс обработчика.

Публикация или подписка, известная только из config/kafka.* и не имеющая
вызова в коде, в подтверждённый результат не попадает: она остаётся в dropped.
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import re
from collections import defaultdict
from pathlib import Path


def without_comments(text: str) -> str:
    text = re.sub(r"/\*.*?\*/", lambda m: re.sub(r"[^\n]", " ", m.group(0)), text, flags=re.S)
    text = re.sub(r"(?m)^\s*(?://|#).*$", "", text)
    return text


def topic_map(repo: Path, stack: str) -> dict[str, str]:
    if stack == "go":
        path = repo / "config" / "kafka.go"
        if not path.exists():
            return {}
        text = path.read_text(encoding="utf8", errors="ignore")
        return dict(re.findall(r'"([\w-]+)":\s*contour \+ "\.([\w.-]+)"', text))
    path = repo / "config" / "kafka.php"
    if not path.exists():
        return {}
    text = without_comments(path.read_text(encoding="utf8", errors="ignore"))
    return dict(re.findall(r"'([\w-]+)'\s*=>\s*\$contour\s*\.\s*'\.([\w.-]+)'", text))


def get_imports(text: str) -> dict[str, str]:
    result = {}
    for match in re.finditer(r'(?:^|\n)\s*(?:import\s*)?(?:(\w+)\s+)?"([^"]+)"', text):
        alias, path = match.group(1), match.group(2)
        result[alias or path.rstrip("/").split("/")[-1]] = path
    return result


def import_dir(repo: Path, import_path: str) -> Path | None:
    parts = import_path.split("/")
    for index in range(len(parts)):
        candidate = repo.joinpath(*parts[index:])
        if candidate.is_dir():
            return candidate
    return None


def const_values(repo: Path, pkgdir: Path | None, name: str):
    values = []
    if not pkgdir or not pkgdir.exists():
        return values
    for path in sorted(pkgdir.glob("*.go")):
        if path.name.endswith("_test.go"):
            continue
        text = path.read_text(encoding="utf8", errors="ignore")
        for line_no, line in enumerate(text.splitlines(), 1):
            match = re.match(
                r'\s*(?:const\s+|var\s+)?' + re.escape(name) + r'\s*(?:string\s*)?=\s*"([^"]+)"', line
            )
            if match:
                values.append((match.group(1), f"{path.relative_to(repo)}:{line_no}"))
    return values


def resolve_go_expr(repo: Path, path: Path, expr: str, line_no: int = 0):
    expr = expr.strip().strip(",")
    if expr.startswith('"') and expr.endswith('"'):
        loc = f"{path.relative_to(repo)}:{line_no}" if line_no else str(path.relative_to(repo))
        return [(expr[1:-1], loc)]
    if expr.startswith("&"):
        expr = expr[1:]
    if "." in expr:
        alias, name = expr.rsplit(".", 1)
        imports = get_imports(path.read_text(encoding="utf8", errors="ignore"))
        import_path = imports.get(alias)
        pkgdir = import_dir(repo, import_path) if import_path else None
        return const_values(repo, pkgdir, name)
    return const_values(repo, path.parent, expr)


def go_code_evidence(repo: Path):
    publishers = defaultdict(list)
    consumers = defaultdict(list)
    for path in sorted(repo.rglob("*.go")):
        if any(part in {"vendor", ".git"} for part in path.parts) or path.name.endswith("_test.go"):
            continue
        text = path.read_text(encoding="utf8", errors="ignore")
        for line_no, line in enumerate(text.splitlines(), 1):
            for match in re.finditer(r'\.Produce(?:Batch)?\(\s*[^,]+,\s*([A-Za-z_][\w.]*|"[^"]+")', line):
                for topic, evidence in resolve_go_expr(repo, path, match.group(1), line_no):
                    publishers[topic].append(f"{path.relative_to(repo)}:{line_no}")
                    if evidence not in (f"{path.relative_to(repo)}:{line_no}", str(path.relative_to(repo))):
                        publishers[topic].append(evidence)
            if ".Register(" in line and ("kafka" in str(path).lower() or "registry" in line.lower()):
                match = re.search(r"\.Register\(\s*([A-Za-z_][\w.]*)", line)
                if match:
                    for topic, evidence in resolve_go_expr(repo, path, match.group(1), line_no):
                        consumers[topic].append(f"{path.relative_to(repo)}:{line_no}")
                        if evidence not in (f"{path.relative_to(repo)}:{line_no}", str(path.relative_to(repo))):
                            consumers[topic].append(evidence)
    return publishers, consumers


def php_class_evidence(repo: Path, short_class: str):
    """Возвращает путь:строку класса-обработчика в app, если он есть."""
    rx = re.compile(r"\b(?:class|interface|trait|enum)\s+" + re.escape(short_class) + r"\b")
    for path in sorted((repo / "app").rglob("*.php")):
        text = path.read_text(encoding="utf8", errors="ignore")
        match = rx.search(text)
        if match:
            line_no = text[: match.start()].count("\n") + 1
            return f"{path.relative_to(repo)}:{line_no}"
    return None


def php_consumer_config(repo: Path):
    path = repo / "config" / "kafka-consumer.php"
    if not path.exists():
        return []
    raw = path.read_text(encoding="utf8", errors="ignore")
    text = without_comments(raw)
    rows = []
    # внутри одного элемента processors: topic раньше class; жадность ограничиваем
    # ближайшим class, поэтому пустые/закомментированные блоки не дают пары.
    rx = re.compile(r"'topic'\s*=>\s*'([\w-]+)'.*?'class'\s*=>\s*([\w\\]+)::class", re.S)
    for match in rx.finditer(text):
        key = match.group(1)
        short = match.group(2).rsplit("\\", 1)[-1]
        # номер строки в исходном файле, а не в text с вырезанными комментариями
        raw_pos = raw.find(match.group(0))
        if raw_pos < 0:
            raw_pos = 0
        config_line = raw[:raw_pos].count("\n") + 1
        rows.append((key, short, f"config/kafka-consumer.php:{config_line}"))
    return rows


def php_code_evidence(repo: Path, topic_keys: dict[str, str]):
    publishers = defaultdict(list)
    consumers = defaultdict(list)
    key_by_topic = {topic: key for key, topic in topic_keys.items()}

    for path in sorted((repo / "app").rglob("*.php")):
        if "Tests" in path.parts or path.name.endswith("Test.php"):
            continue
        text = path.read_text(encoding="utf8", errors="ignore")
        lines = text.splitlines()
        for line_no, line in enumerate(lines, 1):
            for key, topic in topic_keys.items():
                if not re.search(r"['\"]" + re.escape(key) + r"['\"]", line):
                    continue
                context = " ".join(lines[max(0, line_no - 5):line_no]).lower()
                if any(token in context for token in ("message", "topickey", "kafka", "send", "produce")):
                    publishers[topic].append(f"{path.relative_to(repo)}:{line_no}")

    for key, short_class, config_evidence in php_consumer_config(repo):
        if key not in topic_keys:
            continue
        topic = topic_keys[key]
        class_evidence = php_class_evidence(repo, short_class)
        if class_evidence:
            consumers[topic].append(config_evidence)
            consumers[topic].append(class_evidence)
    return publishers, consumers


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("repos", type=Path)
    parser.add_argument("facts", type=Path)
    parser.add_argument("out", type=Path)
    args = parser.parse_args()

    facts = json.loads(args.facts.read_text(encoding="utf8"))
    repos, services = args.repos, facts["services"]
    cache = {}

    for name, meta in services.items():
        repo = repos / meta["repo"]
        stack = meta["stack"]
        keys = topic_map(repo, stack)
        if stack == "go":
            key_pubs, key_cons = go_code_evidence(repo)
            # Go-код использует короткие ключи из config/kafka.go (topics).
            pubs = {keys.get(key, key): list(evidence) for key, evidence in key_pubs.items()}
            cons = {keys.get(key, key): list(evidence) for key, evidence in key_cons.items()}
        else:
            pubs, cons = php_code_evidence(repo, keys)
        cache[name] = {"publishers": pubs, "consumers": cons}

    dropped = []
    topics = []
    for candidate in facts["kafka"]:
        topic = candidate["topic"]
        publishers, consumers = [], []
        for name in candidate.get("publishers", []):
            evidence = cache.get(name, {}).get("publishers", {}).get(topic, [])
            if evidence:
                publishers.append({"service": name, "evidence": sorted(set(evidence))})
            else:
                dropped.append({"service": name, "role": "publisher", "topic": topic,
                                "reason": "config-only: нет вызова publish в коде"})
        for name in candidate.get("consumers", []):
            evidence = cache.get(name, {}).get("consumers", {}).get(topic, [])
            if evidence:
                consumers.append({"service": name, "evidence": sorted(set(evidence))})
            else:
                dropped.append({"service": name, "role": "consumer", "topic": topic,
                                "reason": "config-only: нет процессора/регистрации в коде"})
        if publishers or consumers:
            topics.append({"topic": topic, "publishers": publishers, "consumers": consumers})

    result = {
        "generated_at": dt.datetime.now(dt.timezone.utc).isoformat(),
        "method": "Кандидаты из facts.json проверены по коду: Go Produce/Register и PHP message/action + config/kafka-consumer.php с существующим классом обработчика. config-only отброшен.",
        "topics": topics,
        "dropped": dropped,
        "topics_without_consumer": sorted(t["topic"] for t in topics if not t["consumers"]),
        "topics_without_publisher": sorted(t["topic"] for t in topics if not t["publishers"]),
        "confirmed_publisher_sides": sum(len(t["publishers"]) for t in topics),
        "confirmed_consumer_sides": sum(len(t["consumers"]) for t in topics),
    }
    args.out.write_text(json.dumps(result, ensure_ascii=False, indent=1) + "\n", encoding="utf8")
    print(f"topics={len(topics)} publisher_sides={result['confirmed_publisher_sides']} "
          f"consumer_sides={result['confirmed_consumer_sides']} dropped={len(dropped)}")
    for gap_type in ("topics_without_consumer", "topics_without_publisher"):
        print(gap_type, len(result[gap_type]))
        for topic in result[gap_type]:
            print(" ", topic)


if __name__ == "__main__":
    main()
