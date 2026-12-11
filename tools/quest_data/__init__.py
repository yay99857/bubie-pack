"""DSL e tabelas compartilhadas para geração das quests do Bubie Pack."""
import hashlib


def hid(key):
    v = int(hashlib.sha1(('bubiepack:' + key).encode()).hexdigest()[:16], 16) & 0x7FFFFFFFFFFFFFFF
    v |= 0x1000000000000000 if v < 0x1000000000000000 else 0
    return f'{v:016X}'


GROUPS = [
    ('inicio', 'Começo & Dicas', 'Getting Started & Tips'),
    ('exclusivos', 'Exclusivos do Pack', 'Pack Originals'),
    ('tecnologia', 'Tecnologia & Energia', 'Tech & Power'),
    ('armazenamento_logistica', 'Armazenamento & Logística', 'Storage & Logistics'),
    ('magia_recursos', 'Magia, Encantamentos & Recursos', 'Magic, Enchanting & Resources'),
    ('exploracao_endgame', 'Exploração, Caçadas & Endgame', 'Exploration, Bounties & Endgame'),
]

CH = []


def chapter(fn, pt, en, icon, order, group='', sub=None):
    c = {
        'fn': fn,
        'title': {'pt': pt, 'en': en},
        'sub': {'pt': sub[0], 'en': sub[1]} if sub else None,
        'icon': icon,
        'order': order,
        'group': group,
        'quests': [],
        'links': [],
    }
    CH.append(c)
    return c


def q(c, key, x, y, title, pt, en, tasks, deps=(), xp=30, xp_levels=0,
      shape=None, size=None, items=(), sub=None, optional=False, table=None):
    c['quests'].append(dict(
        key=f"{c['fn']}/{key}",
        x=x,
        y=y,
        title={'pt': title[0], 'en': title[1]},
        sub={'pt': sub[0], 'en': sub[1]} if sub else None,
        desc={'pt': pt, 'en': en},
        tasks=tasks,
        deps=[d if '/' in d else f"{c['fn']}/{d}" for d in deps],
        xp=xp,
        xp_levels=xp_levels,
        shape=shape,
        size=size,
        items=items,
        optional=optional,
        table=table,
    ))


def link(c, target, x, y, shape=None, size=None):
    """Cria um QuestLink visual no capítulo apontando para uma quest de outro capítulo."""
    c['links'].append(dict(target=target, x=x, y=y, shape=shape, size=size))


# Task helpers
I = lambda i, n=1: ('item', i, n)
T = lambda t, n, icon: ('tag', t, n, icon)
C = ('check',)
K = lambda entity, n=1, title=None: ('kill', entity, n, title)
S = lambda structure, title=None: ('structure', structure, title)
D = lambda dimension, title=None: ('dimension', dimension, title)

REC = ('&aRecomendado:&r ', '&aRecommended:&r ')


def rec(pt, en):
    return (REC[0] + pt, REC[1] + en)


