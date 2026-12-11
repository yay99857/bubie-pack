"""Exporta as quests do pack (FTB Quests, SNBT) para um JSON legível: capítulos, quests com títulos e descrições
em pt_br e en_us, tarefas, recompensas, dependências e as tabelas de sorteio.

Lê pack/overrides/config/ftbquests/quests, ou seja, o que o jogador recebe de verdade.
Uso: python tools/export_quests.py [saída.json]   (padrão: dist/quests.json)
"""
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
QUESTS = os.path.join(ROOT, 'pack', 'overrides', 'config', 'ftbquests', 'quests')
OUT = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else os.path.join(ROOT, 'dist', 'quests.json')


class Snbt:
    """Leitor do SNBT usado pelo FTB Quests: compostos, listas, strings e números com sufixo."""
    NUM = re.compile(r'-?\d+(?:\.\d+)?(?:[bBsSlLfFdD])?(?![\w.:/-])')
    KEY = re.compile(r'[A-Za-z0-9_.+-]+')

    def __init__(self, text):
        self.t, self.i = text, 0

    def ws(self):
        while self.i < len(self.t) and (self.t[self.i].isspace() or self.t[self.i] == ','):
            self.i += 1

    def value(self):
        self.ws()
        c = self.t[self.i]
        if c == '{':
            return self.compound()
        if c == '[':
            return self.list()
        if c == '"':
            return self.string()
        m = self.NUM.match(self.t, self.i)
        if m:
            self.i = m.end()
            raw = m.group(0)
            body = raw.rstrip('bBsSlLfFdD') if raw[-1] in 'bBsSlLfFdD' else raw
            return float(body) if '.' in body or raw[-1] in 'fFdD' else int(body)
        m = self.KEY.match(self.t, self.i)
        self.i = m.end()
        word = m.group(0)
        return {'true': True, 'false': False}.get(word, word)

    def string(self):
        self.i += 1
        out = []
        while self.t[self.i] != '"':
            if self.t[self.i] == '\\':
                self.i += 1
            out.append(self.t[self.i])
            self.i += 1
        self.i += 1
        return ''.join(out)

    def compound(self):
        self.i += 1
        out = {}
        while True:
            self.ws()
            if self.t[self.i] == '}':
                self.i += 1
                return out
            if self.t[self.i] == '"':
                key = self.string()
            else:
                key = self.KEY.match(self.t, self.i).group(0)
                self.i += len(key)
            self.ws()
            assert self.t[self.i] == ':', (self.i, self.t[self.i - 20:self.i + 20])
            self.i += 1
            out[key] = self.value()

    def list(self):
        self.i += 1
        out = []
        while True:
            self.ws()
            if self.t[self.i] == ']':
                self.i += 1
                return out
            out.append(self.value())


def load(path):
    return Snbt(open(path, encoding='utf-8').read()).value()


def lang(name):
    return load(os.path.join(QUESTS, 'lang', name + '.snbt'))


def plain(text):
    """Tira os códigos de cor do FTB (&a, &r...) e desescapa \\& para leitura."""
    if not isinstance(text, str):
        return text
    return re.sub(r'(?<!\\)&[0-9a-fk-or]', '', text).replace('\\&', '&')


def texts(pt, en, key, kind):
    def one(src):
        v = src.get(key)
        return [plain(x) for x in v] if isinstance(v, list) else plain(v)
    return {'pt': one(pt), 'en': one(en)}


def item(obj):
    if not obj:
        return None
    out = {'id': obj.get('id'), 'count': obj.get('count', 1)}
    flt = (obj.get('components') or {}).get('ftbfiltersystem:filter')
    if flt:
        out['filter'] = flt
    return out


def task(t, tables, pt, en):
    out = {'type': t.get('type')}
    if 'item' in t:
        out.update(item(t['item']))
        if 'count' in t:
            out['count'] = t['count']
    for k in ('dimension', 'entity', 'biome', 'structure', 'advancement', 'stat', 'value'):
        if k in t:
            out[k] = t[k]
    tkey = f"task.{t.get('id')}.title"
    if tkey in pt or tkey in en:
        out['title'] = texts(pt, en, tkey, 'title')
    return out


def reward(r, tables):
    out = {'type': r.get('type')}
    if r.get('type') == 'item':
        out.update(item(r.get('item')))
    elif r.get('type') == 'xp':
        out['xp'] = r.get('xp')
    elif r.get('type') == 'xp_levels':
        out['xp_levels'] = r.get('xp_levels')
    elif r.get('type') == 'random':
        tid = r.get('table_id')
        out['table_id'] = tid
        # a quest guarda o id da tabela como número; a tabela, em hexadecimal
        found = next((t for t in tables.values() if int(t['id'], 16) == tid % (1 << 64)), None)
        out['table'] = found['title'] if found else None
    else:
        out.update({k: v for k, v in r.items() if k not in ('id', 'type')})
    return out


