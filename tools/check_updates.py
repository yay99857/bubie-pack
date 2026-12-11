"""Lista (e com --apply aplica) os mods do manifest que têm arquivo mais novo para NeoForge 1.21.1.

Nunca remove mod: só troca o fileID por um mais novo do mesmo projeto. Por padrão só olha o canal release;
--beta inclui arquivos beta, --only NOME limita a mods cujo título contém NOME (pode repetir).
Os nomes dos jars novos vão para pack/mod-files.json. Fonte: api.cfwidget.com (só arquivos públicos).

Uso: python tools/check_updates.py [--beta] [--apply] [--only NOME]
"""
import argparse
import json
import os
import sys
import time
import urllib.request
from concurrent.futures import ThreadPoolExecutor

sys.stdout.reconfigure(encoding='utf-8')
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MANIFEST = os.path.join(ROOT, 'pack', 'manifest.json')
NAMES = os.path.join(ROOT, 'pack', 'mod-files.json')


def get(pid):
    for n in range(3):
        try:
            req = urllib.request.Request(f'https://api.cfwidget.com/{pid}', headers={'User-Agent': 'bubie-pack-update-check'})
            return json.loads(urllib.request.urlopen(req, timeout=60).read())
        except Exception as e:  # noqa: BLE001
            if n == 2:
                return {'error': str(e)}
            time.sleep(3 * (n + 1))


LOADERS = {'NeoForge', 'Forge', 'Fabric', 'Quilt'}


def newest(d, allowed, current_id):
    # Shaders e resource packs não têm loader: se o arquivo atual não tem, vale qualquer arquivo 1.21.1 sem loader.
    cur = next((x for x in d['files'] if x['id'] == current_id), None)
    agnostic = cur is not None and not LOADERS & set(cur['versions'])
    files = [x for x in d['versions'].get('1.21.1', [])
             if x['type'] in allowed and (not LOADERS & set(x['versions']) if agnostic else 'NeoForge' in x['versions'])]
    return max(files, key=lambda x: x['id']) if files else None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--beta', action='store_true')
    ap.add_argument('--apply', action='store_true')
    ap.add_argument('--only', action='append', default=[])
    args = ap.parse_args()
    allowed = ('release', 'beta') if args.beta else ('release',)
    manifest = json.load(open(MANIFEST, encoding='utf-8'))
    names = json.load(open(NAMES, encoding='utf-8'))

    with ThreadPoolExecutor(6) as pool:
        infos = list(pool.map(lambda f: get(f['projectID']), manifest['files']))

    updates, errors = [], []
    for f, d in zip(manifest['files'], infos):
        if 'error' in d:
            errors.append((f['projectID'], d['error']))
            continue
        if args.only and not any(o.lower() in d['title'].lower() for o in args.only):
            continue
        new = newest(d, allowed, f['fileID'])
        if new and new['id'] > f['fileID']:
            updates.append((f, d['title'], names.get(str(f['fileID']), f['fileID']), new))

    for f, title, old, new in sorted(updates, key=lambda u: u[1].lower()):
        print(f"{title}: {old} -> {new['name']} [{new['type']}, {new['uploaded_at'][:10]}]")
    for pid, err in errors:
        print(f'ERRO projeto {pid}: {err}')
    print(f'{len(updates)} atualização(ões) em {len(manifest["files"])} mods, {len(errors)} erro(s).')

    if args.apply and updates:
        for f, _, _, new in updates:
            f['fileID'] = new['id']
            names[str(new['id'])] = new['name']
        open(MANIFEST, 'w', encoding='utf-8', newline='').write(json.dumps(manifest, indent=2, ensure_ascii=False) + '\n')
        open(NAMES, 'w', encoding='utf-8', newline='').write(json.dumps(dict(sorted(names.items())), indent=1, ensure_ascii=False))
        print('Aplicado em pack/manifest.json e pack/mod-files.json.')
    return 1 if errors else 0


sys.exit(main())
