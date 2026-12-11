"""Grupo: Tecnologia & Energia (energia, processamento, mekanism_avancado, create, industrial, just_dire)."""
from . import C, I, T, chapter, link, q, rec


def register():
    # ================= Energia =================
    c = chapter(
        'energia', '&eEnergia: do Começo ao Nitro', '&ePower: Starter to Nitro',
        'powah:furnator_starter', 6, group='tecnologia',
        sub=('Powah, Create FE, Flux Networks e Mekanism', 'Powah, Create FE, Flux Networks and Mekanism'),
    )
    link(c, 'primeiros_passos/andesite', 2.5, -4)
    link(c, 'processamento/casing', 5, 2.5)

    q(c, 'inicio', 0, 0, ('Energia: por onde começar?', 'Power: where to start?'),
      ['Quase toda a tecnologia do pack usa &eFE&r (energia). Recomendação para o começo:', '',
       '&a1.&r &eFurnator (Starter)&r do Powah: queima carvão ou qualquer combustível. É o mais barato.',
       "&a2.&r &eRoda d'água + Alternator&r (Create) ou &eWind Generator&r (Mekanism): energia infinita, sem combustível.",
       '&a3.&r &eThermo Generator&r do Powah: o melhor do começo ao meio do jogo.',
       '&a4.&r &ePowah Reactor&r e &eJust Reactors&r: energia massiva para o mid/late game.', '',
       'Guarde a energia numa &ebateria&r e leve até as máquinas com &ecabos&r.'],
      ['Almost all tech in this pack runs on &eFE&r (energy). Recommended path:', '',
       '&a1.&r Powah &eFurnator (Starter)&r: burns coal or any fuel. The cheapest option.',
       '&a2.&r &eWater wheel + Alternator&r (Create) or Mekanism &eWind Generator&r: endless fuel-free power.',
       '&a3.&r Powah &eThermo Generator&r: the best generator from early to mid game.',
       '&a4.&r &ePowah Reactor&r and &eJust Reactors&r: massive mid/late-game power.', '',
       'Store energy in a &ebattery&r and move it to machines with &ecables&r.'],
      [C], shape='pentagon', size=2.0, sub=('Guia de geração de FE', 'FE power guide'))
    q(c, 'paste', -2.5, -2, ('Pasta dielétrica', 'Dielectric paste'),
      ['Quase tudo do &ePowah&r começa com pasta dielétrica (carvão + argila + lava).'],
      ['Almost everything in &ePowah&r starts with dielectric paste (coal + clay + lava).'],
      [I('powah:dielectric_paste', 8)], deps=['inicio'], items=[('powah:dielectric_paste', 16)],
      sub=('Base do Powah', 'Base of Powah'))
    q(c, 'furnator', -5, -2, rec('Furnator', 'Furnator'),
      ['Gerador do Powah que queima combustível. Simples e barato.', 'Coloque carvão e ligue um cabo ou uma bateria do lado.'],
      ['Powah generator that burns fuel. Simple and cheap.', 'Add coal and connect a cable or a battery next to it.'],
      [I('powah:furnator_starter')], deps=['paste'], xp=120, size=1.3, items=[('minecraft:coal', 32)],
      sub=('Primeiro gerador a carvão', 'First coal generator'))
    q(c, 'voltaic_gen', -5, 0, ('Alternativa: Gerador a Combustão', 'Alternative: Combustion Generator'),
      ['O gerador da &eVoltaic Dynamics&r também queima combustível e é bem compacto. Veja mais no capítulo Voltaic Dynamics.'],
      ['The &eVoltaic Dynamics&r generator also burns fuel and is very compact. See more in the Voltaic Dynamics chapter.'],
      [I('voltaicdynamics:combustion_generator')], deps=['inicio'], items=[('minecraft:coal_block', 4)],
      optional=True, sub=('Voltaic Dynamics', 'Voltaic Dynamics'))
    q(c, 'roda', 2.5, -2, ("Roda d'água", 'Water wheel'),
      ['Coloque a roda na água corrente: ela gira para sempre. Mais rodas = mais força (stress).'],
      ['Place the wheel in flowing water: it spins forever. More wheels = more stress capacity.'],
      [I('create:water_wheel', 2)], deps=['inicio', 'primeiros_passos/andesite'], sub=('Rotação infinita', 'Endless rotation'))
    q(c, 'alternator', 5, -2, rec('Alternator', 'Alternator'),
      ['O &eAlternator&r (Crafts & Additions) transforma rotação do Create em FE.',
       "Uma fileira de rodas d'água ligada nele dá energia constante sem gastar nada."],
      ['The &eAlternator&r (Crafts & Additions) turns Create rotation into FE.',
       'A row of water wheels connected to it gives steady power for free.'],
      [I('createaddition:alternator')], deps=['roda'], xp=120, size=1.3,
      items=[('createaddition:connector', 8), ('createaddition:copper_spool', 2)],
      sub=('Rotação → FE grátis', 'Rotation → free FE'))
    q(c, 'solar', 0, -3, ('Energia solar', 'Solar power'),
      ['Os painéis solares funcionam sozinhos durante o dia. Bom complemento, mas de noite não geram nada.',
       'O &eSolar Panel (Starter)&r do Powah é o mais barato; o &eSolar Generator&r do Mekanism rende um pouco mais.'],
      ['Solar panels work on their own during the day. A good extra, but they make nothing at night.',
       "Powah's &eSolar Panel (Starter)&r is the cheapest; Mekanism's &eSolar Generator&r makes a bit more."],
      [I('powah:solar_panel_starter'), I('mekanismgenerators:solar_generator')], deps=['inicio'],
      optional=True, sub=('Energia diurna passiva', 'Passive daytime power'))
    q(c, 'heat', 2.5, 0, ('Heat Generator', 'Heat Generator'),
      ['O gerador de calor do &eMekanism&r queima combustível e também gera um pouco sozinho se tiver lava encostada nele.'],
      ["&eMekanism&r's Heat Generator burns fuel and also makes a little on its own when lava touches it."],
      [I('mekanismgenerators:heat_generator')], deps=['inicio'], optional=True, sub=('Mekanism inicial', 'Early Mekanism'))
    q(c, 'thermo', -2.5, -4, ('Thermo Generator', 'Thermo Generator'),
      ['Coloque-o em cima de uma fonte de calor (lava, magma ou &eBlazing Crystal Block&r para máximo rendimento!) e alimente com água.',
       '&aDica:&r ligue uma &eSink&r (Cooking for Blockheads) com um Fluid Pipe para água infinita. Não gasta combustível e rende muito!'],
      ['Place it on top of a heat source (lava, magma or a &eBlazing Crystal Block&r for maximum output!) and feed it water.',
       '&aTip:&r hook up a Cooking for Blockheads &eSink&r with a Fluid Pipe for infinite water. Fuel-free and strong!'],
      [I('powah:thermo_generator_starter')], deps=['paste'], xp=120, items=[('minecraft:magma_block', 4)],
      sub=('Calor + água = FE infinito', 'Heat + water = endless FE'))
    q(c, 'bateria', 0, 2.5, rec('Bateria', 'Battery'),
      ['A &eEnergy Cell (Starter)&r guarda a energia que sobra. Ponha entre o gerador e as máquinas.'],
      ['The &eEnergy Cell (Starter)&r stores spare energy. Put it between your generators and machines.'],
      [I('powah:energy_cell_starter')], deps=['paste'], xp=60, size=1.3, sub=('Reserva de energia', 'Power buffer'))
    q(c, 'cubo', 2.5, 2.5, ('Energy Cube', 'Energy Cube'),
      ['O cubo de energia do &eMekanism&r guarda mais e pode carregar itens. Precisa de aço (veja o capítulo do Mekanism).'],
      ['The &eMekanism&r Energy Cube stores more and can charge items. It needs steel (see the Mekanism chapter).'],
      [I('mekanism:basic_energy_cube')], deps=['bateria', 'processamento/casing'], items=[('mekanism:energy_tablet', 4)],
      sub=('Bateria e carregador Mekanism', 'Mekanism battery & charger'))
    q(c, 'cabos', -2.5, 2.5, ('Cabos', 'Cables'),
      ['O &eEnergy Pipe&r do Pipez é barato e transporta bastante. Use a chave (Pipe Wrench) para escolher os lados que puxam ou empurram.',
       'O &eUniversal Cable&r do Mekanism e o &eCabo Voltaico&r são ótimas alternativas.'],
      ["Pipez's &eEnergy Pipe&r is cheap and moves a lot. Use the Pipe Wrench to choose which sides pull or push.",
       "Mekanism's &eUniversal Cable&r and the &eVoltaic Cable&r are great alternatives."],
      [I('pipez:energy_pipe', 16)], deps=['inicio'], items=[('pipez:energy_pipe', 32)], sub=('Distribuição de FE', 'FE distribution'))
    q(c, 'orb', 0, 5, ('Energizing Orb', 'Energizing Orb'),
      ['O Orb, com &eEnergizing Rods&r em volta, &eenergiza&r itens. É assim que se avança de nível no Powah.',
       'Quanto maior o tier das Rods, mais rápido o Orb energiza!'],
      ['The Orb, surrounded by &eEnergizing Rods&r, &eenergizes&r items. This is how you tier up in Powah.',
       'Higher-tier Rods energize recipes much faster!'],
      [I('powah:energizing_orb'), I('powah:energizing_rod_starter', 2)], deps=['bateria'], xp=60,
      items=[('powah:energizing_rod_starter', 2)], sub=('Upgrade de tiers Powah', 'Powah tier crafting'))
    q(c, 'aco', 2.5, 5, ('Aço energizado', 'Energized steel'),
      ['Ferro + ouro no Orb = &eaço energizado&r, o material do nível &eHardened&r do Powah.'],
      ['Iron + gold in the Orb = &eenergized steel&r, the material for Powah\'s &eHardened&r tier.'],
      [I('powah:steel_energized', 8)], deps=['orb'], items=[('powah:steel_energized', 8)], sub=('Tier: Hardened', 'Tier: Hardened'))
    q(c, 'bateria2', 5, 5, ('Bateria maior', 'A bigger battery'),
      ['Com aço energizado e capacitores melhores você desbloqueia a &eEnergy Cell (Basic)&r e níveis acima.'],
      ['With better capacitors and energized steel you unlock the &eEnergy Cell (Basic)&r and higher tiers.'],
      [I('powah:energy_cell_basic')], deps=['aco'], xp=60, sub=('Mais capacidade', 'More capacity'))
    q(c, 'flux', -2.5, 5, ('Flux Networks', 'Flux Networks'),
      ['Leva energia sem fio entre &eFlux Plugs&r (entrada) e &eFlux Points&r (saída), até entre dimensões.',
       'O pó de flux sai de redstone esmagada entre bedrock e obsidiana (clique esquerdo na obsidiana sobre redstone e bedrock).', '',
       '&cNo Bubie Pack&r, o carregamento sem fio do Flux Controller &cnão carrega jetpacks nem a MekaSuit&r. Leve energia de reserva quando for longe!'],
      ['Moves energy wirelessly from &eFlux Plugs&r (input) to &eFlux Points&r (output), even across dimensions.',
       'Flux dust comes from crushing redstone between obsidian and bedrock (left-click obsidian above redstone on bedrock).', '',
       '&cIn Bubie Pack&r, the Flux Controller wireless charging &cdoes not charge jetpacks or the MekaSuit&r. Bring spare energy on long trips!'],
      [I('fluxnetworks:flux_plug'), I('fluxnetworks:flux_point')], deps=['cabos'], xp=120,
      items=[('fluxnetworks:flux_dust', 16)], sub=('Energia sem fio interdimensional', 'Cross-dimensional wireless FE'))

    # Novas quests em Energia
    q(c, 'vento', 5, 0, ('Wind Generator', 'Wind Generator'),
      ['O &eWind Generator&r do Mekanism gera energia de graça com o vento. Quanto mais alto (&eY elevado&r) e com céu livre, mais FE/t produz!'],
      ['Mekanism\'s &eWind Generator&r produces free wind power. The higher the &eY level&r with open sky, the more FE/t it makes!'],
      [I('mekanismgenerators:wind_generator')], deps=['heat'], xp=60, optional=True,
      sub=('Mais alto = mais FE/t', 'Higher Y = more FE/t'))
    q(c, 'blazing_niotic', 2.5, 7, ('Blazing & Niotic', 'Blazing & Niotic'),
      ['Suba na escada do Powah no Energizing Orb: &eBlaze Rods&r viram &eBlazing Crystal&r; &eDiamantes&r viram &eNiotic Crystal&r.',
       '&aDica:&r um &eBlazing Crystal Block&r embaixo do Thermo Generator gera muito mais calor que lava!'],
      ['Climb the Powah ladder in the Energizing Orb: &eBlaze Rods&r become &eBlazing Crystal&r; &eDiamonds&r become &eNiotic Crystal&r.',
       '&aTip:&r placing a &eBlazing Crystal Block&r under a Thermo Generator gives far more heat than lava!'],
      [I('powah:crystal_blazing', 4), I('powah:crystal_niotic', 4)], deps=['aco'], xp=120,
      table='energia_avancada', sub=('Tiers: Blazing & Niotic', 'Tiers: Blazing & Niotic'))
    q(c, 'spirited_nitro', 5, 7, ('Spirited & Nitro', 'Spirited & Nitro'),
      ['O topo do Powah: &eEsmeraldas&r viram &eSpirited Crystal&r; &eNether Star + Redstone Blocks + Blazing Crystal&r fazem &eNitro Crystal&r!',
       'No tier Nitro, até um Thermo Generator ou Energizing Rod entrega números absurdos.'],
      ['The top of Powah: &eEmeralds&r become &eSpirited Crystal&r; &eNether Star + Redstone Blocks + Blazing Crystal&r craft &eNitro Crystal&r!',
       'At Nitro tier, even a single Thermo Generator or Energizing Rod delivers huge numbers.'],
      [I('powah:crystal_spirited', 2), I('powah:crystal_nitro', 4)], deps=['blazing_niotic'], xp=250,
      shape='hexagon', size=1.3, table='energia_avancada', sub=('Topo do Powah', 'Top of Powah'))
    q(c, 'powah_reactor', 0, 7, ('Powah Reactor', 'Powah Reactor'),
      ['Faça &e36 blocos&r do Powah Reactor (de qualquer tier) e clique no chão: ele monta sozinho um reator &e3x4x3&r!',
       'Queima &eUraninite&r e melhora muito se você alimentar também com carvão, redstone, água e gelo seco/gelo azul.'],
      ['Craft &e36 Powah Reactor blocks&r (any tier) and place one: it auto-builds a &e3x4x3&r multiblock!',
       'Burns &eUraninite&r and boosts output dramatically when also fed coal, redstone, water and ice/dry ice.'],
      [I('powah:reactor_starter', 36)], deps=['orb'], xp=120, table='energia_avancada',
      sub=('Multibloco 3x4x3 automático', 'Auto-building 3x4x3 reactor'))
    q(c, 'ender_cell', -2.5, 7, ('Ender Cell & Ender Gate', 'Ender Cell & Ender Gate'),
      ['A &eEnder Cell&r guarda energia na nuvem por canais; o &eEnder Gate&r encaixa direto num bloco sem ocupar espaço de cabo!',
       'Clique com Energy Cells ou baterias dentro da GUI da Ender Cell para somar capacidade ao canal.'],
      ['The &eEnder Cell&r stores cloud power per channel; the &eEnder Gate&r snaps right onto a block face with zero cable clutter!',
       'Insert Energy Cells or batteries in the Ender Cell GUI to add capacity to a channel.'],
      [I('powah:ender_cell_starter'), I('powah:ender_gate_starter')], deps=['flux'], optional=True,
      table='energia_avancada', sub=('Rede sem fio compacta', 'Compact wireless power'))
    q(c, 'medidor', -5, 2.5, ('Medidor de Energia', 'Energy Meter'),
      ['O &eEnergy Meter&r mede exatamente quantos &eFE/t&r passam por um cabo — ótimo para diagnosticar gargalos em fábricas e reatores!'],
      ['The &eEnergy Meter&r measures the exact &eFE/t&r flowing through a line — great for spotting bottlenecks in factories and reactors!'],
      [I('energymeter:meter')], deps=['cabos'], optional=True, sub=('Diagnóstico de FE/t', 'FE/t diagnostics'))

    # ================= Mekanism: processamento =================
    c = chapter(
        'processamento', '&dMekanism: Minérios em Dobro', '&dMekanism: Double Your Ores',
        'mekanism:enrichment_chamber', 7, group='tecnologia',
        sub=('Ósmio, aço e processamento 2x → 3x', 'Osmium, steel and 2x → 3x ore processing'),
    )
    link(c, 'energia/inicio', 2.5, -2.5)
    q(c, 'osmio', 0, 0, ('Ósmio', 'Osmium'),
      ['O ósmio é o metal principal do &eMekanism&r. Ele aparece no deepslate (minério do ATO).', 'Qualquer lingote de ósmio serve.'],
      ['Osmium is the core metal of &eMekanism&r. It is found in the deepslate layer (ATO ore).', 'Any osmium ingot counts.'],
      [T('c:ingots/osmium', 16, 'mekanism:ingot_osmium')], shape='pentagon', size=1.5, xp=60,
      items=[('minecraft:redstone', 32)], sub=('Metal base do Mekanism', 'Core Mekanism metal'))
    q(c, 'infuser', 2.5, 0, ('Metallurgic Infuser', 'Metallurgic Infuser'),
      ['A primeira máquina do Mekanism: mistura metais com carvão, redstone e outros. Precisa de energia.',
       '&aDica:&r passe carvão, redstone ou diamante na Enrichment Chamber depois para render &e8x mais&r no Infuser!'],
      ['The first Mekanism machine: infuses metals with coal, redstone and more. It needs power.',
       '&aTip:&r run coal, redstone or diamond through an Enrichment Chamber later for &e8x more&r infuse value!'],
      [I('mekanism:metallurgic_infuser')], deps=['osmio', 'energia/inicio'], xp=60,
      items=[('mekanism:enriched_redstone', 16)], sub=('Primeira máquina', 'First machine'))
    q(c, 'aco', 5, -1.5, ('Aço', 'Steel'),
      ['Ferro + carvão no Infuser = ferro enriquecido; passe com carvão de novo e derreta = &eaço&r. Você vai precisar de muito.'],
      ['Iron + coal in the Infuser = enriched iron; infuse with coal again and smelt = &esteel&r. You will need lots of it.'],
      [T('c:ingots/steel', 16, 'mekanism:ingot_steel')], deps=['infuser'], sub=('Base das máquinas', 'Machine backbone'))
    q(c, 'circuito', 5, 1.5, ('Circuito básico', 'Basic circuit'),
      ['Ósmio + redstone no Infuser = liga infundida; com ela, faça os circuitos básicos.'],
      ['Osmium + redstone in the Infuser = infused alloy; use it to make basic circuits.'],
      [I('mekanism:basic_control_circuit', 4)], deps=['infuser'], items=[('mekanism:basic_control_circuit', 4)],
      sub=('Tier 1 de circuitos', 'Tier 1 circuits'))
    q(c, 'casing', 7.5, 0, ('Steel Casing', 'Steel Casing'),
      ['A carcaça de aço é a base de quase todas as máquinas do Mekanism.'],
      ['The steel casing is the base of almost every Mekanism machine.'],
      [I('mekanism:steel_casing', 2)], deps=['aco', 'circuito'], xp=60, sub=('Chassi padrão', 'Standard machine frame'))
    q(c, 'enrichment', 10, 0, rec('Enrichment Chamber', 'Enrichment Chamber'),
      ['&eDobra os minérios&r (ou 3 minérios brutos → 4 pós) e também enriquece carvão/redstone/diamante para o Infuser render 8x mais!',
       'Coloque-a entre a mineração e a fornalha.'],
      ['&eDoubles ores&r (or 3 raw ores → 4 dusts) and enriches coal/redstone/diamond for 8x Infuser yield!',
       'Put it between your mining and your furnace.'],
      [I('mekanism:enrichment_chamber')], deps=['casing'], xp=120, size=1.3, items=[('minecraft:raw_iron', 16)],
      sub=('2x minérios + enriquecimento', '2x ores + enriching'))
    q(c, 'smelter', 12.5, -1.5, ('Energized Smelter', 'Energized Smelter'),
      ['Uma fornalha elétrica, rápida e sem combustível. Ligue logo depois da Enrichment Chamber.'],
      ['An electric furnace: fast and fuel-free. Put it right after the Enrichment Chamber.'],
      [I('mekanism:energized_smelter')], deps=['enrichment'], sub=('Fornalha elétrica', 'Electric furnace'))
    q(c, 'purification', 12.5, 1.5, ('Triplicando', 'Tripling'),
      ['A &ePurification Chamber&r usa oxigênio para tirar &e3 lingotes&r por minério (ligada a um Crusher → Enrichment → Smelter).'],
      ['The &ePurification Chamber&r uses oxygen to get &e3 ingots&r per ore (fed into Crusher → Enrichment → Smelter).'],
      [I('mekanism:purification_chamber')], deps=['enrichment'], xp=120,
      items=[('mekanism:basic_chemical_tank', 1), ('alltheores:raw_osmium', 16)], sub=('Processamento 3x', '3x ore processing'))
    q(c, 'configurator', 10, 2.5, ('Configurator', 'Configurator'),
      ['&bShift + clique&r com o Configurator muda os lados de entrada/saída de cabos e tubos. Com &bShift + scroll&r, alterne entre itens, fluidos, energia, químicos e rotação.'],
      ['&bShift + click&r with the Configurator changes cable/pipe pull and push modes. &bShift + scroll&r switches modes (items, fluids, energy, chemicals, rotate).'],
      [I('mekanism:configurator')], deps=['casing'], sub=('Chave universal Mekanism', 'Mekanism multi-wrench'))
    q(c, 'crusher', 10, -2.5, ('Crusher & Bio Fuel', 'Crusher & Bio Fuel'),
      ['O &eCrusher&r tritura clumps em dirty dusts (parte do processo 3x+) e transforma plantas, sementes e comida em &eBio Fuel&r — base para o gerador de &eEtileno&r!'],
      ['The &eCrusher&r grinds clumps into dirty dusts (needed for 3x+) and turns plants, seeds and food into &eBio Fuel&r — the base for &eEthylene&r power!'],
      [I('mekanism:crusher')], deps=['casing'], xp=60, sub=('Tritura clumps e gera Bio Fuel', 'Grinds clumps & makes Bio Fuel'))
    q(c, 'disassembler', 7.5, -2.5, ('Atomic Disassembler', 'Atomic Disassembler'),
      ['Ferramenta elétrica multifunção do Mekanism: substitui picareta, pá, machado e enxada, com modos de velocidade e vein-mine próprios (&bShift + clique direito&r).'],
      ['Mekanism\'s all-in-one electric multi-tool: replaces pickaxe, shovel, axe and hoe, with selectable speed and vein modes (&bShift + right-click&r).'],
      [I('mekanism:atomic_disassembler')], deps=['casing'], xp=120, optional=True, sub=('Multi-ferramenta a FE', 'FE multi-tool'))

    # ================= Mekanism: avançado =================
    c = chapter(
        'mekanism_avancado', '&dMekanism: Avançado', '&dMekanism: Advanced',
        'mekanism:chemical_injection_chamber', 8, group='tecnologia',
        sub=('Fábricas, Etileno, 4x/5x, QIO e MekaSuit', 'Factories, Ethylene, 4x/5x, QIO and MekaSuit'),
    )
    link(c, 'processamento/casing', -2.5, 0)
    q(c, 'circuito', 0, 0, ('Circuito avançado', 'Advanced circuit'),
      ['Liga reforçada (liga infundida + diamante no Infuser) leva aos &ecircuitos avançados&r e às máquinas melhores.'],
      ['Reinforced alloy (infused alloy + diamond in the Infuser) leads to &eadvanced circuits&r and better machines.'],
      [I('mekanism:advanced_control_circuit', 4)], deps=['processamento/casing'], shape='pentagon', size=1.5, xp=60,
      sub=('Tier 2 de circuitos', 'Tier 2 circuits'))
    q(c, 'upgrades', 2.5, -2, ('Upgrades', 'Upgrades'),
      ['&eSpeed Upgrades&r deixam as máquinas mais rápidas; &eEnergy Upgrades&r reduzem o gasto (e compensam a velocidade). Coloque até 8 de cada no slot de upgrade!'],
      ['&eSpeed Upgrades&r speed machines up; &eEnergy Upgrades&r cut power draw (offsetting Speed). Install up to 8 of each in the upgrade slot!'],
      [I('mekanism:upgrade_speed'), I('mekanism:upgrade_energy')], deps=['circuito'],
      items=[('mekanism:alloy_infused', 8)], sub=('Velocidade e eficiência', 'Speed & efficiency'))
    q(c, 'installer', 2.5, 2, ('Tier Installers', 'Tier Installers'),
      ['Os &eTier Installers&r transformam uma máquina comum numa &eFactory&r (3, 5, 7 ou 9 slots paralelos!) sem quebrar nada.'],
      ['&eTier Installers&r upgrade a regular machine into a &eFactory&r (3, 5, 7 or 9 parallel slots!) right in place.'],
      [I('mekanism:basic_tier_installer')], deps=['circuito'], sub=('Máquinas em paralelo', 'Parallel factories'))
    q(c, 'separador', 5, 0, ('Electrolytic Separator', 'Electrolytic Separator'),
      ['Separa água em &ehidrogênio&r e &eoxigênio&r. O oxigênio vai para a Purification Chamber; o hidrogênio abastece o Jetpack e o PRC (Etileno).'],
      ['Splits water into &ehydrogen&r and &eoxygen&r. Oxygen feeds the Purification Chamber; hydrogen fuels the Jetpack and the PRC (Ethylene).'],
      [I('mekanism:electrolytic_separator')], deps=['circuito'], xp=60, sub=('Água → H₂ + O₂', 'Water → H₂ + O₂'))
    q(c, 'jetpack', 7.5, -2, ('Jetpack a hidrogênio', 'Hydrogen jetpack'),
      ['O &eJetpack&r do Mekanism voa com hidrogênio, não com energia. Abasteça num &eChemical Tank&r cheio de hidrogênio.',
       'Ótimo para o Nether, já que o Flux não carrega jetpacks neste pack.'],
      ["Mekanism's &eJetpack&r flies on hydrogen, not energy. Fill it in a &eChemical Tank&r full of hydrogen.",
       'Great for the Nether, since Flux does not charge jetpacks in this pack.'],
      [I('mekanism:jetpack'), I('mekanism:basic_chemical_tank')], deps=['separador'], xp=60, sub=('Voo a hidrogênio', 'Hydrogen flight'))
    q(c, 'gas_gen', 7.5, 2, ('Energia de etileno', 'Ethylene power'),
      ['O &eGas-Burning Generator&r queima hidrogênio ou &eetileno&r.',
       'Com hidrogênio o separador gasta mais do que devolve — mas com &eEtileno&r (do PRC abaixo) gera milhares de FE/t facilmente!'],
      ['The &eGas-Burning Generator&r burns hydrogen or &eethylene&r.',
       'Hydrogen alone loses power to the separator — but &eEthylene&r (from the PRC below) produces thousands of FE/t easily!'],
      [I('mekanismgenerators:gas_burning_generator')], deps=['separador'], sub=('Melhor com etileno', 'Best on ethylene'))
    q(c, 'prc', 7.5, 4, ('PRC: Etileno & HDPE', 'PRC: Ethylene & HDPE'),
      ['A &ePressurized Reaction Chamber&r combina &eBio Fuel + Água + Hidrogênio&r para produzir gás &eEtileno&r (combustível excelente) e &eSubstrate&r.',
       'Passando Substrate + Etileno + Oxigênio de volta no PRC você fabrica &eHDPE Pellets&r, usados em itens avançados do Mekanism!'],
      ['The &ePressurized Reaction Chamber&r combines &eBio Fuel + Water + Hydrogen&r into &eEthylene&r gas (great fuel) and &eSubstrate&r.',
       'Running Substrate + Ethylene + Oxygen through another PRC makes &eHDPE Pellets&r for late-game Mekanism gear!'],
      [I('mekanism:pressurized_reaction_chamber')], deps=['gas_gen'], xp=120, sub=('Gera etileno e plástico HDPE', 'Makes ethylene & HDPE'))
    q(c, 'injecao', 10, 0, ('4x: Chemical Injection', '4x: Chemical Injection'),
      ['A &eChemical Injection Chamber&r com cloreto de hidrogênio tira &e4 lingotes&r por minério.',
       'O cloreto de hidrogênio vem do &eChemical Infuser&r (hidrogênio + cloro). O cloro sai da salmoura no Electrolytic Separator.'],
      ['The &eChemical Injection Chamber&r with hydrogen chloride gets &e4 ingots&r per ore.',
       'Hydrogen chloride comes from the &eChemical Infuser&r (hydrogen + chlorine). Chlorine comes from brine in the Electrolytic Separator.'],
      [I('mekanism:chemical_injection_chamber'), I('mekanism:chemical_infuser')], deps=['separador'], xp=120, size=1.3,
      items=[('mekanism:basic_chemical_tank', 2)], sub=('Processamento 4x', '4x ore processing'))
    q(c, 'dissolucao', 12.5, 0, ('5x: Dissolution', '5x: Dissolution'),
      ['O topo do processamento: &eChemical Dissolution Chamber&r (ácido sulfúrico) → &eChemical Washer&r → &eChemical Crystallizer&r.',
       'Resultado: &e5 lingotes&r por minério.'],
      ['The top of ore processing: &eChemical Dissolution Chamber&r (sulfuric acid) → &eChemical Washer&r → &eChemical Crystallizer&r.',
       'Result: &e5 ingots&r per ore.'],
      [I('mekanism:chemical_dissolution_chamber'), I('mekanism:chemical_washer'), I('mekanism:chemical_crystallizer')],
      deps=['injecao'], xp=250, size=1.3, shape='hexagon',
      items=[('mekanism:ingot_refined_obsidian', 4), ('mekanism:alloy_reinforced', 4)], sub=('Processamento 5x', '5x ore processing'))
    q(c, 'miner', 10, -2.5, ('Digital Miner', 'Digital Miner'),
      ['O &eDigital Miner&r minera só os minérios que você filtrar (ex.: tag &ec:ores&r), num raio grande, sem destruir a paisagem. Gasta bastante energia.'],
      ['The &eDigital Miner&r mines only the ores you filter for (e.g. tag &ec:ores&r) in a huge radius without scarring the terrain. Power-hungry.'],
      [I('mekanism:digital_miner')], deps=['upgrades'], xp=120,
      items=[('mekanism:upgrade_speed', 2), ('mekanism:upgrade_energy', 2)], sub=('Mineração seletiva por filtro', 'Filtered remote mining'))

    # Novas quests late-game Mekanism
    q(c, 'free_runners', 5, -2.5, ('Free Runners', 'Free Runners'),
      ['Botas elétricas que eliminam dano de queda e oferecem passo automático (tecla &bB&r alterna Regular / Safety / Disabled).'],
      ['Powered boots that negate fall damage and grant step-assist (press &bB&r to toggle Regular / Safety / Disabled).'],
      [I('mekanism:free_runners')], deps=['upgrades'], optional=True, sub=('Sem dano de queda', 'No fall damage'))
    q(c, 'induction', 10, 2.5, ('Induction Matrix', 'Induction Matrix'),
      ['Bateria multibloco escalável do Mekanism: carcaça de &eInduction Casing&r, duas &eInduction Ports&r (entrada/saída com Configurator) e &eCells + Providers&r dentro (capacidade e vazão).'],
      ['Mekanism\'s scalable multiblock battery: &eInduction Casing&r shell, two &eInduction Ports&r (in/out via Configurator) and &eCells + Providers&r inside (storage & transfer rate).'],
      [I('mekanism:induction_casing', 16), I('mekanism:induction_port', 2),
       I('mekanism:basic_induction_cell'), I('mekanism:basic_induction_provider')],
      deps=['gas_gen'], xp=120, optional=True, sub=('Bateria multibloco Mekanism', 'Mekanism multiblock battery'))
    q(c, 'fissao_sps', 12.5, 2.5, ('Fissão & SPS (Antimatéria)', 'Fission & SPS (Antimatter)'),
      ['Para energia limpa e simples, o &eJust Reactors&r é o caminho principal do pack.',
       'Mas a &eFission Reactor&r do Mekanism produz &ePolônio&r e &ePlutônio&r, que alimentam o &eSPS&r para gerar &eAntimatéria&r e liberar a MekaSuit e o QIO!',
       '&cAtenção:&r nunca deixe o reator de fissão do Mekanism ficar sem água ou ele derrete e libera radiação!'],
      ['For straightforward massive FE, &eJust Reactors&r is the pack\'s main path.',
       'Mekanism\'s &eFission Reactor&r produces &ePolonium&r and &ePlutonium&r, feeding the &eSPS&r for &eAntimatter&r, MekaSuit and QIO!',
       '&cWarning:&r never let a Mekanism Fission Reactor run dry of coolant or it melts down with radiation!'],
      [I('mekanismgenerators:fission_reactor_casing', 16), I('mekanism:sps_casing', 4)],
      deps=['dissolucao'], xp=250, optional=True, sub=('Polônio e Antimatéria', 'Polonium & Antimatter'))
    q(c, 'qio', 15, 1, ('QIO: Armazenamento Quântico', 'QIO: Quantum Storage'),
      ['O &eQIO&r armazena bilhões de itens sem canais, com acesso sem fio de qualquer dimensão pelo &ePortable QIO Dashboard&r!'],
      ['&eQIO&r stores billions of items with no channels, accessible wirelessly from any dimension with a &ePortable QIO Dashboard&r!'],
      [I('mekanism:qio_drive_array'), I('mekanism:qio_dashboard')], deps=['fissao_sps'], xp=250, optional=True,
      sub=('Armazenamento interdimensional', 'Cross-dimensional storage'))
    q(c, 'mekasuit', 15, 3.5, ('MekaSuit', 'MekaSuit'),
      ['A armadura definitiva do Mekanism: absorve dano com FE e aceita dezenas de módulos (visão noturna, voo, teleporte, alimentação).',
       '&cLembrete:&r como o Flux não carrega a MekaSuit neste pack, carregue baterias de reserva ou o &eAcumulador de Bolso&r!'],
      ['Mekanism\'s endgame armor: absorbs damage with FE and installs dozens of modules (night vision, flight, feeding, jetpack).',
       '&cReminder:&r Flux does not wirelessly charge the MekaSuit in this pack — bring spare batteries or a &ePocket Accumulator&r!'],
      [I('mekanism:mekasuit_helmet'), I('mekanism:mekasuit_bodyarmor'),
       I('mekanism:mekasuit_pants'), I('mekanism:mekasuit_boots')],
      deps=['fissao_sps'], xp_levels=10, shape='gear', size=1.3, optional=True, sub=('Armadura modular endgame', 'Endgame modular armor'))

    # ================= Create =================
    c = chapter(
        'create', '&6Create: Automação & Logística', '&6Create: Automation & Logistics',
        'create:cogwheel', 9, group='tecnologia',
        sub=('Engrenagens, vapor, Create 6 e Enchantment Industry', 'Cogs, steam, Create 6 logistics & Enchantment Industry'),
    )
    link(c, 'primeiros_passos/andesite', -2.5, 0)
    link(c, 'energia/alternator', 10, 4.5)
    q(c, 'engrenagens', 0, 0, ('Engrenagens e óculos', 'Cogs and goggles'),
      ['Engrenagens passam rotação; a engrenagem grande muda a velocidade. Os &eóculos do engenheiro&r mostram velocidade e stress.',
       '&aDica:&r segure &bW&r em cima de qualquer peça do Create no inventário ou EMI para abrir o tutorial animado (&ePonder&r)!'],
      ["Cogs pass rotation along; large cogs change the speed. The &eEngineer's Goggles&r show speed and stress.",
       '&aTip:&r hold &bW&r over any Create item in your inventory or EMI to watch its interactive &ePonder&r tutorial!'],
      [I('create:cogwheel', 8), I('create:large_cogwheel', 2), I('create:goggles')],
      deps=['primeiros_passos/andesite'], shape='pentagon', size=1.5, xp=60, items=[('create:shaft', 16)],
      sub=('Segure W para Ponder!', 'Hold W to Ponder!'))
    q(c, 'esteira', 2.5, -2, ('Esteiras e depósitos', 'Belts and depots'),
      ['A &eesteira&r leva itens entre máquinas. O &eDepot&r segura um item para a prensa ou outra máquina trabalhar.'],
      ['&eBelts&r carry items between machines. The &eDepot&r holds an item for a press or other machine to work on.'],
      [I('create:belt_connector', 4), I('create:depot')], deps=['engrenagens'], items=[('create:belt_connector', 8)],
      sub=('Transporte cinético', 'Kinetic transport'))
    q(c, 'moinho', 2.5, 2, ('Moer e lavar', 'Milling and washing'),
      ['O &eMillstone&r mói itens. Um &eEncased Fan&r soprando através de água &elava&r itens; através de lava, &efunde&r; através de fogo de alma, &eassombra&r.'],
      ['The &eMillstone&r grinds items. An &eEncased Fan&r blowing through water &ewashes&r items; through lava it &esmelts&r; through soul fire it &ehaunts&r.'],
      [I('create:millstone'), I('create:encased_fan')], deps=['engrenagens'], sub=('Lavagem e assombração', 'Bulk washing & haunting'))
    q(c, 'crushing', 5, 2, ('Crushing Wheels', 'Crushing Wheels'),
      ['Duas &eCrushing Wheels&r transformam minério bruto em minério triturado, com chance de extra e XP.',
       'Lave o minério triturado com o ventilador para ganhar pepitas a mais: rende mais do que fundir direto.'],
      ['Two &eCrushing Wheels&r turn raw ore into crushed ore, with a chance of extras and XP.',
       'Wash crushed ore with a fan for bonus nuggets: better yield than smelting directly.'],
      [I('create:crushing_wheel', 2), I('create:crushed_raw_iron', 8)], deps=['moinho'], xp=120,
      items=[('minecraft:raw_gold', 16), ('minecraft:raw_copper', 16)], sub=('Trituração avançada', 'Advanced crushing'))
    q(c, 'latao', 5, -2, ('Latão', 'Brass'),
      ['Misture cobre e zinco num &eBasin&r com um &eMechanical Mixer&r em cima e um &eBlaze Burner&r embaixo.',
       'O Blaze Burner vazio é carregado clicando num blaze com ele.'],
      ['Mix copper and zinc in a &eBasin&r with a &eMechanical Mixer&r above and a &eBlaze Burner&r below.',
       'Fill an empty Blaze Burner by clicking a blaze with it.'],
      [I('create:mechanical_mixer'), I('create:basin'), I('create:blaze_burner'), T('c:ingots/brass', 16, 'create:brass_ingot')],
      deps=['esteira'], xp=120, items=[('create:electron_tube', 4)], sub=('Era do Latão', 'The Brass Age'))
    q(c, 'mecanismo', 7.5, -2, ('Mecanismo de precisão', 'Precision mechanism'),
      ['O &emecanismo de precisão&r é feito numa linha de montagem com deployers. Ele libera as peças de latão do Create.'],
      ['The &eprecision mechanism&r is made on a sequenced assembly line with deployers. It unlocks Create brass parts.'],
      [I('create:precision_mechanism', 4), I('create:deployer')], deps=['latao'], xp=120,
      items=[('create:precision_mechanism', 3)], sub=('Montagem sequencial', 'Sequenced assembly'))
    q(c, 'braco', 10, -2, ('Braço mecânico', 'Mechanical arm'),
      ['O &eMechanical Arm&r pega itens de um lugar e coloca em outro: ótimo para alimentar máquinas e depósitos.'],
      ['The &eMechanical Arm&r moves items from one spot to another: great for feeding machines and depots.'],
      [I('create:mechanical_arm')], deps=['mecanismo'], sub=('Braço robótico', 'Robotic arm'))
    q(c, 'farm', 2.5, 4.5, ('Farm automática', 'Automatic farm'),
      ['Uma &eMechanical Harvester&r numa estrutura que se move colhe plantações sozinha. Uma &eMechanical Drill&r faz o mesmo com pedra.'],
      ['A &eMechanical Harvester&r on a moving contraption harvests crops by itself. A &eMechanical Drill&r does the same with stone.'],
      [I('create:mechanical_harvester'), I('create:mechanical_drill')], deps=['engrenagens'], sub=('Contrapções móveis', 'Moving contraptions'))
    q(c, 'motor', 10, 2, ('Motor elétrico', 'Electric motor'),
      ['O &eElectric Motor&r (Crafts & Additions) faz o contrário do Alternator: usa FE para gerar rotação, sem rodas.'],
      ['The &eElectric Motor&r (Crafts & Additions) does the opposite of the Alternator: it turns FE into rotation, no wheels needed.'],
      [I('createaddition:electric_motor')], deps=['mecanismo', 'energia/alternator'], xp=60, sub=('FE → Rotação', 'FE → Rotation'))
    q(c, 'vapor', 12.5, 0, ('Motor a vapor', 'Steam engine'),
      ['Um &eFluid Tank&r com Blaze Burners embaixo vira caldeira; o &eSteam Engine&r em cima dá muita força. É a energia forte do Create.'],
      ['A &eFluid Tank&r with Blaze Burners below becomes a boiler; a &eSteam Engine&r on it gives lots of stress. Create\'s big power source.'],
      [I('create:steam_engine'), I('create:fluid_tank', 4)], deps=['braco', 'motor'], xp=250, size=1.3, shape='hexagon',
      items=[('create:mechanical_pump', 2), ('create:fluid_pipe', 16), ('create:blaze_burner', 1)],
      sub=('Energia máxima do Create', 'Max Create stress'))

    # Novas quests Create 6 Logística + Enchantment Industry + Trens
    q(c, 'packager', 5, -4.5, ('Create 6: Packager & Papelão', 'Create 6: Packager & Cardboard'),
      ['O &eCreate 6&r trouxe um sistema inteiro de logística por &epacotes&r!',
       'O &ePackager&r encostado num baú ou &eItem Vault&r empacota itens em caixas endereçadas e desempacota na chegada.'],
      ['&eCreate 6&r brings a complete &epackage-based&r logistics system!',
       'A &ePackager&r on a chest or &eItem Vault&r packs items into addressed boxes and unpacks them on arrival.'],
      [I('create:packager'), I('create:cardboard', 4)], deps=['esteira'], xp=60, sub=('Logística do Create 6', 'Create 6 logistics'))
    q(c, 'frogport', 7.5, -4.5, ('Chain Conveyor & Frogport', 'Chain Conveyor & Frogport'),
      ['Ligue dois &eChain Conveyors&r com correntes para criar teleféricos de pacotes pela fábrica — que também carregam rotação!',
       'Os &ePackage Frogports&r pegam e enviam pacotes conforme o endereço configurado.'],
      ['Connect two &eChain Conveyors&r with chains to build overhead package zip-lines — they transfer rotation too!',
       '&ePackage Frogports&r grab and dispatch packages matching their configured address.'],
      [I('create:chain_conveyor', 2), I('create:package_frogport')], deps=['packager'], xp=120,
      sub=('Correio aéreo de fábrica', 'Overhead factory mail'))
    q(c, 'stock_network', 10, -4.5, ('Stock Link & Stock Ticker', 'Stock Link & Stock Ticker'),
      ['Coloque &eStock Links&r nos seus Packagers para conectar todo o estoque numa rede.',
       'Com um &eStock Ticker&r (e um mob ou Blaze Burner do lado), você pede qualquer item da base e ele chega de Frogport na sua mão!'],
      ['Put &eStock Links&r on your Packagers to unify your storage into one network.',
       'With a &eStock Ticker&r (and a mob or Blaze Burner beside it), request any item in your base and watch it arrive by Frogport!'],
      [I('create:stock_link'), I('create:stock_ticker')], deps=['frogport', 'latao'], xp=120,
      sub=('Rede de estoque do Create', 'Create stock network'))
    q(c, 'factory_gauge', 12.5, -4.5, ('Factory Gauge', 'Factory Gauge'),
      ['O &eFactory Gauge&r monitora o estoque da rede e dispara receitas automáticas em máquinas ou crafters quando algum item cai abaixo do limite — autocrafting 100% Create!'],
      ['The &eFactory Gauge&r watches your stock network and triggers automatic recipes on machines or crafters whenever an item drops below your target — pure Create autocrafting!'],
      [I('create:factory_gauge')], deps=['stock_network'], xp=120, optional=True,
      sub=('Autocrafting nativo do Create', 'Native Create autocrafting'))
    q(c, 'trens', 5, 4.5, ('Trens do Create', 'Create Trains'),
      ['Monte trilhos (&eTrain Tracks&r) e estações (&eTrain Station&r) para transportar itens, fluidos e amigos entre bases distantes — trens funcionam até em chunks descarregados!'],
      ['Lay &eTrain Tracks&r and &eTrain Stations&r to haul items, fluids and friends between distant bases — trains even run through unloaded chunks!'],
      [I('create:track', 16), I('create:track_station')], deps=['latao'], optional=True,
      sub=('Transporte de longa distância', 'Long-distance haulage'))
    q(c, 'enchant_industry', 7.5, 4.5, ('Create: Enchantment Industry', 'Create: Enchantment Industry'),
      ['Converte XP em fluido líquido para encantar em escala industrial!',
       'Use o &eBlaze Enchanter&r para encantar itens e o &ePrinter&r para duplicar livros encantados gastando XP líquido!'],
      ['Turns XP into a liquid for industrial-scale enchanting!',
       'Use the &eBlaze Enchanter&r to enchant gear and the &ePrinter&r to copy enchanted books using liquid XP!'],
      [I('create_enchantment_industry:blaze_enchanter'), I('create_enchantment_industry:printer')],
      deps=['latao'], xp=120, optional=True, sub=('XP líquido e cópia de livros', 'Liquid XP & book printing'))

    # ================= Industrial Foregoing (NOVO) =================
    c = chapter(
        'industrial', '&bIndustrial Foregoing', '&bIndustrial Foregoing',
        'industrialforegoing:machine_frame_pity', 10, group='tecnologia',
        sub=('Plástico, fazendas, mobs e Laser Drill', 'Plastic, farms, mob automation and Laser Drill'),
    )
    q(c, 'plastico', 0, 0, ('Látex & Plástico', 'Latex & Plastic'),
      ['Quase tudo no &eIndustrial Foregoing&r começa com &ePlástico&r.',
       'Coloque um &eFluid Extractor&r encostado num tronco de acácia (rende mais!), leve o látex para a &eLatex Processing Unit&r com água para fazer borracha e derreta na fornalha!'],
      ['Almost everything in &eIndustrial Foregoing&r starts with &ePlastic&r.',
       'Place a &eFluid Extractor&r facing an acacia log (best yield!), pipe latex + water into a &eLatex Processing Unit&r for dry rubber, then smelt it!'],
      [I('industrialforegoing:fluid_extractor'), I('industrialforegoing:latex_processing_unit'),
       I('industrialforegoing:plastic', 8)], shape='pentagon', size=1.5, xp=60,
      items=[('industrialforegoing:plastic', 8)], sub=('Início do mod', 'Where the mod begins'))
    q(c, 'dissolution', 2.5, 0, ('Dissolution Chamber & Frames', 'Dissolution Chamber & Frames'),
      ['A &eDissolution Chamber&r mistura itens e fluidos para criar upgrades e os &eMachine Frames&r mais altos (Simple → Advanced → Supreme).'],
      ['The &eDissolution Chamber&r blends items and fluids to craft upgrades and higher &eMachine Frames&r (Simple → Advanced → Supreme).'],
      [I('industrialforegoing:machine_frame_pity'), I('industrialforegoing:dissolution_chamber'),
       I('industrialforegoing:machine_frame_simple')], deps=['plastico'], xp=120, sub=('Fábrica de peças', 'Component crafter'))
    q(c, 'fazenda_if', 2.5, -2.5, ('Plant Sower & Gatherer', 'Plant Sower & Gatherer'),
      ['O &ePlant Sower&r planta e o &ePlant Gatherer&r colhe automaticamente (árvores, trigo e até sementes do Mystical Agriculture) gerando também &eSludge&r!'],
      ['The &ePlant Sower&r plants and the &ePlant Gatherer&r harvests automatically (trees, crops and even Mystical Agriculture seeds)!'],
      [I('industrialforegoing:plant_sower'), I('industrialforegoing:plant_gatherer')], deps=['plastico'], xp=60,
      sub=('Colheita automática', 'Automated farming'))
    q(c, 'hydroponic', 5, -2.5, ('Hydroponic Bed', 'Hydroponic Bed'),
      ['A &eHydroponic Bed&r cultiva plantas em alta velocidade com água, FE e (opcionalmente) Ether Gas — excelente para acelerar sementes raras do Mystical Agriculture!',
       'A &eSimulated Hydroponic Bed&r faz simulações ainda mais rápidas sem lag de crescimento no mundo.'],
      ['The &eHydroponic Bed&r grows crops at high speed using water, FE and (optionally) Ether Gas — awesome for rare Mystical Agriculture seeds!',
       'The &eSimulated Hydroponic Bed&r simulates growth with even higher speed and zero world-tick lag.'],
      [I('industrialforegoing:hydroponic_bed')], deps=['fazenda_if', 'dissolution'], xp=120,
      sub=('Crescimento turbo de sementes', 'Turbo crop growth'))
    q(c, 'pink_slime', 5, 0, ('Pink Slime & Liquid Meat', 'Pink Slime & Liquid Meat'),
      ['A &eMob Slaughter Factory&r converte mobs em &eLiquid Meat&r (para o Meat Feeder) e &ePink Slime&r — essencial para o &eAdvanced Machine Frame&r!'],
      ['The &eMob Slaughter Factory&r turns mobs into &eLiquid Meat&r (for the Meat Feeder) and &ePink Slime&r — required for &eAdvanced Machine Frames&r!'],
      [I('industrialforegoing:mob_slaughter_factory'), I('industrialforegoing:pink_slime_ingot')],
      deps=['dissolution'], xp=120, sub=('Desbloqueia tier Advanced', 'Unlocks Advanced tier'))
    q(c, 'mob_crusher', 5, 2.5, ('Mob Crusher & Duplicator', 'Mob Crusher & Duplicator'),
      ['O &eMob Crusher&r elimina mobs na área coletando loot e &eEssence&r (XP líquido).',
       'O &eMob Duplicator&r usa Essence + uma &eMob Imprisonment Tool&r para clonar qualquer mob capturado!'],
      ['The &eMob Crusher&r kills mobs in an area, collecting drops and &eEssence&r (liquid XP).',
       'The &eMob Duplicator&r spends Essence + a &eMob Imprisonment Tool&r to clone any captured mob!'],
      [I('industrialforegoing:mob_crusher'), I('industrialforegoing:mob_duplicator')],
      deps=['dissolution'], xp=120, sub=('Farm e clonagem de mobs', 'Mob killing & cloning'))
    q(c, 'desencantador', 2.5, 2.5, ('Enchantment Extractor', 'Enchantment Extractor'),
      ['Desencantamento 100% automático: coloque itens encantados (ex.: de farm de mobs ou Apotheosis) + livros comuns e ele separa cada encantamento em um livro novo!'],
      ['Fully automated disenchanting: feed enchanted gear (from mob farms or Apotheosis) + plain books and it strips every enchantment onto books!'],
      [I('industrialforegoing:enchantment_extractor')], deps=['dissolution'], xp=60, optional=True,
      sub=('Desencanta automaticamente', 'Auto-disenchanter'))
    q(c, 'laser_ore', 7.5, -1.5, ('Ore Laser Drill', 'Ore Laser Drill'),
      ['Gera minérios do vazio usando só energia! Coloque um &eOre Laser Base&r cercado por &eLaser Drills&r (com &eLaser Lenses&r coloridas para focar minérios específicos).'],
      ['Generates ores from thin air using just FE! Surround an &eOre Laser Base&r with &eLaser Drills&r (and colored &eLaser Lenses&r to target specific ores).'],
      [I('industrialforegoing:ore_laser_base'), I('industrialforegoing:laser_drill', 2)],
      deps=['pink_slime'], xp=120, sub=('Mineração infinita no vazio', 'Infinite void mining'))
    q(c, 'ether_gas', 7.5, 1.5, ('Stasis Chamber & Ether Gas', 'Stasis Chamber & Ether Gas'),
      ['O &eStasis Chamber&r congela qualquer mob em cima dele — até um &eWither&r!',
       'Coloque um &eFluid Laser Base&r com &ePurple Lens&r acima do Wither congelado para extrair &eEther Gas&r e fabricar o &eSupreme Machine Frame&r!'],
      ['The &eStasis Chamber&r freezes any mob above it — even a &eWither&r!',
       'Place a &eFluid Laser Base&r with a &ePurple Lens&r above the frozen Wither to harvest &eEther Gas&r and craft the &eSupreme Machine Frame&r!'],
      [I('industrialforegoing:stasis_chamber'), I('industrialforegoing:fluid_laser_base'),
       I('industrialforegoing:machine_frame_supreme')],
      deps=['pink_slime'], xp=250, shape='hexagon', size=1.3, sub=('Tier Supreme', 'Supreme tier'))

    # ================= Just Dire Things (NOVO) =================
    c = chapter(
        'just_dire', '&3Just Dire Things', '&3Just Dire Things',
        'justdirethings:gooblock_tier1', 11, group='tecnologia',
        sub=('Goos, ferramentas evolutivas, automação e Time Wand', 'Goos, upgradeable gear, automation & Time Wand'),
    )
    q(c, 'goo1', 0, 0, ('Primogel Goo & Ferricore', 'Primogel Goo & Ferricore'),
      ['No &eJust Dire Things&r, blocos de &eGoo&r transformam blocos comuns colocados encostados neles em minérios especiais!',
       'Comece com &ePrimogel Goo&r + bloco de ferro para criar &eFerricore&r (alimente a Goo com açúcar/redstone quando ela ficar sem carga).'],
      ['In &eJust Dire Things&r, &eGoo&r blocks transform adjacent vanilla blocks into special ores!',
       'Start with &ePrimogel Goo&r + iron blocks to make &eFerricore&r (feed the Goo when it runs out of charge).'],
      [I('justdirethings:gooblock_tier1'), I('justdirethings:ferricore_ingot', 4)],
      shape='pentagon', size=1.5, xp=60, sub=('Tier 1: Ferricore', 'Tier 1: Ferricore'))
    q(c, 'goo2', 2.5, 0, ('Blazebloom Goo & Blazegold', 'Blazebloom Goo & Blazegold'),
      ['&eBlazebloom Goo&r transforma blocos de ouro em &eBlazegold&r — material de ferramentas que fundem minérios automaticamente e suportam mais habilidades!'],
      ['&eBlazebloom Goo&r turns gold blocks into &eBlazegold&r — unlocking auto-smelting tools and stronger abilities!'],
      [I('justdirethings:gooblock_tier2'), I('justdirethings:blazegold_ingot', 4)], deps=['goo1'], xp=60,
      sub=('Tier 2: Blazegold', 'Tier 2: Blazegold'))
    q(c, 'goo3', 5, 0, ('Voidshimmer Goo & Celestigem', 'Voidshimmer Goo & Celestigem'),
      ['&eVoidshimmer Goo&r transforma blocos de diamante em &eCelestigem&r: ferramentas e armaduras alimentadas por FE (nunca quebram!).'],
      ['&eVoidshimmer Goo&r converts diamond blocks into &eCelestigem&r: FE-powered tools and armor that never break!'],
      [I('justdirethings:gooblock_tier3'), I('justdirethings:celestigem', 4)], deps=['goo2'], xp=120,
      sub=('Tier 3: Celestigem', 'Tier 3: Celestigem'))
    q(c, 'goo4', 7.5, 0, ('Shadowpulse Goo & Eclipse Alloy', 'Shadowpulse Goo & Eclipse Alloy'),
      ['O topo das Goos: &eShadowpulse Goo&r cria &eEclipse Alloy&r (de Netherite) — o tier mais forte do mod, com voo criativo na armadura e mineração em área!'],
      ['The pinnacle of Goo: &eShadowpulse Goo&r turns Netherite into &eEclipse Alloy&r — unlocking creative flight on armor and huge area mining!'],
      [I('justdirethings:gooblock_tier4'), I('justdirethings:eclipsealloy_ingot', 2)], deps=['goo3'], xp=250,
      shape='hexagon', size=1.3, sub=('Tier 4: Eclipse Alloy', 'Tier 4: Eclipse Alloy'))
    q(c, 'time_wand', 10, 0, ('Time Crystal & Time Wand', 'Time Crystal & Time Wand'),
      ['Deixe um bloco de &eTime Crystal&r absorver energia no Overworld, Nether e End para cultivar &eTime Crystals&r.',
       'A &eTime Wand&r acelera máquinas com FE + Time Fluid (a prima recarregável do Time in a Bottle!).'],
      ['Charge a &eTime Crystal&r block across Overworld, Nether and End to grow &eTime Crystals&r.',
       'The &eTime Wand&r tick-accelerates machines using FE + Time Fluid (the rechargeable cousin of Time in a Bottle!).'],
      [I('justdirethings:time_crystal', 4), I('justdirethings:time_wand')], deps=['goo4'], xp_levels=5,
      sub=('Aceleração recarregável', 'Rechargeable tick-boost'))
    q(c, 'automacao_dire', 2.5, -2.5, ('Máquinas de Automação Dire', 'Dire Automation Blocks'),
      ['O mod tem blocos super precisos para automatizar qualquer mod: &eBlock Breaker&r, &eBlock Placer&r, &eClicker&r (simula clique com ferramentas!) e &eItem Collector&r.',
       'Perfeitos para automatizar as próprias Goos!'],
      ['Precision utility blocks to automate any mod: &eBlock Breaker&r, &eBlock Placer&r, &eClicker&r (simulates clicks with tools!) and &eItem Collector&r.',
       'Ideal for automating the Goo blocks themselves!'],
      [I('justdirethings:blockbreakert1'), I('justdirethings:blockplacert1'),
       I('justdirethings:clickert1'), I('justdirethings:itemcollector')], deps=['goo1'], xp=60,
      sub=('Breaker, Placer, Clicker e Coletor', 'Breaker, Placer, Clicker & Collector'))
    q(c, 'combustivel_dire', 2.5, 2.5, ('Gerador & Fuel Canister', 'Generator & Fuel Canister'),
      ['Os combustíveis do Just Dire Things (Primal Coal até Eclipse Ember) queimam por muito tempo. Guarde-os no &eFuel Canister&r ou gere FE no &eSimple Generator&r!'],
      ['Just Dire Things fuels (Primal Coal up to Eclipse Ember) burn for ages. Store them in a &eFuel Canister&r or burn them in a &eSimple Generator&r!'],
      [I('justdirethings:generatort1'), I('justdirethings:fuel_canister')], deps=['goo1'], optional=True,
      sub=('Combustíveis superdensos', 'Super-dense fuels'))
    q(c, 'portal_gun', 7.5, -2.5, ('Portal Gun', 'Portal Gun'),
      ['Abra dois portais azuis/laranjas para atravessar sua base instantaneamente — funciona até entre dimensões na versão avançada!'],
      ['Shoot linked portals to hop across your base instantly — the upgraded version even works across dimensions!'],
      [I('justdirethings:portalgun')], deps=['goo3'], xp=120, optional=True, sub=('Portais instantâneos', 'Instant portals'))
