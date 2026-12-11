"""Grupo: Armazenamento & Logística (armazenamento, ae2_autocrafting, logistica)."""
from . import C, I, chapter, link, q, rec


def register():
    # ================= Armazenamento =================
    c = chapter(
        'armazenamento', '&9Armazenamento & AE2 Básico', '&9Storage & Basic AE2',
        'ae2:terminal', 12, group='armazenamento_logistica',
        sub=('Gavetas e sua primeira rede digital ME', 'Drawers and your first digital ME network'),
    )
    link(c, 'energia/inicio', 5, 0.5)

    q(c, 'gaveta', 0, 0, ('Gavetas', 'Drawers'),
      ['As gavetas do &eFunctional Storage&r guardam milhares de unidades de um item só. Ótimas para minérios, pedra e itens de farm.'],
      ['&eFunctional Storage&r drawers hold thousands of a single item. Great for ores, stone and farm drops.'],
      [I('functionalstorage:oak_1', 4)], shape='pentagon', size=1.5, items=[('functionalstorage:oak_1', 4)],
      sub=('Functional Storage', 'Functional Storage'))
    q(c, 'controller', 2.5, 0, ('Storage Controller', 'Storage Controller'),
      ['Junta todas as gavetas vinculadas (use a &eLinking Tool&r): você coloca e tira itens de todas pelo controlador.',
       'Depois, basta encostar um &eStorage Bus&r do AE2 nele para ver tudo na rede digital!'],
      ['Links all bound drawers (use the &eLinking Tool&r): insert and extract from all of them through one block.',
       'Later, slap an AE2 &eStorage Bus&r on it to see every drawer in your digital network!'],
      [I('functionalstorage:storage_controller')], deps=['gaveta'], xp=60, sub=('Central das gavetas', 'Drawer hub'))
    q(c, 'compactando', 2.5, -2.5, ('Gaveta Compactadora & Void', 'Compacting Drawer & Void'),
      ['A &eCompacting Drawer&r converte automaticamente blocos ↔ lingotes ↔ pepitas sem precisar craftar.',
       'O &eVoid Upgrade&r descarta o excesso quando a gaveta enche (essencial para farms infinitas!).'],
      ['The &eCompacting Drawer&r automatically converts blocks ↔ ingots ↔ nuggets on demand.',
       'The &eVoid Upgrade&r destroys overflow once full (essential for infinite farms!).'],
      [I('functionalstorage:compacting_drawer'), I('functionalstorage:void_upgrade'), I('functionalstorage:linking_tool')],
      deps=['controller'], xp=60, optional=True, sub=('Blocos ↔ lingotes ↔ pepitas', 'Blocks ↔ ingots ↔ nuggets'))
    q(c, 'meteoro', 0, 3, ('Applied Energistics 2', 'Applied Energistics 2'),
      ['O &eAE2&r guarda tudo digitalmente. Para começar, ache um meteorito com a bússola: dentro dele estão as prensas do Inscriber e cristais &eFlawless Budding Certus&r.'],
      ['&eAE2&r stores everything digitally. To start, find a meteorite with the compass: the Inscriber presses and &eBudding Certus&r blocks are inside.'],
      [I('ae2:meteorite_compass')], deps=['gaveta'], items=[('ae2:certus_quartz_crystal', 16)],
      sub=('Caça ao meteorito', 'Meteorite hunt'))
    q(c, 'prensas', 2.5, 3, ('As prensas', 'The presses'),
      ['Pegue as 4 prensas no meteorito: lógica, cálculo, engenharia e silício.'],
      ['Collect the 4 presses from the meteorite: logic, calculation, engineering and silicon.'],
      [I('ae2:logic_processor_press'), I('ae2:calculation_processor_press'),
       I('ae2:engineering_processor_press'), I('ae2:silicon_press')],
      deps=['meteoro'], xp=120, items=[('ae2:charged_certus_quartz_crystal', 8)], sub=('4 moldes essenciais', '4 essential molds'))
    q(c, 'inscriber', 5, 3, ('Inscriber e Charger', 'Inscriber and Charger'),
      ['O Inscriber usa as prensas para fazer os processadores. O Charger carrega o quartzo de certus.',
       '&aDica:&r coloque 4 blocos de Certus + Redstone + Nether Quartz na água com Certus carregado para fazer &eFluix Crystal&r!'],
      ['The Inscriber uses the presses to make processors. The Charger charges certus quartz.',
       '&aTip:&r toss Charged Certus + Redstone + Nether Quartz into water to grow &eFluix Crystals&r!'],
      [I('ae2:inscriber'), I('ae2:charger')], deps=['prensas', 'energia/inicio'], xp=60,
      items=[('ae2:silicon', 16)], sub=('Fabricação de chips AE2', 'AE2 chip crafting'))
    q(c, 'processadores', 7.5, 3, ('Processadores', 'Processors'),
      ['Faça um de cada. Eles aparecem em quase todas as peças do AE2.'],
      ['Make one of each. They are used in almost every AE2 part.'],
      [I('ae2:logic_processor'), I('ae2:calculation_processor'), I('ae2:engineering_processor')],
      deps=['inscriber'], xp=60, items=[('ae2:printed_silicon', 8)], sub=('Lógica, Cálculo e Engenharia', 'Logic, Calc & Engineering'))
    q(c, 'rede', 10, 3, ('&aSua primeira rede ME', '&aYour first ME network'),
      ['O mínimo: &eME Drive&r + &eTerminal&r + &eEnergy Acceptor&r ligados por cabos, e uma célula de 1k no drive.',
       'Sem Controller, a rede aceita até &e8 dispositivos (canais)&r: mais que suficiente para começar.'],
      ['The minimum: &eME Drive&r + &eTerminal&r + &eEnergy Acceptor&r joined by cables, with a 1k cell in the drive.',
       'Without a Controller the network supports up to &e8 devices (channels)&r: plenty to get started.'],
      [I('ae2:drive'), I('ae2:terminal'), I('ae2:energy_acceptor'), I('ae2:item_storage_cell_1k')],
      deps=['processadores'], xp=250, size=1.5, shape='hexagon', items=[('ae2:cell_component_4k', 1)],
      sub=('Armazenamento digital', 'Digital storage'))
    q(c, 'crafting_term', 10, 0.5, ('Crafting Terminal', 'Crafting Terminal'),
      ['Evolua o Terminal comum para o &eCrafting Terminal&r: uma grade 3x3 ligada direto ao seu estoque (e integrada ao botão "+" do EMI)!'],
      ['Upgrade your regular Terminal into a &eCrafting Terminal&r: a 3x3 crafting grid wired straight into your stock (works with EMI\'s "+" button)!'],
      [I('ae2:crafting_terminal')], deps=['rede'], xp=60, sub=('Craft direto do estoque', 'Craft straight from storage'))
    q(c, 'energy_cell_ae', 10, 5.5, ('ME Energy Cell (Buffer)', 'ME Energy Cell (Buffer)'),
      ['Por padrão, uma rede ME sem Controller só guarda &e800 AE&r de reserva — redes maiores podem piscar e desligar ao puxar itens!',
       'Coloque uma &eME Energy Cell&r em qualquer ponto do cabo para adicionar &e200k AE&r de reserva (não ocupa canal!).'],
      ['By default, an ad-hoc ME network only buffers &e800 AE&r — larger networks can flicker offline when pulling items!',
       'Place an &eME Energy Cell&r anywhere on the cable to add a &e200k AE&r buffer (uses zero channels!).'],
      [I('ae2:energy_cell')], deps=['rede'], xp=60, sub=('Evita quedas da rede', 'Prevents network brownouts'))
    q(c, 'quimicos', 12.5, 3, ('Químicos no AE2', 'Chemicals in AE2'),
      ['Com o &eApplied Mekanistics&r, células químicas guardam gases e químicos do Mekanism na mesma rede ME.'],
      ['With &eApplied Mekanistics&r, chemical cells store Mekanism gases and chemicals in the same ME network.'],
      [I('appmek:chemical_storage_cell_1k')], deps=['rede'], optional=True, sub=('Applied Mekanistics', 'Applied Mekanistics'))
    q(c, 'fe_source_ae', 12.5, 5.5, ('FE & Source dentro do AE2', 'FE & Source inside AE2'),
      ['O pack inclui dois addons especiais de armazenamento no AE2:',
       '&eApplied Flux&r: células de FE armazenam energia dentro da rede (e o &eInduction Card&r alimenta máquinas direto pelo Pattern Provider!).',
       '&eArs Énergistique&r: células de Source guardam a magia do Ars Nouveau na rede ME!'],
      ['The pack includes two special AE2 storage addons:',
       '&eApplied Flux&r: FE cells store power inside your network (and an &eInduction Card&r powers machines right from a Pattern Provider!).',
       '&eArs Énergistique&r: Source cells store Ars Nouveau magic inside your ME network!'],
      [I('appflux:fe_1k_cell'), I('arseng:source_storage_cell_1k')], deps=['rede'], xp=60, optional=True,
      sub=('Applied Flux & Ars Énergistique', 'Applied Flux & Ars Énergistique'))

    # ================= AE2: autocrafting & addons =================
    c = chapter(
        'ae2_autocrafting', '&9AE2: Autocrafting & Addons', '&9AE2: Autocrafting & Addons',
        'ae2:pattern_provider', 13, group='armazenamento_logistica',
        sub=('CPUs, ExtendedAE, AdvancedAE, MEGA Cells e Requester', 'CPUs, ExtendedAE, AdvancedAE, MEGA Cells & Requester'),
    )
    link(c, 'armazenamento/rede', -2.5, 0)

    q(c, 'controller', 0, 0, ('ME Controller', 'ME Controller'),
      ['Com o &eController&r, a rede deixa de ter o limite de 8 dispositivos: cada lado dele leva &e32 canais&r.',
       'Ele não pode encostar em outro Controller fora do mesmo bloco multibloco (máximo 7x7x7, nunca mais de 3 vizinhos por bloco).'],
      ['With a &eController&r, the network is no longer limited to 8 devices: each face carries &e32 channels&r.',
       'Controllers must form a single multiblock (max 7x7x7, no block touching more than 3 neighbors).'],
      [I('ae2:controller')], deps=['armazenamento/rede'], shape='pentagon', size=1.5, xp=120,
      items=[('ae2:fluix_crystal', 16)], sub=('32 canais por face', '32 channels per face'))
    q(c, 'cabos', 2.5, -1.5, ('Cabos inteligentes', 'Smart cables'),
      ['O &eSmart Cable&r mostra os canais usados com luzes. O &eDense Cable&r leva 32 canais num cabo só.',
       '&aDica:&r use o &eAE2 Network Analyser&r para inspecionar canais e energia de toda a sua rede!'],
      ['&eSmart Cables&r show used channels with lights. &eDense Cables&r carry 32 channels in one cable.',
       '&aTip:&r use the &eAE2 Network Analyser&r to inspect channels and power draw across your network!'],
      [I('ae2:fluix_smart_cable', 16), I('ae2:fluix_smart_dense_cable', 2)], deps=['controller'],
      sub=('8 e 32 canais', '8 & 32 channels'))
    q(c, 'celula4k', 2.5, 1.5, ('Mais espaço', 'More space'),
      ['A célula de &e4k&r guarda 4 vezes mais que a de 1k. Os 63 tipos diferentes de item por célula também ocupam bytes — use gavetas para itens em massa!'],
      ['A &e4k&r cell holds 4 times more than a 1k. Each of the 63 item types per cell also uses bytes — use drawers for bulk items!'],
      [I('ae2:item_storage_cell_4k')], deps=['controller'], sub=('Escala de células', 'Cell scaling'))
    q(c, 'cpu', 5, 0, ('Crafting CPU', 'Crafting CPU'),
      ['Monte um bloco retangular de &eCrafting Units&r com pelo menos um &eCrafting Storage&r: essa é a CPU que faz os pedidos.',
       'Mais storage = pedidos maiores. &eCo-Processing Units&r (aceleradores) fazem vários passos ao mesmo tempo.'],
      ['Build a cuboid of &eCrafting Units&r with at least one &eCrafting Storage&r: that is the CPU that runs crafting jobs.',
       'More storage = bigger jobs. &eCo-Processing Units&r (accelerators) run several steps at once.'],
      [I('ae2:1k_crafting_storage'), I('ae2:crafting_accelerator')], deps=['controller'], xp=120,
      items=[('ae2:4k_crafting_storage', 1)], sub=('Cérebro do autocrafting', 'Autocrafting brain'))
    q(c, 'padroes', 7.5, -1.5, ('Padrões', 'Patterns'),
      ['No &ePattern Encoding Terminal&r você grava receitas em &eBlank Patterns&r. Use o EMI para preencher a receita com um clique (e o &ePolymorphic Energistics&r resolve receitas conflitantes!).'],
      ['In the &ePattern Encoding Terminal&r you write recipes onto &eBlank Patterns&r. Use EMI to fill them in one click (and &ePolymorphic Energistics&r resolves recipe conflicts!).'],
      [I('ae2:pattern_encoding_terminal'), I('ae2:blank_pattern', 8)], deps=['cpu'],
      items=[('ae2:blank_pattern', 16)], sub=('Gravação de receitas', 'Encoding recipes'))
    q(c, 'assembler', 7.5, 1.5, rec('Molecular Assembler', 'Molecular Assembler'),
      ['Encoste um &ePattern Provider&r num &eMolecular Assembler&r e coloque os padrões de crafting no Provider.',
       'Agora peça qualquer item no terminal: a rede fabrica sozinha!'],
      ['Place a &ePattern Provider&r against a &eMolecular Assembler&r and put your crafting patterns in the Provider.',
       'Now request any item from the terminal: the network crafts it on its own!'],
      [I('ae2:pattern_provider'), I('ae2:molecular_assembler')], deps=['cpu'], xp=250, size=1.3,
      items=[('ae2:molecular_assembler', 2), ('ae2:pattern_provider', 1)], sub=('Crafting sob demanda', 'On-demand crafting'))
    q(c, 'maquinas', 10, 1.5, ('Autocrafting com máquinas', 'Autocrafting with machines'),
      ['Padrões de &eprocessamento&r servem para máquinas: o Pattern Provider manda os ingredientes para a máquina encostada nele',
       'e o resultado volta para a rede por uma &eInterface&r ou pelo próprio Provider.'],
      ['&eProcessing&r patterns are for machines: the Pattern Provider pushes ingredients into the adjacent machine,',
       'and the output returns into the network through an &eInterface&r or the Provider itself.'],
      [I('ae2:interface')], deps=['assembler'], xp=60, sub=('Receitas em máquinas', 'Machine recipes'))
    q(c, 'barramentos', 10, -1.5, ('Import, Export e Storage Bus', 'Import, Export and Storage Bus'),
      ['O &eImport Bus&r puxa itens de um baú ou máquina para a rede; o &eExport Bus&r empurra para fora.',
       'O &eStorage Bus&r num Storage Controller do Functional Storage faz a rede enxergar todas as gavetas.',
       '&aDica:&r aumente a &ePrioridade&r do Storage Bus (botão de engrenagem no topo) para que itens novos vão primeiro para as gavetas antes de ocupar suas células!'],
      ['The &eImport Bus&r pulls items into the network; the &eExport Bus&r pushes them out.',
       'A &eStorage Bus&r on a Functional Storage controller lets the network see all your drawers.',
       '&aTip:&r raise the Storage Bus &ePriority&r (gear icon at top) so incoming items go into drawers before filling your cells!'],
      [I('ae2:import_bus'), I('ae2:export_bus'), I('ae2:storage_bus')], deps=['padroes'],
      sub=('Use Prioridade no Storage Bus!', 'Set Storage Bus Priority!'))
    q(c, 'wireless', 12.5, 0, ('Terminal sem fio', 'Wireless terminal'),
      ['Com um &eWireless Access Point&r ligado à rede, o &eWireless Terminal&r acessa tudo de longe. Carregue-o no Charger.',
       'Dá para combinar vários terminais num único &eWireless Universal Terminal&r!'],
      ['With a &eWireless Access Point&r on the network, the &eWireless Terminal&r reaches everything from afar. Charge it in the Charger.',
       'You can merge multiple terminals into one &eWireless Universal Terminal&r!'],
      [I('ae2:wireless_access_point'), I('ae2:wireless_terminal')], deps=['maquinas', 'barramentos'], xp=120,
      items=[('ae2:wireless_booster', 4)], sub=('Acesso remoto à rede', 'Remote network access'))

    # Novas quests dos addons de AE2 instalados no pack!
    q(c, 'infinity_booster', 15, 0, ('Alcance Infinito & Dimensões', 'Infinity & Dimension Booster'),
      ['O &eInfinity Booster Card&r no Wireless Access Point dá alcance infinito na dimensão; o &eDimension Card&r libera acesso à sua rede ME de &equalquer dimensão&r!'],
      ['The &eInfinity Booster Card&r in a Wireless Access Point gives infinite range; the &eDimension Card&r grants ME access from &eany dimension&r!'],
      [I('aeinfinitybooster:infinity_card'), I('aeinfinitybooster:dimension_card')], deps=['wireless'], xp=250,
      sub=('AE2 sem limite de distância', 'Unlimited wireless range'))
    q(c, 'requester', 12.5, -2.5, ('ME Requester', 'ME Requester'),
      ['Quer manter sempre 64 circuitos, vidro ou ligas prontos no estoque? O &eME Requester&r dispara autocrafts automaticamente sempre que um item cai abaixo do mínimo!'],
      ['Want 64 circuits, glass or alloys always in stock? The &eME Requester&r triggers autocrafts automatically whenever an item dips below your threshold!'],
      [I('merequester:requester')], deps=['barramentos'], xp=120, optional=True, sub=('Mantém estoque automático', 'Auto-stocking'))
    q(c, 'extended_ae', 7.5, 4, ('ExtendedAE: Máquinas Estendidas', 'ExtendedAE: Extended Devices'),
      ['Versões muito mais rápidas e espaçosas das máquinas do AE2:',
       '&eExtended Inscriber&r (4 receitas paralelas), &eExtended Pattern Provider&r (36 padrões!) e &eExtended Molecular Assembler&r (8x mais rápido!).'],
      ['Faster, roomier versions of core AE2 machines:',
       '&eExtended Inscriber&r (4 parallel jobs), &eExtended Pattern Provider&r (36 patterns!) and &eExtended Molecular Assembler&r (8x faster!).'],
      [I('extendedae:ex_inscriber'), I('extendedae:ex_pattern_provider'), I('extendedae:ex_molecular_assembler')],
      deps=['assembler'], xp=120, sub=('4x slots e 8x velocidade', '4x slots & 8x speed'))
    q(c, 'extended_wireless', 10, 4, ('ExtendedAE: Sem Fio & Crystal Assembler', 'ExtendedAE: Wireless & Crystal Assembler'),
      ['O &eME Wireless Connector&r transmite &e32 canais sem fio&r entre dois pontos da base sem puxar cabos.',
       'O &eCrystal Assembler&r e o &eCircuit Slicer&r aceleram em massa a produção de chips e cristais Entro!'],
      ['The &eME Wireless Connector&r beams &e32 channels wirelessly&r between two spots without laying cables.',
       'The &eCrystal Assembler&r and &eCircuit Slicer&r mass-produce chips and Entro crystals!'],
      [I('extendedae:wireless_connect', 2), I('extendedae:crystal_assembler')], deps=['extended_ae'], xp=120,
      sub=('32 canais sem fio', '32 wireless channels'))
    q(c, 'advanced_ae', 12.5, 4, ('AdvancedAE: Reaction Chamber', 'AdvancedAE: Reaction Chamber'),
      ['A &eReaction Chamber&r do AdvancedAE fabrica &eFluix&r, &eCertus&r e &eQuantum Alloy&r em lote com energia — muito mais limpo que jogar itens numa poça d\'água!'],
      ['AdvancedAE\'s &eReaction Chamber&r crafts &eFluix&r, &eCertus&r and &eQuantum Alloy&r in bulk with FE — much cleaner than tossing items into puddles!'],
      [I('advanced_ae:reaction_chamber'), I('advanced_ae:quantum_alloy', 4)], deps=['extended_wireless'], xp=120,
      sub=('Adeus poças de água', 'Goodbye water puddles'))
    q(c, 'quantum_ae', 15, 4, ('Quantum Computer & Crafter', 'Quantum Computer & Crafter'),
      ['O &eQuantum Computer&r (multibloco com &eQuantum Core&r) substitui dezenas de Crafting CPUs rodando infinitos pedidos em paralelo.',
       'O &eQuantum Crafter&r executa receitas passivas continuamente (ex.: converter essências do Mystical Agriculture sem parar)!'],
      ['The &eQuantum Computer&r (multiblock with &eQuantum Core&r) replaces dozens of Crafting CPUs by running unlimited parallel jobs.',
       'The &eQuantum Crafter&r runs passive recipes nonstop (e.g. continuously upgrading Mystical Agriculture essences)!'],
      [I('advanced_ae:quantum_core'), I('advanced_ae:quantum_crafter')], deps=['advanced_ae'], xp_levels=5,
      shape='hexagon', size=1.3, sub=('Autocrafting endgame', 'Endgame autocrafting'))
    q(c, 'mega_cells', 5, 4, ('MEGA Cells & Bulk Cell', 'MEGA Cells & Bulk Cell'),
      ['As &eMEGA Cells&r levam o armazenamento até milhões de bytes (1M, 4M, 16M+).',
       'A &eBulk Item Cell&r guarda uma quantidade &epraticamente infinita&r de um único tipo de item — como uma gaveta dentro do ME Drive!'],
      ['&eMEGA Cells&r scale storage up to millions of bytes (1M, 4M, 16M+).',
       'The &eBulk Item Cell&r holds a &evirtually infinite&r amount of one item type — like a drawer right inside your ME Drive!'],
      [I('megacells:bulk_item_cell'), I('megacells:item_storage_cell_1m')], deps=['celula4k'], xp=120, optional=True,
      sub=('Milhões de bytes e célula infinita', 'Millions of bytes & bulk cell'))

    # ================= Logística & Transporte (NOVO) =================
    c = chapter(
        'logistica', '&3Logística & Transporte', '&3Logistics & Transport',
        'laserio:laser_node', 14, group='armazenamento_logistica',
        sub=('Pipez, LaserIO, Modular Routers, Integrated Dynamics e DimStorage', 'Pipez, LaserIO, Modular Routers, Integrated Dynamics & DimStorage'),
    )
    q(c, 'intro', 0, 0, ('&3Qual cabo usar?', '&3Which pipe to use?'),
      ['O Bubie Pack tem várias opções de logística — escolha a ferramenta certa para cada problema:', '',
       '&ePipez / Cabos Voltaic:&r simples, baratos e sem lag para conectar máquinas.',
       '&eLaserIO:&r move itens, fluidos, energia e químicos pela &emesma face&r de um bloco com filtros precisos.',
       '&eModular Routers:&r transfere itens sem fio a curta/média distância, aspira drops e automatiza blocos no mundo.',
       '&eIntegrated Dynamics:&r transferência ultrarrápida (até 2 bilhões/tick!) e lógica avançada.',
       '&eDimStorage & Compact Machines:&r baús/tanques interdimensionais e salas de máquinas sem lag visual.'],
      ['Bubie Pack offers several logistics tools — pick the right one for the job:', '',
       '&ePipez / Voltaic Cables:&r simple, cheap and lag-free machine connections.',
       '&eLaserIO:&r moves items, fluids, power and chemicals through the &esame block face&r with fine filters.',
       '&eModular Routers:&r wireless short/mid-range item transfer, vacuuming and world interaction.',
       '&eIntegrated Dynamics:&r ultra-fast transfer (up to max-int/tick!) and programmable logic.',
       '&eDimStorage & Compact Machines:&r cross-dimensional chests/tanks and pocket machine rooms.'],
      [C], shape='pentagon', size=2.0, sub=('Guia comparativo', 'Comparison guide'))

    q(c, 'pipez_up', -2.5, -2, ('Pipez & Upgrades', 'Pipez & Upgrades'),
      ['Os canos do &ePipez&r são baratos e funcionam para itens, fluidos, energia e gases.',
       'Coloque um &ePipe Upgrade&r na face que puxa (clique direito no conector) para liberar filtros, redstone e muito mais velocidade!'],
      ['&ePipez&r cables are cheap and handle items, fluids, energy and gases.',
       'Insert a &ePipe Upgrade&r into the extracting face (right-click the connector) to unlock filters, redstone control and higher speed!'],
      [I('pipez:item_pipe', 8), I('pipez:fluid_pipe', 8), I('pipez:basic_upgrade', 2)], deps=['intro'], xp=60,
      sub=('Rápido e direto', 'Quick & simple'))
    q(c, 'laser_node', 2.5, -2, ('LaserIO: Nós e Chave', 'LaserIO: Nodes & Wrench'),
      ['Coloque &eLaser Nodes&r encostados nas máquinas e ligue-os com a &eLaser Wrench&r (até 8 blocos sem fios no meio!).',
       'Um único lado do bloco pode receber e enviar itens, fluidos, FE e químicos ao mesmo tempo.'],
      ['Place &eLaser Nodes&r against machines and link them with the &eLaser Wrench&r (up to 8 blocks apart!).',
       'A single block face can send and receive items, fluids, FE and chemicals simultaneously.'],
      [I('laserio:laser_node', 2), I('laserio:laser_wrench')], deps=['intro'], xp=60,
      sub=('Tudo por uma única face', 'Everything on one face'))
    q(c, 'laser_cards', 5, -2, ('LaserIO: Cartões & Overclockers', 'LaserIO: Cards & Overclockers'),
      ['Cada &eLaser Node&r aceita até 9 cartões por face: &eItem&r, &eFluid&r, &eEnergy&r, &eChemical&r e &eRedstone&r — separados por 16 canais de cor.',
       '&eNode/Card Overclockers&r aumentam a taxa até um pack por tick!'],
      ['Each &eLaser Node&r holds up to 9 cards per face: &eItem&r, &eFluid&r, &eEnergy&r, &eChemical&r and &eRedstone&r — split across 16 color channels.',
       '&eOverclockers&r push transfer up to a full stack per tick!'],
      [I('laserio:card_item', 2), I('laserio:card_fluid'), I('laserio:card_energy'), I('laserio:overclocker_card')],
      deps=['laser_node'], xp=120, sub=('16 canais e filtros finos', '16 channels & fine filters'))
    q(c, 'routers', -2.5, 2, ('Modular Routers', 'Modular Routers'),
      ['O &eModular Router&r executa até 9 módulos em sequência: &ePuller&r puxa, &eSender&r envia à distância (até entre dimensões no Mk3!), &eVacuum&r aspira itens do chão.',
       'Excelente para bases limpas sem nenhum cabo aparente!'],
      ['A &eModular Router&r runs up to 9 modules in order: &ePuller&r pulls, &eSender&r sends wirelessly (cross-dimensional at Mk3!), &eVacuum&r collects drops.',
       'Awesome for clean bases with zero visible pipes!'],
      [I('modularrouters:modular_router'), I('modularrouters:puller_module_1'),
       I('modularrouters:sender_module_1'), I('modularrouters:vacuum_module')], deps=['intro'], xp=120,
      sub=('Logística sem fio limpa', 'Clean wireless logistics'))
    q(c, 'id_base', 2.5, 2, ('Integrated Dynamics', 'Integrated Dynamics'),
      ['Colha &eMenril&r (árvores azuladas), esmague no &eSqueezer&r (pulando em cima!) e seque na &eDrying Basin&r para fazer &eLogic Cables&r.',
       'A base de um sistema de automação ultrarrápido e totalmente programável.'],
      ['Harvest &eMenril&r (blue trees), crush logs in a &eSqueezer&r (jump on it!) and dry in a &eDrying Basin&r for &eLogic Cables&r.',
       'The foundation of an ultra-fast, programmable automation network.'],
      [I('integrateddynamics:squeezer'), I('integrateddynamics:drying_basin'), I('integrateddynamics:cable', 8)],
      deps=['intro'], xp=60, sub=('Menril e cabos lógicos', 'Menril & logic cables'))
    q(c, 'id_tunnels', 5, 2, ('Integrated Tunnels & Terminals', 'Integrated Tunnels & Terminals'),
      ['Com &eIntegrated Tunnels&r (Interface + Importer/Exporter + um Variable Card em branco) você move itens, fluidos e energia a velocidades absurdas — ótimo para esvaziar farms ou reatores!',
       'O &eStorage Terminal&r vira até uma rede de baús inicial barata sem energia!'],
      ['With &eIntegrated Tunnels&r (Interface + Importer/Exporter + a blank Variable Card) you move items, fluids and FE at insane speeds — great for farms or reactors!',
       'The &eStorage Terminal&r even works as a cheap power-free early chest network!'],
      [I('integratedtunnels:part_interface_item'), I('integratedtunnels:part_importer_item'),
       I('integratedtunnels:part_exporter_item'), I('integratedterminals:part_terminal_storage')],
      deps=['id_base'], xp=120, sub=('Transferência ultrarrápida', 'Ultra-fast transfer'))
    q(c, 'dimstorage', 0, -2.5, ('DimStorage', 'DimStorage'),
      ['&eDimensional Chest&r e &eDimensional Tank&r compartilham o mesmo inventário em qualquer lugar e dimensão conforme a combinação de 3 cores no topo!'],
      ['&eDimensional Chests&r and &eDimensional Tanks&r share the same inventory anywhere and across dimensions by matching the 3 color codes on top!'],
      [I('dimstorage:dimensional_chest'), I('dimstorage:dimensional_tank')], deps=['intro'], xp=60, optional=True,
      sub=('Baús e tanques interdimensionais', 'Cross-dimensional chests & tanks'))
    q(c, 'compact', 0, 2.5, ('Compact Machines', 'Compact Machines'),
      ['Esconda fábricas inteiras dentro de um único bloco! Use o &ePersonal Shrinking Device&r para entrar na sala interna da &eCompact Machine&r e passe itens/energia pelos túneis nas paredes.'],
      ['Tuck entire factories inside a single block! Use the &ePersonal Shrinking Device&r to enter a &eCompact Machine&r room and route items/FE through wall tunnels.'],
      [I('compactmachines:personal_shrinking_device'), I('compactmachines:new_machine')],
      deps=['intro'], xp=120, optional=True, sub=('Fábrica inteira em 1 bloco', 'Whole factory in 1 block'))
