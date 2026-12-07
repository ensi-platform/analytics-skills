#!/usr/bin/env python3
"""QA Space service-agent client; passwords are read only from environment."""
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

def main():
    p=argparse.ArgumentParser(description='QA Space: проекты, фичи и согласованные документы')
    sub=p.add_subparsers(dest='command',required=True)
    sub.add_parser('projects')
    x=sub.add_parser('create-project'); x.add_argument('name'); x.add_argument('--description',default='')
    x=sub.add_parser('features'); x.add_argument('project_id')
    x=sub.add_parser('create-feature'); x.add_argument('project_id'); x.add_argument('name'); x.add_argument('--description',default='')
    x=sub.add_parser('upload'); x.add_argument('project_id'); x.add_argument('category',choices=['analytics','qa']); x.add_argument('file',type=Path); x.add_argument('--feature-id')
    a=p.parse_args()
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
    else:
        raw=a.file.read_bytes()
        if a.file.suffix.lower() != '.md': raise RuntimeError('Поддерживается только согласованный Markdown-документ')
        try: text=raw.decode('utf-8-sig')
        except UnicodeDecodeError: raise RuntimeError('Документ должен быть в UTF-8') from None
        if not re.search(r'^\*\*Статус:?\*\*:?\s*Согласован\s*$',text,re.MULTILINE|re.IGNORECASE): raise RuntimeError('Документ не имеет статуса «Согласован»')
        if not re.search(r'^\*\*Версия:?\*\*:?\s*\S+',text,re.MULTILINE|re.IGNORECASE): raise RuntimeError('В документе не указана версия')
        result=request('POST','/api/agent/documents',{'project_id':a.project_id,'feature_id':a.feature_id,'category':a.category,'filename':a.file.name,'content_base64':base64.b64encode(raw).decode()})
    print(json.dumps(result,ensure_ascii=False,indent=2))

if __name__=='__main__':
    try: main()
    except (RuntimeError, OSError, urllib.error.URLError) as exc:
        print(str(exc),file=sys.stderr); sys.exit(1)
