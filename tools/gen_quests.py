"""Gera os arquivos SNBT do FTB Quests (capítulos, grupos, tabelas de sorteio e pt_br/en_us).

Uso: python3 tools/gen_quests.py pack/overrides/config/ftbquests
"""
import math
import os
import re
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

from quest_data import CH, CHAPTER_TABLE, GROUPS, TABLES, hid  # noqa: E402
from quest_data import ch_endgame, ch_intro, ch_magic_res, ch_originals, ch_storage, ch_tech  # noqa: E402


_BAD_AMP = re.compile(r'(?<!\\)&(?!([0-9a-fk-or]|#[0-9A-Fa-f]{6}))')


def esc_ftb(x):
    """Escapa '&' literal (ex.: 'Dicas & Utilidades') como '\\&' para o TextComponentParser do FTB Library."""
    return _BAD_AMP.sub(r'\\&', x)


def s(x):
    return '"' + x.replace('\\', '\\\\').replace('"', '\\"') + '"'


def sl(x):
    """Serializa uma string de texto/lang já escapando '&' literais para o FTB Quests."""
    return s(esc_ftb(x))


def tag(t):
    return f'ftbfiltersystem:item_tag({t})'


def build_all():
    # Registra todos os capítulos em ordem determinística
    ch_intro.register()
    ch_originals.register()
    ch_tech.register()
    ch_storage.register()
    ch_magic_res.register()
    ch_endgame.register()


def validate_layout():
    """Confere colisões de coordenadas, grupos inválidos, tabelas e dependências."""
    valid_groups = {g[0] for g in GROUPS}
    allq = {qq['key'] for ch in CH for qq in ch['quests']}
    errors = []

    for ch in CH:
        if ch['group'] and ch['group'] not in valid_groups:
            errors.append(f"Capítulo {ch['fn']}: grupo desconhecido '{ch['group']}'")
        pts = []
        for qq in ch['quests']:
            for d in qq['deps']:
                if d not in allq:
                    errors.append(f"Quest {qq['key']}: dependência inexistente '{d}'")
            if qq['table'] and qq['table'] not in TABLES:
                errors.append(f"Quest {qq['key']}: tabela inexistente '{qq['table']}'")
            pts.append((qq['key'], float(qq['x']), float(qq['y'])))
        for lk in ch['links']:
            if lk['target'] not in allq:
                errors.append(f"QuestLink em {ch['fn']}: alvo inexistente '{lk['target']}'")
            pts.append((f"link:{lk['target']}", float(lk['x']), float(lk['y'])))
        for i in range(len(pts)):
            for j in range(i + 1, len(pts)):
                dist = math.hypot(pts[i][1] - pts[j][1], pts[i][2] - pts[j][2])
                if dist < 1.1:
                    errors.append(
                        f"Sobreposição em {ch['fn']}: {pts[i][0]} ({pts[i][1]},{pts[i][2]}) "
                        f"muito perto de {pts[j][0]} ({pts[j][1]},{pts[j][2]}) dist={dist:.2f}"
                    )
    if errors:
        print('Erros de validação nas quests:', file=sys.stderr)
        for e in errors:
            print(' -', e, file=sys.stderr)
        sys.exit(1)


