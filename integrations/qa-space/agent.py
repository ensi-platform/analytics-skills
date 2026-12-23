#!/usr/bin/env python3
"""Клиент QA Space для согласованных документов и тест-кейсов."""
import argparse
import base64
import http.cookiejar
import json
import os
from pathlib import Path
import re
import sys
import urllib.error
import urllib.parse
import urllib.request

ORIGIN = os.environ.get('QA_SPACE_URL', 'https://198.105.125.232:8443').rstrip('/')


def approved_version(raw):
    try:
        text = raw.decode('utf-8-sig')
    except UnicodeDecodeError:
        raise RuntimeError('Документ должен быть в UTF-8') from None
    header = re.split(r'^##\s+\d+\.', text, maxsplit=1, flags=re.M)[0]
    statuses = re.findall(r'^\*\*Статус:?\*\*:?([^\n]*)$', header, re.M | re.I)
    if [v.strip().casefold() for v in statuses] != ['согласован']:
        raise RuntimeError('Документ не имеет статуса «Согласован»')
    versions = re.findall(r'^\*\*Версия:?\*\*:?([^\n]*)$', header, re.M | re.I)
    if len(versions) != 1 or not re.fullmatch(r'[0-9]{1,9}(?:\.[0-9]{1,9}){1,3}', versions[0].strip()):
        raise RuntimeError('Проверьте версию в шапке документа')
    return versions[0].strip()


def build_upload(args):
    if args.cases and (args.category != 'qa' or not args.feature_id or
                       args.file.name not in ('Functional TC.md', 'Integration TC.md', 'API TC.md')):
        raise RuntimeError('--cases требует категорию qa, --feature-id и файл Functional, Integration или API TC.md')
    if args.file.suffix.lower() != '.md' or not 0 < args.file.stat().st_size <= 1024 * 1024:
        raise RuntimeError('Ожидается непустой Markdown-документ до 1 МБ')
    raw = args.file.read_bytes()
    approved_version(raw)
    payload = dict(project_id=args.project_id, feature_id=args.feature_id, category=args.category,
                   filename=args.file.name, content_base64=base64.b64encode(raw).decode())
    path = '/api/agent/documents'
    if args.cases or args.replace is not None or args.dry_run:
        path += '/import'
        payload.update(cases=args.cases, replace=args.replace, dry_run=args.dry_run)
    return path, payload


def documents(request, args):
    query = {'project_id': args.project_id}
    if args.feature_id:
        query['feature_id'] = args.feature_id
    return request('GET', '/api/agent/documents?' + urllib.parse.urlencode(query))


def remote_version(request, file):
    if not str(file.get('name', '')).lower().endswith('.md'):
        return None
    data = file.get('data', '')
    if not isinstance(data, str):
        return None
    if re.fullmatch(r'/api/attachments/[a-f0-9]{64}', data):
        data = request('GET', data + '?format=data-url')['data']
    if not data.startswith('data:') or ';base64,' not in data:
        return None
    try:
        return approved_version(base64.b64decode(data.split(',', 1)[1], validate=True))
    except (RuntimeError, ValueError):
        return None


def list_documents(request, args):
    result = {}
    for section, rows in documents(request, args).items():
        result[section] = []
        for row in rows:
            file = row['document'].get('file') or {}
            result[section].append(dict(filename=file.get('name'), version=remote_version(request, file),
                                        category=row.get('category', section), archive_id=row.get('id')))
    return result


def archive(request, args):
    def matching(listing):
        return [row for row in listing[args.category]
                if (row['document'].get('file') or {}).get('name') == args.filename]

    matches = matching(documents(request, args))
    if len(matches) != 1:
        raise RuntimeError('Нужен ровно один активный файл с указанным именем')
    row = matches[0]
    if remote_version(request, row['document']['file']) != args.version:
        raise RuntimeError('Версия активного файла не подтверждена')
    payload = dict(project_id=args.project_id, feature_id=args.feature_id, category=args.category,
                   action='archive', index=row['index'], document=row['document'])
    try:
        result = request('POST', '/api/agent/documents/archive', payload)
    except RuntimeError as error:
        count = len(matching(documents(request, args)))
        raise RuntimeError(f'{error}. Активных файлов с этим именем после сверки: {count}') from None
    updated = documents(request, args)
    if matching(updated) or not any(item.get('id') == result['archive_id']
                                   and item.get('category') == args.category
                                   and item.get('document') == row['document'] for item in updated['archive']):
        raise RuntimeError('Архив не подтверждён. Сверьте список документов перед повтором')
    return dict(filename=args.filename, version=args.version, archive_id=result['archive_id'])


