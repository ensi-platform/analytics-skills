{
  "schema": 1,
  "project": "ensi",
  "artifact": "current-architecture",
  "version": "{{VERSION}}",
  "observed_at": "{{YYYY-MM-DD}}",
  "status": "{{актуален для зафиксированных ревизий | частичен | устарел}}",
  "likec4": "{{LIKE4_VERSION}}",
  "scope": {
    "birdview": true,
    "domain_views": {{DOMAIN_VIEWS}},
    "domains": {{DOMAINS}},
    "services": {{SERVICES}},
    "http_calls": {{HTTP_CALLS}},
    "kafka_topics": {{KAFKA_TOPICS}},
    "included": [
      "{{какой контур и какие связи входят}}"
    ],
    "excluded": [
      "{{что не проверялось: runtime, фоновые задания, очереди, кэши, DNS, внешние SaaS и т. п.}}"
    ]
  },
  "sources": [
    {
      "repo": "{{group/repo}}",
      "sha": "{{full 40-char SHA | null}}",
      "dirty": {{DIRTY_TRUE_OR_FALSE}},
      "observed_at": "{{YYYY-MM-DD}}",
      "note": "{{необязательно: почему нет SHA или что не покрыто}}"
    }
  ],
  "tools": [
    {
      "name": "{{имя адаптера}}",
      "path": "{{путь к адаптеру}}",
      "version": "{{версия}}",
      "sha256": "{{sha256 файла адаптера}}",
      "args": ["{{аргумент}}"],
      "outputs": [
        {
          "path": "sources/facts.json",
          "sha256": "{{sha256 выхода}}"
        }
      ]
    }
  ],
  "commands": [
    "{{точная команда из корня analytics-skills}}"
  ],
  "notes": "{{существенные расхождения с PROJECT-MAP и прошлой версией}}"
}