def write_quests(out_dir):
    qd = os.path.join(out_dir, 'quests')
    os.makedirs(os.path.join(qd, 'chapters'), exist_ok=True)
    os.makedirs(os.path.join(qd, 'lang'), exist_ok=True)
    os.makedirs(os.path.join(qd, 'reward_tables'), exist_ok=True)

    seen = {}

    def uid(k):
        v = hid(k)
        assert seen.setdefault(v, k) == k, (k, seen[v])
        return v

    # data.snbt
    open(os.path.join(qd, 'data.snbt'), 'w', encoding='utf-8', newline='').write('''{
\tdefault_autoclaim_rewards: "disabled"
\tdefault_consume_items: false
\tdefault_quest_disable_jei: false
\tdefault_quest_shape: "circle"
\tdefault_reward_team: false
\tdetection_delay: 20
\tdisable_gui: false
\tdrop_loot_crates: false
\temergency_items_cooldown: 300
\tfallback_locale: "en_us"
\tgrid_scale: 0.5d
\ticon: {
\t\tid: "ftbquests:book"
\t}
\tlock_message: ""
\tloot_crate_no_drop: {
\t\tboss: 0
\t\tmonster: 600
\t\tpassive: 4000
\t}
\tpause_game: false
\tprogression_mode: "flexible"
\tshow_lock_icons: true
\tversion: 13
}
''')

    LANG = {
        'pt': {'file.0000000000000001.title': 'Bubie Pack'},
        'en': {'file.0000000000000001.title': 'Bubie Pack'},
    }

    # chapter_groups.snbt
    group_ids = {}
    glines = ['{', '\tchapter_groups: [']
    for gkey, gpt, gen in GROUPS:
        gid = group_ids[gkey] = uid('group:' + gkey)
        LANG['pt'][f'chapter_group.{gid}.title'] = gpt
        LANG['en'][f'chapter_group.{gid}.title'] = gen
        glines.append(f'\t\t{{ id: {s(gid)} }}')
    glines += ['\t]', '}', '']
    open(os.path.join(qd, 'chapter_groups.snbt'), 'w', encoding='utf-8', newline='').write('\n'.join(glines))

    # reward_tables
    table_ids = {}
    for order, (name, (title, entries)) in enumerate(TABLES.items()):
        tid = table_ids[name] = uid('table:' + name)
        LANG['pt'][f'reward_table.{tid}.title'] = title[0]
        LANG['en'][f'reward_table.{tid}.title'] = title[1]
        lines = [
            '{',
            '\ticon: { id: "ftbquests:lootcrate" }',
            f'\tid: {s(tid)}',
            '\tloot_size: 1',
            f'\torder_index: {order}',
            '\trewards: [',
        ]
        for n, (iid, cnt, w) in enumerate(entries):
            lines.append(
                f'\t\t{{ id: {s(uid(f"tentry:{name}:{n}"))}, '
                f'item: {{ count: {cnt}, id: {s(iid)} }}, weight: {float(w)}f }}'
            )
        lines += ['\t]', '}', '']
        open(os.path.join(qd, 'reward_tables', name + '.snbt'), 'w', encoding='utf-8', newline='').write('\n'.join(lines))

    # chapters
    total = 0
    for ch in CH:
        cid = uid('chapter:' + ch['fn'])
        for loc in LANG:
            LANG[loc][f'chapter.{cid}.title'] = ch['title'][loc]
            if ch['sub']:
                LANG[loc][f'chapter.{cid}.chapter_subtitle'] = [ch['sub'][loc]]

        gid = group_ids.get(ch['group'], '')
        lines = [
            '{',
            '\tdefault_hide_dependency_lines: false',
            '\tdefault_quest_shape: ""',
            f'\tfilename: {s(ch["fn"])}',
            f'\tgroup: {s(gid)}',
            f'\ticon: {{ id: {s(ch["icon"])} }}',
            f'\tid: {s(cid)}',
            f'\torder_index: {ch["order"]}',
        ]

        if ch['links']:
            lines.append('\tquest_links: [')
            for lk in ch['links']:
                lid = uid(f"link:{ch['fn']}:{lk['target']}")
                parts = [
                    f'id: {s(lid)}',
                    f'linked_quest: {s(hid("quest:" + lk["target"]))}',
                    f'x: {float(lk["x"])}d',
                    f'y: {float(lk["y"])}d',
                ]
                if lk['shape']:
                    parts.append(f'shape: {s(lk["shape"])}')
                if lk['size']:
                    parts.append(f'size: {float(lk["size"])}d')
                lines.append('\t\t{ ' + ', '.join(parts) + ' }')
            lines.append('\t]')
        else:
            lines.append('\tquest_links: [ ]')

        lines.append('\tquests: [')
        for qq in ch['quests']:
            total += 1
            qid = uid('quest:' + qq['key'])
            lines.append('\t\t{')
            if qq['deps']:
                lines.append('\t\t\tdependencies: [' + ', '.join(s(hid('quest:' + d)) for d in qq['deps']) + ']')
            lines.append(f'\t\t\tid: {s(qid)}')
            if qq['optional']:
                lines.append('\t\t\toptional: true')

            # Rewards
            rw = []
            if qq['xp_levels']:
                rw.append(f'{{ id: {s(uid("rxpl:" + qq["key"]))}, type: "xp_levels", xp_levels: {qq["xp_levels"]} }}')
            elif qq['xp']:
                rw.append(f'{{ id: {s(uid("rxp:" + qq["key"]))}, type: "xp", xp: {qq["xp"]} }}')
            for n, (iid, cnt) in enumerate(qq['items']):
                rw.append(f'{{ id: {s(uid(f"ritem:{qq["key"]}:{n}"))}, item: {{ count: {cnt}, id: {s(iid)} }}, type: "item" }}')
            tb = qq['table'] or CHAPTER_TABLE.get(ch['fn'])
            if tb and (qq['table'] or (not qq['items'] and any(t[0] != 'check' for t in qq['tasks']))):
                rw.append(f'{{ id: {s(uid("rtable:" + qq["key"]))}, table_id: {int(table_ids[tb], 16)}L, type: "random" }}')
            lines.append('\t\t\trewards: [' + ', '.join(rw) + ']')

            if qq['shape']:
                lines.append(f'\t\t\tshape: {s(qq["shape"])}')
            if qq['size']:
                lines.append(f'\t\t\tsize: {float(qq["size"])}d')

            # Tasks
            ts = []
            for n, t in enumerate(qq['tasks']):
                tid_raw = uid(f'task:{qq["key"]}:{n}')
                tid = s(tid_raw)
                kind = t[0]
                if kind == 'check':
                    ts.append(f'{{ id: {tid}, type: "checkmark" }}')
                elif kind == 'item':
                    cnt_part = f'count: {t[2]}L, ' if t[2] > 1 else ''
                    ts.append(f'{{ {cnt_part}id: {tid}, item: {{ count: 1, id: {s(t[1])} }}, type: "item" }}')
                elif kind == 'tag':
                    ts.append(
                        f'{{ count: {t[2]}L, icon: {{ id: {s(t[3])} }}, id: {tid}, '
                        f'item: {{ components: {{ "ftbfiltersystem:filter": {s(tag(t[1]))} }}, '
                        f'count: 1, id: "ftbfiltersystem:smart_filter" }}, type: "item" }}'
                    )
                elif kind == 'kill':
                    ts.append(f'{{ entity: {s(t[1])}, id: {tid}, type: "kill", value: {t[2]}L }}')
                    if t[3]:
                        LANG['pt'][f'task.{tid_raw}.title'] = t[3][0]
                        LANG['en'][f'task.{tid_raw}.title'] = t[3][1]
                elif kind == 'structure':
                    ts.append(f'{{ id: {tid}, structure: {s(t[1])}, type: "structure" }}')
                    if t[2]:
                        LANG['pt'][f'task.{tid_raw}.title'] = t[2][0]
                        LANG['en'][f'task.{tid_raw}.title'] = t[2][1]
                elif kind == 'dimension':
                    ts.append(f'{{ dimension: {s(t[1])}, id: {tid}, type: "dimension" }}')
                    if t[2]:
                        LANG['pt'][f'task.{tid_raw}.title'] = t[2][0]
                        LANG['en'][f'task.{tid_raw}.title'] = t[2][1]
                else:
                    raise ValueError(f'Tipo de task desconhecido: {kind}')
            lines.append('\t\t\ttasks: [' + ', '.join(ts) + ']')
            lines.append(f'\t\t\tx: {float(qq["x"])}d')
            lines.append(f'\t\t\ty: {float(qq["y"])}d')
            lines.append('\t\t}')

            for loc in LANG:
                LANG[loc][f'quest.{qid}.title'] = qq['title'][loc]
                LANG[loc][f'quest.{qid}.quest_desc'] = qq['desc'][loc]
                if qq['sub']:
                    LANG[loc][f'quest.{qid}.quest_subtitle'] = qq['sub'][loc]

        lines += ['\t]', '}', '']
        open(os.path.join(qd, 'chapters', ch['fn'] + '.snbt'), 'w', encoding='utf-8', newline='').write('\n'.join(lines))

    for loc, locale_name in (('en', 'en_us'), ('pt', 'pt_br')):
        body = '{\n' + '\n'.join(
            f'\t{k}: ' + ('[' + ', '.join(sl(x) for x in v) + ']' if isinstance(v, list) else sl(v))
            for k, v in sorted(LANG[loc].items())
        ) + '\n}\n'
        open(os.path.join(qd, 'lang', locale_name + '.snbt'), 'w', encoding='utf-8', newline='').write(body)

    print(f'{len(GROUPS)} grupos, {len(CH)} capítulos, {total} quests, {len(TABLES)} tabelas de sorteio, {len(LANG["en"])} chaves por idioma')


def main():
    if len(sys.argv) < 2:
        print('Uso: python3 tools/gen_quests.py <pasta_saida>', file=sys.stderr)
        sys.exit(1)
    build_all()
    validate_layout()
    write_quests(sys.argv[1])


if __name__ == '__main__':
    main()