def main():
    p=argparse.ArgumentParser(description='QA Space: проекты, фичи и согласованные документы')
    sub=p.add_subparsers(dest='command',required=True)
    sub.add_parser('projects')
    x=sub.add_parser('create-project'); x.add_argument('name'); x.add_argument('--description',default='')
    x=sub.add_parser('features'); x.add_argument('project_id')
    x=sub.add_parser('create-feature'); x.add_argument('project_id'); x.add_argument('name'); x.add_argument('--description',default='')
    x=sub.add_parser('documents',help='Активные файлы и архив')
    x.add_argument('project_id')
    x.add_argument('--feature-id')
    x=sub.add_parser('archive',help='Убрать конкретную версию файла в архив без замены')
    x.add_argument('project_id')
    x.add_argument('category',choices=['analytics','qa'])
    x.add_argument('filename')
    x.add_argument('--version',required=True)
    x.add_argument('--feature-id')
    x=sub.add_parser('upload',help='Загрузка документа и импорт строк TC')
    x.add_argument('project_id')
    x.add_argument('category',choices=['analytics','qa'])
    x.add_argument('file',type=Path)
    x.add_argument('--feature-id')
    x.add_argument('--cases',action='store_true',help='Создать недостающие кейсы из таблиц TC')
    x.add_argument('--replace',metavar='VERSION',help='Архивировать только указанную предыдущую версию при замене')
    x.add_argument('--dry-run',action='store_true',help='Показать план на сервере без записи документов и кейсов')
    a=p.parse_args()
    if a.command=='upload':
        path, payload = build_upload(a)
    if urllib.parse.urlsplit(ORIGIN).scheme != 'https': p.error('QA_SPACE_URL должен использовать HTTPS')
    email=os.environ.get('QA_SPACE_EMAIL'); password=os.environ.get('QA_SPACE_PASSWORD')
    if not email and not password:
        credentials = Path(__file__).with_name('.credentials.json')
        if credentials.exists():
            if credentials.stat().st_mode & 0o077: p.error('Закройте доступ к файлу учётных данных для других пользователей (chmod 600)')
            secret = json.loads(credentials.read_text())
            email, password = secret.get('email'), secret.get('password')
    if not email or not password: p.error('Задайте QA_SPACE_EMAIL и QA_SPACE_PASSWORD в окружении')
    opener=urllib.request.build_opener(urllib.request.HTTPCookieProcessor(http.cookiejar.CookieJar()))
    def request(method,path,data=None):
        body=None if data is None else json.dumps(data,ensure_ascii=False).encode()
        req=urllib.request.Request(ORIGIN+path,data=body,method=method,headers={'Origin':ORIGIN,'X-QA-Request':'workspace','Content-Type':'application/json'})
        try:
            with opener.open(req,timeout=30) as resp: return json.load(resp)
        except urllib.error.HTTPError as error:
            try: message=json.load(error).get('error','Ошибка сервера')
            except (ValueError,UnicodeDecodeError): message='Ошибка сервера'
            raise RuntimeError(f'{error.code}: {message}') from None
    request('POST','/api/auth/login',{'email':email,'password':password})
    if a.command=='projects': result=request('GET','/api/agent/projects')
    elif a.command=='create-project': result=request('POST','/api/agent/projects',{'name':a.name,'description':a.description})
    elif a.command=='features': result=request('GET','/api/agent/features?'+urllib.parse.urlencode({'project_id':a.project_id}))
    elif a.command=='create-feature': result=request('POST','/api/agent/features',{'project_id':a.project_id,'name':a.name,'description':a.description})
    elif a.command=='documents':
        result=list_documents(request,a)
    elif a.command=='archive':
        result=archive(request,a)
    else:
        result=request('POST',path,payload)
    print(json.dumps(result,ensure_ascii=False,indent=2))

if __name__=='__main__':
    try: main()
    except (RuntimeError, OSError, urllib.error.URLError) as exc:
        print(str(exc),file=sys.stderr); sys.exit(1)
