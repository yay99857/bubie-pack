"""Confere a consistência do repositório antes de publicar. Sai com 1 se algo estiver errado.

- pack/overrides/config/bcc-common.toml tem a mesma versão do manifest (o build o regenera; se divergir do commit,
  o zip sai diferente do que está no git)
- todo fileID do manifest tem o nome do jar em pack/mod-files.json
- nenhum mod do último release sumiu do manifest
- o CHANGELOG e release-notes/<versão>.md têm a versão atual

Uso: python tools/verify_pack.py
"""
import json
import os
import re
import subprocess
import sys

sys.stdout.reconfigure(encoding='utf-8')
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def read(*p):
    return open(os.path.join(ROOT, *p), encoding='utf-8').read()


def git(*a):
    return subprocess.run(['git', *a], cwd=ROOT, capture_output=True, text=True)


manifest = json.loads(read('pack', 'manifest.json'))
names = json.loads(read('pack', 'mod-files.json'))
ver = manifest['version']
errors = []

m = re.search(r'modpackVersion = "([^"]*)"', read('pack', 'overrides', 'config', 'bcc-common.toml'))
if not m or m.group(1) != ver:
    errors.append(f'bcc-common.toml tem modpackVersion {m and m.group(1)}, o manifest tem {ver}')

missing = [f['fileID'] for f in manifest['files'] if str(f['fileID']) not in names]
if missing:
    errors.append(f'fileIDs sem nome em mod-files.json: {missing}')

ids = [f['projectID'] for f in manifest['files']]
if len(ids) != len(set(ids)):
    errors.append('há projectID repetido no manifest')

tags = git('tag', '--sort=-v:refname').stdout.split()
if tags:
    old = git('show', f'{tags[0]}:pack/manifest.json')
    if old.returncode == 0:
        gone = {f['projectID'] for f in json.loads(old.stdout)['files']} - set(ids)
        if gone:
            errors.append(f'mods removidos desde {tags[0]} (projectID): {sorted(gone)}')

if f'## {ver} (' not in read('CHANGELOG.md'):
    errors.append(f'CHANGELOG.md não tem a seção {ver}')
if not os.path.exists(os.path.join(ROOT, 'release-notes', f'{ver}.md')):
    errors.append(f'falta release-notes/{ver}.md')

if errors:
    print('Problemas:')
    for e in errors:
        print(' -', e)
    sys.exit(1)
print(f'ok: {ver}, {len(ids)} mods, nenhum removido desde {tags[0] if tags else "(sem tag)"}.')