# ================= Sorteios (Reward Tables) =================
# Quests sem item fixo dão 1 sorteio da tabela do capítulo (ou da tabela explícita da quest).
# Quests só de leitura (checkmark) e o capítulo Bem-vindo ficam só com XP (salvo item explícito).
# Metais vêm do All the Ores, que tem prioridade no Almost Unified sobre Create e Mekanism.
# Cada entrada: (item, quantidade, peso). Itens raros têm peso 1.
TABLES = {
    'basico': (('Sorteio: Básico', 'Draw: Basics'), [
        ('minecraft:iron_ingot', 16, 3), ('minecraft:copper_ingot', 16, 3), ('minecraft:gold_ingot', 8, 2),
        ('minecraft:coal', 32, 3), ('minecraft:torch', 32, 3), ('minecraft:bread', 16, 3),
        ('minecraft:cooked_beef', 16, 2), ('minecraft:leather', 16, 2), ('waystones:warp_scroll', 4, 2),
        ('functionalstorage:oak_1', 4, 2), ('minecraft:ender_pearl', 4, 1), ('minecraft:diamond', 2, 1),
    ]),
    'energia': (('Sorteio: Energia', 'Draw: Power'), [
        ('powah:dielectric_paste', 16, 3), ('powah:energy_cable_starter', 8, 3), ('minecraft:redstone', 32, 3),
        ('minecraft:coal_block', 8, 3), ('powah:dielectric_casing', 4, 2), ('powah:capacitor_basic', 2, 2),
        ('createaddition:copper_wire', 16, 2), ('createaddition:copper_spool', 2, 2), ('createaddition:connector', 8, 2),
        ('powah:energizing_rod_starter', 1, 1), ('powah:energy_cell_starter', 1, 1),
    ]),
    'energia_avancada': (('Sorteio: Energia Avançada', 'Draw: Advanced Power'), [
        ('powah:steel_energized', 8, 3), ('powah:crystal_blazing', 4, 3), ('powah:crystal_niotic', 2, 2),
        ('powah:crystal_spirited', 2, 1), ('powah:capacitor_blazing', 2, 2), ('powah:energy_cable_hardened', 8, 2),
        ('fluxnetworks:flux_dust', 16, 3), ('minecraft:blaze_rod', 8, 2), ('minecraft:diamond', 4, 2),
        ('powah:crystal_nitro', 1, 1),
    ]),
    'mekanism': (('Sorteio: Mekanism', 'Draw: Mekanism'), [
        ('alltheores:osmium_ingot', 16, 3), ('alltheores:raw_osmium', 16, 3), ('alltheores:steel_ingot', 8, 3),
        ('mekanism:enriched_redstone', 16, 2), ('mekanism:enriched_carbon', 16, 2), ('mekanism:alloy_infused', 4, 2),
        ('mekanism:basic_control_circuit', 4, 2), ('mekanism:basic_universal_cable', 8, 2),
        ('mekanism:basic_mechanical_pipe', 8, 2), ('mekanism:basic_pressurized_tube', 8, 2),
        ('mekanism:steel_casing', 1, 1), ('mekanism:upgrade_speed', 1, 1),
    ]),
    'ae2': (('Sorteio: Applied Energistics', 'Draw: Applied Energistics'), [
        ('ae2:certus_quartz_crystal', 16, 3), ('ae2:silicon', 16, 3), ('ae2:charged_certus_quartz_crystal', 8, 2),
        ('ae2:fluix_crystal', 8, 2), ('ae2:printed_silicon', 8, 2), ('ae2:logic_processor', 4, 2),
        ('ae2:calculation_processor', 4, 2), ('ae2:engineering_processor', 4, 2), ('ae2:fluix_smart_cable', 16, 2),
        ('ae2:blank_pattern', 8, 2), ('ae2:quartz_glass', 16, 2), ('ae2:cell_component_1k', 2, 1),
    ]),
    'ae2_avancado': (('Sorteio: AE2 Avançado', 'Draw: Advanced AE2'), [
        ('ae2:fluix_smart_dense_cable', 8, 3), ('ae2:blank_pattern', 16, 3), ('ae2:speed_card', 4, 2),
        ('ae2:capacity_card', 4, 2), ('ae2:cell_component_4k', 2, 2), ('ae2:cell_component_16k', 1, 1),
        ('extendedae:entro_crystal', 4, 2), ('ae2:engineering_processor', 8, 2), ('ae2:calculation_processor', 8, 2),
        ('ae2:pattern_provider', 2, 1), ('ae2:molecular_assembler', 2, 1),
    ]),
    'create': (('Sorteio: Create', 'Draw: Create'), [
        ('create:andesite_alloy', 16, 3), ('create:shaft', 16, 3), ('create:cogwheel', 8, 3),
        ('create:large_cogwheel', 4, 2), ('alltheores:brass_ingot', 8, 2), ('alltheores:zinc_ingot', 8, 2),
        ('create:andesite_casing', 8, 2), ('create:belt_connector', 8, 2), ('create:electron_tube', 4, 2),
        ('alltheores:iron_plate', 8, 2), ('alltheores:copper_plate', 8, 2), ('create:brass_casing', 4, 1),
    ]),
    'mystical': (('Sorteio: Mystical Agriculture', 'Draw: Mystical Agriculture'), [
        ('mysticalagriculture:inferium_essence', 32, 3), ('mysticalagriculture:prosperity_shard', 8, 3),
        ('mysticalagriculture:prudentium_essence', 8, 2), ('mysticalagriculture:inferium_seeds', 2, 2),
        ('mysticalagriculture:inferium_farmland', 4, 2), ('mysticalagriculture:fertilized_essence', 4, 2),
        ('mysticalagriculture:mystical_fertilizer', 8, 2), ('mysticalagriculture:inferium_ingot', 4, 2),
        ('mysticalagriculture:tertium_essence', 2, 1),
    ]),
    'ars': (('Sorteio: Ars Nouveau', 'Draw: Ars Nouveau'), [
        ('ars_nouveau:source_gem', 8, 3), ('ars_nouveau:sourceberry_bush', 8, 2), ('ars_nouveau:source_berry_pie', 4, 2),
        ('ars_nouveau:magebloom_fiber', 8, 2), ('ars_nouveau:blank_parchment', 8, 2),
        ('ars_nouveau:air_essence', 2, 1), ('ars_nouveau:earth_essence', 2, 1), ('ars_nouveau:fire_essence', 2, 1),
        ('ars_nouveau:water_essence', 2, 1), ('ars_nouveau:abjuration_essence', 2, 1),
        ('ars_nouveau:conjuration_essence', 2, 1), ('ars_nouveau:manipulation_essence', 2, 1),
    ]),
    'voltaic': (('Sorteio: Voltaic Dynamics', 'Draw: Voltaic Dynamics'), [
        ('voltaicdynamics:voltaic_ingot', 8, 3), ('voltaicdynamics:voltaic_cable', 16, 3), ('minecraft:redstone', 32, 2),
        ('minecraft:copper_ingot', 16, 2), ('voltaicdynamics:voltaic_dust', 16, 2), ('voltaicdynamics:galvanic_alloy', 4, 2),
        ('voltaicdynamics:item_cable', 8, 2), ('voltaicdynamics:fluid_cable', 8, 2),
        ('voltaicdynamics:speed_upgrade', 1, 1), ('voltaicdynamics:efficiency_upgrade', 1, 1),
    ]),
    'just_reactors': (('Sorteio: Just Reactors', 'Draw: Just Reactors'), [
        ('justreactors:graphite_ingot', 16, 3), ('alltheores:uranium_ingot', 8, 3), ('justreactors:reactor_casing', 8, 3),
        ('justreactors:reactor_glass', 8, 2), ('justreactors:turbine_casing', 8, 2), ('justreactors:cyanite_ingot', 4, 2),
        ('justreactors:heat_exchanger_casing', 8, 2), ('justreactors:battery_casing', 8, 2),
        ('justreactors:blutonium_ingot', 2, 1), ('justreactors:battery_cell', 1, 1),
    ]),
    'apotheosis': (('Sorteio: Apotheosis', 'Draw: Apotheosis'), [
        ('apotheosis:gem_dust', 8, 3), ('minecraft:lapis_lazuli', 32, 3), ('minecraft:experience_bottle', 16, 3),
        ('minecraft:amethyst_shard', 16, 2), ('minecraft:blaze_powder', 16, 2), ('apotheosis:sigil_of_socketing', 1, 2),
        ('apotheosis:sigil_of_rebirth', 2, 2), ('apothic_enchanting:scrap_tome', 2, 2),
        ('apotheosis:sigil_of_enhancement', 1, 1), ('apothic_enchanting:extraction_tome', 1, 1),
    ]),
    'automacao': (('Sorteio: Automação & Logística', 'Draw: Automation & Logistics'), [
        ('pipez:item_pipe', 16, 3), ('pipez:fluid_pipe', 16, 3), ('pipez:basic_upgrade', 4, 2),
        ('laserio:laser_node', 2, 2), ('laserio:card_item', 4, 2), ('modularrouters:blank_module', 4, 2),
        ('industrialforegoing:plastic', 8, 2), ('hostilenetworks:prediction_matrix', 16, 2),
        ('justdirethings:ferricore_ingot', 4, 2), ('productivebees:honey_treat', 8, 2),
        ('laserio:overclocker_card', 2, 1), ('industrialforegoing:machine_frame_pity', 1, 1),
    ]),
    'exploracao': (('Sorteio: Exploração & Caçadas', 'Draw: Exploration & Bounties'), [
        ('minecraft:golden_apple', 4, 3), ('minecraft:ender_pearl', 8, 3), ('waystones:warp_scroll', 4, 3),
        ('minecraft:experience_bottle', 24, 2), ('minecraft:diamond', 4, 2), ('minecraft:emerald', 12, 2),
        ('minecraft:blaze_rod', 8, 2), ('minecraft:netherite_scrap', 2, 1), ('minecraft:totem_of_undying', 1, 1),
        ('minecraft:enchanted_golden_apple', 1, 1),
    ]),
}

CHAPTER_TABLE = {
    'primeiros_passos': 'basico',
    'dicas': 'basico',
    'energia': 'energia',
    'processamento': 'mekanism',
    'mekanism_avancado': 'mekanism',
    'armazenamento': 'ae2',
    'ae2_autocrafting': 'ae2_avancado',
    'create': 'create',
    'mystical': 'mystical',
    'ars': 'ars',
    'voltaic': 'voltaic',
    'just_reactors': 'just_reactors',
    'apotheosis': 'apotheosis',
    'logistica': 'automacao',
    'industrial': 'automacao',
    'just_dire': 'automacao',
    'hnn': 'automacao',
    'abelhas': 'automacao',
    'cacadas': 'exploracao',
    'endgame': 'exploracao',
}
