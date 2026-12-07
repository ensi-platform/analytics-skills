# Интеграция с тестовым стендом QA Space

Скрипт работает от отдельной учётной записи с ролью «ИИагент». Администратор выдаёт ей доступ к существующим проектам в настройках участников. Проект, созданный агентом, автоматически доступен агенту и администратору. Все действия выполняются по запросу пользователя; для загрузки конкретная версия документа должна быть согласована и иметь статус «Согласован». Не загружайте устаревшие документы или документы на согласовании.

Учётные данные хранятся локально в исключённом из Git файле `.credentials.json` с правами 600 или задаются в окружении `QA_SPACE_EMAIL` и `QA_SPACE_PASSWORD`; адрес стенда по умолчанию — `https://198.105.125.232:8443`. Секреты не помещайте в репозиторий и переписку. Для другого адреса задайте `QA_SPACE_URL` с HTTPS.

```sh
python3 integrations/qa-space/agent.py projects
python3 integrations/qa-space/agent.py create-project 'Название проекта'
python3 integrations/qa-space/agent.py features PROJECT_ID
python3 integrations/qa-space/agent.py create-feature PROJECT_ID 'Название фичи'
python3 integrations/qa-space/agent.py upload PROJECT_ID analytics 'features/slug/analytical documents/01-BRD.md' --feature-id FEATURE_ID
python3 integrations/qa-space/agent.py upload PROJECT_ID qa 'features/slug/testing documents/Functional TC.md' --feature-id FEATURE_ID
```

Без `--feature-id` файл прикрепляется к проекту. Импорт добавляет файлы в документацию проекта или фичи; он не создаёт отдельные тест-кейсы и чек-листы из содержимого файла. Повторная загрузка файла с тем же именем в тот же раздел отклоняется. Файлы до 1 МБ, не более 10 в каждом разделе.

После согласования каждого нового QA-документа или версии предложи импорт по [инструкции QA](../../roles/qa.md). Отправка требует отдельного согласия пользователя и проверенного полного комплекта.

Для каждого файла получи свежий список `GET /api/agent/documents?project_id=<id>&feature_id=<id>`. Если старого файла нет, загрузи новый; если есть — сверь файл и версию, архивируй и проверь результат, затем загрузи и проверь новую версию. Архивируй через `POST /api/agent/documents/archive`: передай `project_id`, `feature_id`, `category`, `action: "archive"`, `index` и точный объект `document` из списка. Используй сессию ИИ-агента и заголовки `Origin`, `Content-Type: application/json`, `X-QA-Request: workspace`. API доступен, хотя в `agent.py` нет команд списка и архива; подробности — в [инструкции по архиву](/Users/polinabolsakova/Work/qa-platform/docs/document-archive.md). При конфликте обнови список; при ошибке остановись и сообщи состояние.