def main():
    pt, en = lang('pt_br'), lang('en_us')
    groups_raw = load(os.path.join(QUESTS, 'chapter_groups.snbt')).get('chapter_groups', [])
    groups = [
        {'id': g['id'], 'title': texts(pt, en, f"chapter_group.{g['id']}.title", 'title')}
        for g in groups_raw
    ]
    group_by_id = {g['id']: g['title']['pt'] for g in groups}

    tables = {}
    for fn in sorted(os.listdir(os.path.join(QUESTS, 'reward_tables'))):
        d = load(os.path.join(QUESTS, 'reward_tables', fn))
        tables[d['id']] = {
            'id': d['id'], 'file': fn[:-5], 'title': d.get('title') or fn[:-5], 'loot_size': d.get('loot_size'),
            'rewards': [dict(item(r['item']) or {}, weight=r.get('weight')) if 'item' in r else {'type': r.get('type')}
                        for r in d.get('rewards', [])]}

    chapters, by_id = [], {}
    for fn in os.listdir(os.path.join(QUESTS, 'chapters')):
        d = load(os.path.join(QUESTS, 'chapters', fn))
        d['_file'] = fn[:-5]
        chapters.append(d)
    chapters.sort(key=lambda c: c.get('order_index', 0))
    for ch in chapters:
        for q in ch.get('quests', []):
            by_id[q['id']] = q

    out_chapters = []
    for ch in chapters:
        title = texts(pt, en, f"chapter.{ch['id']}.title", 'title')
        sub_key = f"chapter.{ch['id']}.chapter_subtitle"
        chapter_sub = texts(pt, en, sub_key, 'subtitle') if (sub_key in pt or sub_key in en) else None
        quests = []
        for q in ch.get('quests', []):
            deps = q.get('dependencies', [])
            qsub_key = f"quest.{q['id']}.quest_subtitle"
            qsub = texts(pt, en, qsub_key, 'subtitle') if (qsub_key in pt or qsub_key in en) else None
            quests.append({
                'id': q['id'],
                'title': texts(pt, en, f"quest.{q['id']}.title", 'title'),
                'subtitle': qsub,
                'description': texts(pt, en, f"quest.{q['id']}.quest_desc", 'desc'),
                'position': {'x': q.get('x'), 'y': q.get('y')},
                'shape': q.get('shape'), 'size': q.get('size'),
                'optional': bool(q.get('optional', False)),
                'depends_on': [{'id': d, 'title': texts(pt, en, f'quest.{d}.title', 'title')['pt']} for d in deps],
                'tasks': [task(t, tables, pt, en) for t in q.get('tasks', [])],
                'rewards': [reward(r, tables) for r in q.get('rewards', [])],
            })
        links = [
            {
                'id': lk['id'],
                'linked_quest': lk.get('linked_quest'),
                'linked_title': texts(pt, en, f"quest.{lk.get('linked_quest')}.title", 'title')['pt'],
                'position': {'x': lk.get('x'), 'y': lk.get('y')},
            }
            for lk in ch.get('quest_links', [])
        ]
        gid = ch.get('group') or ''
        out_chapters.append({
            'id': ch['id'], 'file': ch['_file'], 'order': ch.get('order_index'),
            'group_id': gid or None, 'group': group_by_id.get(gid),
            'title': title, 'subtitle': chapter_sub,
            'icon': (ch.get('icon') or {}).get('id') if isinstance(ch.get('icon'), dict) else ch.get('icon'),
            'quest_count': len(quests), 'quest_links': links, 'quests': quests,
        })

    total = sum(c['quest_count'] for c in out_chapters)
    missing = sum(1 for c in out_chapters for q in c['quests'] if not q['title']['pt'] or not q['title']['en'])
    missing_desc = sum(1 for c in out_chapters for q in c['quests'] if not q['description']['pt'] or not q['description']['en'])
    doc = {
        'summary': {
            'chapter_groups': len(groups),
            'chapters': len(out_chapters),
            'quests': total,
            'reward_tables': len(tables),
            'quests_missing_a_title_translation': missing,
            'quests_missing_a_desc_translation': missing_desc,
            'quests_per_chapter': {c['file']: c['quest_count'] for c in out_chapters},
        },
        'chapter_groups': groups,
        'chapters': out_chapters,
        'reward_tables': list(tables.values()),
    }
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    json.dump(doc, open(OUT, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
    print(f"{len(groups)} grupos, {len(out_chapters)} capítulos, {total} quests, {len(tables)} tabelas de sorteio -> {OUT}")


main()
