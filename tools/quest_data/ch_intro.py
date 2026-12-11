"""Grupo: Começo & Dicas (bem_vindo, primeiros_passos, dicas)."""
from . import C, I, T, chapter, q


def register():
    # ================= Bem-vindo =================
    c = chapter(
        'bem_vindo', '&bBem-vindo ao Bubie Pack', '&bWelcome to Bubie Pack',
        'ftbquests:book', 0, group='inicio',
        sub=('Guia rápido de comandos, time e atalhos', 'Quick guide to commands, teams and shortcuts'),
    )
    q(c, 'inicio', 0, 0, ('&bBem-vindo ao Bubie Pack!', '&bWelcome to Bubie Pack!'),
      ['Um pack para jogar com os amigos: tecnologia, magia, exploração e automação, sem pressa.', '',
       'As quests são &aopcionais&r: nenhum mod está travado atrás delas. Elas servem de guia, principalmente no começo.'],
      ['A pack to play with friends: tech, magic, exploration and automation, at your own pace.', '',
       'Quests are &aoptional&r: no mod is locked behind them. They are a guide, especially early on.'],
      [C], shape='pentagon', size=2.0, sub=('Comece por aqui', 'Start here'))
    q(c, 'receitas', -2.5, 0, ('Ver receitas: EMI', 'Recipes: EMI'),
      ['Passe o mouse em qualquer item e aperte &bR&r para ver como fazer e &bU&r para ver onde é usado.', '',
       'Clique com o botão direito numa receita e escolha &eárvore de receitas&r (recipe tree) para ver tudo que falta até a matéria-prima.',
       'Itens favoritos ficam fixados na lateral: arraste um item para a coluna da esquerda.'],
      ['Hover any item and press &bR&r to see how to make it and &bU&r to see what uses it.', '',
       'Right-click a recipe and pick &erecipe tree&r to see everything you still need, down to raw materials.',
       'Drag an item to the left column to pin it as a favorite.'],
      [C], deps=['inicio'], sub=('Atalhos R e U', 'R and U shortcuts'))
    q(c, 'comandos', 2.5, 0, ('Comandos úteis', 'Useful commands'),
      ['&a/sethome&r e &a/home&r: uma casa por jogador.', '&a/spawn&r: volta para o spawn.',
       '&a/back&r: volta para onde você morreu ou de onde teleportou.',
       '&a/rtp&r: teleporte aleatório (recarga de 10 minutos).',
       '&a/tpa <jogador>&r: pede para teleportar até um amigo.'],
      ['&a/sethome&r and &a/home&r: one home per player.', '&a/spawn&r: back to spawn.',
       '&a/back&r: back to where you died or teleported from.',
       '&a/rtp&r: random teleport (10 minute cooldown).',
       '&a/tpa <player>&r: ask to teleport to a friend.'],
      [C], deps=['inicio'], sub=('/home, /rtp, /back', '/home, /rtp, /back'))
    q(c, 'time', 0, 2.5, ('Jogando em time', 'Playing as a team'),
      ['Crie um time com &a/ftbteams party create <nome>&r e convide os amigos.',
       'O time compartilha o progresso das quests e as áreas protegidas.'],
      ['Create a team with &a/ftbteams party create <name>&r and invite your friends.',
       'The team shares quest progress and claimed chunks.'],
      [C], deps=['inicio'], sub=('Progresso compartilhado', 'Shared progress'))
    q(c, 'chunks', -2.5, 2.5, ('Proteger a base', 'Protect your base'),
      ['Abra o mapa do &eFTB Chunks&r (a tecla está em Opções → Controles) e clique em &aClaimed Chunks&r.',
       'Clique e arraste para proteger chunks. &bShift + clique&r mantém o chunk carregado, para as máquinas continuarem rodando quando você estiver longe.'],
      ['Open the &eFTB Chunks&r map (see Options → Controls for the key) and click &aClaimed Chunks&r.',
       'Click and drag to claim chunks. &bShift + click&r force-loads a chunk so machines keep running while you are away.'],
      [C], deps=['time'], sub=('Claim e chunk loading', 'Claims and chunk loading'))
    q(c, 'voz', 2.5, 2.5, ('Chat de voz', 'Voice chat'),
      ['O &eSimple Voice Chat&r está instalado: quem está perto ouve você.',
       'Aperte &bV&r para abrir o menu e configurar microfone e volume. Por padrão, o push-to-talk fica no &bCaps Lock&r.', '',
       '&7Em servidor dedicado, o dono precisa liberar a porta UDP 24454.'],
      ['&eSimple Voice Chat&r is installed: players near you can hear you.',
       'Press &bV&r to open its menu and set up your microphone and volume. Push-to-talk is &bCaps Lock&r by default.', '',
       '&7On a dedicated server, the owner must open UDP port 24454.'],
      [C], deps=['time'], sub=('Tecla V / Caps Lock', 'V key / Caps Lock'))
    q(c, 'conheca_bubie', -2.5, -2.5, ('&eConheça o Bubie', '&eMeet the Bubie'),
      ['O &eBubie&r é o robozinho ajudante do pack: corta árvores, escava, minera, colhe, leva itens de um baú para outro e até &econstrói a sua base&r.',
       'Ele é feito com &elingotes voltaicos&r: o caminho é &ePrimeiros Passos&r → &eVoltaic Dynamics&r (o primeiro lingote dá para fazer só com mesa e fornalha) → capítulo &eBubie&r.',
       'Quanto antes você tiver um, mais cedo ele trabalha por você.'],
      ['The &eBubie&r is the pack\'s little helper robot: it fells trees, digs, mines, farms, carries items from one chest to another and even &ebuilds your base&r.',
       'It is made with &evoltaic ingots&r: the way is &eFirst Steps&r → &eVoltaic Dynamics&r (the first ingot needs only a crafting table and a furnace) → the &eBubie&r chapter.',
       'The sooner you have one, the sooner it works for you.'],
      [C], deps=['inicio'], shape='hexagon', items=[('minecraft:redstone', 8)], sub=('Seu robô ajudante', 'Your helper robot'))
    q(c, 'morte', 0, -2.5, ('Se você morrer', 'If you die'),
      ['Ao morrer, seus itens ficam guardados num &etúmulo&r (GraveStone Mod) no local da morte.',
       'Use &a/back&r para voltar até ele e quebre o túmulo para recuperar tudo.'],
      ['When you die, your items are stored in a &egrave&r (GraveStone Mod) where you died.',
       'Use &a/back&r to return and break the grave to get everything back.'],
      [C], deps=['inicio'], sub=('Túmulos seguros', 'Safe graves'))
    q(c, 'ultimine', 2.5, -2.5, ('Mineração em área: FTB Ultimine', 'Veinmining: FTB Ultimine'),
      ['Segure a tecla do &eFTB Ultimine&r (padrão &b`&r / apóstrofo) ao quebrar blocos para minerar veios inteiros, derrubar árvores ou abrir túneis de uma vez.',
       'Segure &bShift + scroll&r com a tecla apertada para trocar o formato (sem formato, túnel 1x2, escada, 3x3).', '',
       '&7Consome fome proporcional aos blocos quebrados e respeita a ferramenta usada.'],
      ['Hold the &eFTB Ultimine&r key (default &b`&r / grave) while breaking blocks to mine whole veins, fell trees or dig tunnels at once.',
       'Hold &bShift + scroll&r while holding the key to change the shape (shapeless, 1x2 tunnel, stairs, 3x3).', '',
       '&7Costs hunger per block broken and respects your tool tier.'],
      [C], deps=['inicio'], sub=('Tecla ` + Shift+Scroll', '` key + Shift+Scroll'))
    q(c, 'mapa_atalhos', -5, 0, ('Mapa, Atalhos e Guias', 'Map, Keybinds and Guides'),
      ['O pack traz &eXaero\'s Minimap&r e &eWorld Map&r (&bM&r abre o mapa, &bB&r cria waypoints).',
       'Em &eOpções → Controles&r, o &eControlling&r permite pesquisar atalhos por nome ou tecla para resolver conflitos rápido.',
       'Para não lotar o inventário com manuais de mods, combine todos eles num &eAkashic Tome&r!'],
      ['The pack includes &eXaero\'s Minimap&r and &eWorld Map&r (&bM&r opens the map, &bB&r creates waypoints).',
       'In &eOptions → Controls&r, &eControlling&r lets you search keybinds by name or key to fix conflicts quickly.',
       'To keep mod manuals from filling your inventory, combine them into an &eAkashic Tome&r!'],
      [C], deps=['receitas'], optional=True, sub=('Xaero, Controlling e Tomo', 'Xaero, Controlling & Tome'))

    # ================= Primeiros passos =================
    c = chapter(
        'primeiros_passos', '&aPrimeiros Passos', '&aFirst Steps',
        'minecraft:iron_pickaxe', 1, group='inicio',
        sub=('Base, ferramentas, comida e sobrevivência', 'Base, tools, food and survival'),
    )
    q(c, 'ferro', 0, 0, ('Ferro, o começo de tudo', 'Iron, where it all begins'),
      ['Quase tudo no começo pede ferro. Os minérios do pack vêm em veias pequenas e espalhadas (All the Ores): explore cavernas, o deepslate e os &egeodos do GeOre&r.'],
      ['Almost everything early on needs iron. Ores in this pack come in small, spread-out veins (All the Ores): explore caves, deepslate and &eGeOre geodes&r.'],
      [T('c:ingots/iron', 16, 'minecraft:iron_ingot')], shape='pentagon', size=1.5, xp=60,
      items=[('minecraft:bucket', 1), ('minecraft:torch', 32)], sub=('Início do progresso', 'Start here'))
    q(c, 'fornalha', 2, -1.5, ('Fornalha melhor', 'A better furnace'),
      ['As fornalhas do &eIron Furnaces&r são mais rápidas e gastam menos combustível. Dá para melhorar depois sem quebrar usando kits de upgrade.'],
      ['&eIron Furnaces&r are faster and use less fuel. You can upgrade them later in place using upgrade kits.'],
      [I('ironfurnaces:iron_furnace')], deps=['ferro'], items=[('minecraft:coal', 32)], sub=('Iron Furnaces', 'Iron Furnaces'))
    q(c, 'mochila', 2, 1.5, ('Mochila', 'Backpack'),
      ['A mochila do &eSophisticated Backpacks&r guarda bastante coisa e aceita upgrades (coletar itens, autoalimentação, ímã, filtros...).',
       'Pode ser equipada no slot de costas (Curios) e aberta com atalho!'],
      ['The &eSophisticated Backpacks&r backpack holds a lot and takes upgrades (pickup, auto-feeding, magnet, filters...).',
       'Equip it in your Back Curio slot and open it with a keybind!'],
      [I('sophisticatedbackpacks:backpack')], deps=['ferro'], items=[('sophisticatedbackpacks:pickup_upgrade', 1)],
      sub=('Armazenamento portátil', 'Portable storage'))
    q(c, 'waystone', -2, -1.5, ('Waystones', 'Waystones'),
      ['Ative toda waystone que encontrar nas vilas. Depois dá para viajar entre elas.',
       'Fazer a sua própria waystone na base é uma das melhores coisas do começo.'],
      ['Activate every waystone you find in villages. You can then travel between them.',
       'Making your own waystone at your base is one of the best early-game moves.'],
      [I('waystones:waystone')], deps=['ferro'], xp=60, items=[('waystones:warp_scroll', 4)],
      sub=('Viagem rápida', 'Fast travel'))
    q(c, 'comida', -2, 1.5, ('Comida de verdade', 'Real food'),
      ["O &eFarmer's Delight&r tem refeições que alimentam muito mais e dão buffs de conforto. Comece pela panela."],
      ["&eFarmer's Delight&r meals are far more filling and grant comfort buffs. Start with the cooking pot."],
      [I('farmersdelight:cooking_pot')], deps=['ferro'],
      items=[('farmersdelight:tomato_seeds', 8), ('farmersdelight:cabbage_seeds', 8)],
      sub=("Farmer's Delight", "Farmer's Delight"))
    q(c, 'megatocha', -4, -1.5, ('Base sem mobs', 'A mob-free base'),
      ['A &eMega Torch&r impede que monstros nasçam num raio grande. Coloque uma no meio da base.'],
      ['The &eMega Torch&r stops monsters from spawning in a large radius. Put one in the middle of your base.'],
      [I('torchmaster:megatorch')], deps=['waystone'], sub=('Bloqueia spawns hostis', 'Blocks hostile spawns'))
    q(c, 'andesite', 4, 0, ('Create: liga de andesito', 'Create: andesite alloy'),
      ['A liga de andesito é a base do &eCreate&r: eixos, engrenagens, prensas.',
       'Ela também é o caminho para energia sem combustível no capítulo de Energia.'],
      ['Andesite alloy is the foundation of &eCreate&r: shafts, cogs, presses.',
       'It is also the path to fuel-free power in the Power chapter.'],
      [I('create:andesite_alloy', 16)], deps=['fornalha'], xp=60, items=[('create:cogwheel', 8)],
      sub=('Porta para o Create', 'Gateway to Create'))
    q(c, 'prensa', 6, 0, ('Prensa mecânica', 'Mechanical press'),
      ["Com uma roda d'água girando, a prensa transforma lingotes em chapas automaticamente."],
      ['With a water wheel turning it, the press turns ingots into plates automatically.'],
      [I('create:mechanical_press')], deps=['andesite'], items=[('create:andesite_casing', 8)],
      sub=('Chapas de metal', 'Metal sheets'))
    q(c, 'baú', 0, 3, ('Organizando os baús', 'Organizing your chests'),
      ['Os baús do &eSophisticated Storage&r aceitam upgrades de tamanho e de automação. Comece por um baú de madeira e melhore com o tempo sem quebrar.'],
      ['&eSophisticated Storage&r chests take size and automation upgrades. Start with a wooden one and upgrade it in place over time.'],
      [I('sophisticatedstorage:chest')], deps=['mochila'], items=[('sophisticatedstorage:stack_upgrade_tier_1', 1)],
      sub=('Sophisticated Storage', 'Sophisticated Storage'))
    q(c, 'planta', 0, -3, ('Planta de Base', 'Base Blueprint'),
      ['A &ePlanta de Base&r (mesa de trabalho + 3 papéis) constrói a base de uma vez: piso redondo, quadrado, octogonal ou hexagonal, com paredes, porta, teto ou cúpula.',
       'Clique direito no ar (ou &bN&r) para o menu; segure e mire para ver o contorno; clique num bloco para construir.',
       '{@pagebreak}',
       'Os blocos vêm do inventário, da mochila e dos baús por perto. &bShift + clique direito no ar&r desfaz e devolve tudo.',
       'Cada planta faz &e8 bases&r; conserte na bigorna com papel. Também pode ser entregue a um &eBubie Construtor&r!'],
      ['The &eBase Blueprint&r (crafting table + 3 paper) builds your base at once: round, square, octagonal or hexagonal floor, with walls, door, roof or dome.',
       'Right-click the air (or &bN&r) for the menu; hold it and aim to see the outline; click a block to build.',
       '{@pagebreak}',
       'Blocks come from your inventory, backpack and nearby chests. &bSneak + right-click the air&r undoes it and gives everything back.',
       'Each blueprint builds &e8 bases&r; repair it with paper in an anvil. You can also hand it to a &eBubie Builder&r!'],
      [I('baseblueprint:base_blueprint')], xp=60, items=[('minecraft:cobblestone', 64), ('minecraft:cobblestone', 64)],
      sub=('Construa sua base em 1 clique', 'Build your base in 1 click'))

    # Novas quests em Primeiros Passos
    q(c, 'bussolas', -4, 0.5, ('Bússolas de Exploração', 'Exploration Compasses'),
      ['A &eNature\'s Compass&r localiza qualquer bioma (inclusive os novos do &eTerralith&r).',
       'A &eExplorer\'s Compass&r encontra estruturas (vilas, fortalezas, masmorras dos YUNG\'s e muito mais).'],
      ['The &eNature\'s Compass&r finds any biome (including new &eTerralith&r biomes).',
       'The &eExplorer\'s Compass&r locates structures (villages, strongholds, YUNG\'s dungeons and more).'],
      [I('naturescompass:naturescompass'), I('explorerscompass:explorerscompass')], deps=['waystone'], xp=60,
      sub=('Ache biomas e estruturas', 'Find biomes and structures'))
    q(c, 'cozinha', -4, 2.5, ('Cozinha e Água Infinita', 'Kitchen & Infinite Water'),
      ['A &eCooking Table&r do Cooking for Blockheads lê todos os baús e geladeiras encostados para cozinhar com um clique.',
       '&aDica de ouro:&r a &eSink&r (pia) fornece &eágua infinita&r para canos — perfeita para alimentar Thermo Generators, reatores e máquinas!'],
      ['The Cooking for Blockheads &eCooking Table&r reads all touching chests and fridges for one-click cooking.',
       '&aPro tip:&r the &eSink&r supplies &einfinite water&r to pipes — ideal for Thermo Generators, reactors and machines!'],
      [I('cookingforblockheads:sink'), I('cookingforblockheads:cooking_table')], deps=['comida'], xp=60,
      sub=('Sink = água infinita', 'Sink = infinite water'))
    q(c, 'upgrades_mochila', 2, 3.5, ('Upgrades de Mochila & Baús', 'Backpack & Chest Upgrades'),
      ['Upgrades transformam sua mochila: &eMagnet Upgrade&r puxa itens do chão e &eFeeding Upgrade&r come automaticamente quando você sente fome.',
       'Nos baús, o &eStorage Controller&r do Sophisticated Storage permite conectar vários baús juntos (inclusive num Storage Bus do AE2).'],
      ['Upgrades transform your backpack: &eMagnet Upgrade&r pulls dropped items and &eFeeding Upgrade&r eats automatically when hungry.',
       'For chests, Sophisticated Storage\'s &eStorage Controller&r links nearby chests together (and works with an AE2 Storage Bus).'],
      [I('sophisticatedbackpacks:feeding_upgrade'), I('sophisticatedbackpacks:magnet_upgrade')],
      deps=['mochila', 'baú'], xp=60, optional=True, sub=('Ímã e autoalimentação', 'Magnet & auto-feeding'))
    q(c, 'lixeiras', -2, 3.5, ('Lixeiras (Trash Cans)', 'Trash Cans'),
      ['Não jogue lixo na lava: &eItem Trash Can&r, &eLiquid Trash Can&r e &eEnergy Trash Can&r descartam excessos com filtro.',
       'E no seu inventário, o &eTrashSlot&r já adiciona um slot de lixeira rápido!'],
      ['Skip the lava pit: &eItem&r, &eLiquid&r and &eEnergy Trash Cans&r void excess with filters.',
       'In your inventory, &eTrashSlot&r also gives you a quick delete slot!'],
      [I('trashcans:item_trash_can')], deps=['baú'], optional=True, sub=('Descarte com filtro', 'Filtered voiding'))

    # ================= Dicas & Utilidades (NOVO) =================
    c = chapter(
        'dicas', '&eDicas & Utilidades', '&eTips & Tricks',
        'tiab:time_in_a_bottle', 2, group='inicio',
        sub=('Gadgets, QoL, construção e segredos do pack', 'Gadgets, QoL, building and pack gems'),
    )
    q(c, 'intro', 0, 0, ('&eTesouros Escondidos do Pack', '&eHidden Gems of the Pack'),
      ['Este capítulo reúne mods úteis de qualidade de vida, exploração, construção e utilidades que já estão no Bubie Pack.',
       'Tudo aqui é &aopcional&r — pegue o que combinar com seu estilo de jogo!'],
      ['This chapter highlights handy quality-of-life, exploration, building and utility mods already in Bubie Pack.',
       'Everything here is &aoptional&r — pick whatever fits your playstyle!'],
      [C], shape='pentagon', size=2.0, sub=('Ferramentas que salvam tempo', 'Time-saving tools'))

    # Ramo esquerda: QoL portátil
    q(c, 'stick', -2.5, -1.5, ('Crafting on a Stick', 'Crafting on a Stick'),
      ['Precisa de uma mesa de trabalho no meio da caverna? A &eCrafting Table on a Stick&r abre a grade 3x3 direto na mão (também há bigorna, cortador de pedra e mesa de ferraria).'],
      ['Need a crafting grid deep in a cave? &eCrafting Table on a Stick&r opens a 3x3 table in hand (anvil, stonecutter and smithing table versions exist too).'],
      [I('crafting_on_a_stick:crafting_table')], deps=['intro'], optional=True, sub=('Mesa portátil', 'Portable crafting'))
    q(c, 'cinto', -2.5, 0.5, ('Tool Belt', 'Tool Belt'),
      ['Guarde várias ferramentas num único cinto (slot Curios) e troque entre elas num menu radial (tecla &bR&r configurável).',
       'Combine com &eBelt Pouches&r na bigorna para aumentar os espaços.'],
      ['Store multiple tools in one belt (Curios slot) and swap via a radial menu.',
       'Combine with &eBelt Pouches&r in an anvil to add more slots.'],
      [I('toolbelt:belt')], deps=['intro'], optional=True, sub=('Menu radial de ferramentas', 'Tool radial wheel'))
    q(c, 'conforto', -2.5, 2.5, ('Conforto & Qualidade de Vida', 'Comfort & Quality of Life'),
      ['&eComforts&r: o &eSleeping Bag&r pula a noite sem mudar seu spawn; a &eHammock&r pula o dia para a noite.',
       '&eCarry On&r: &bShift + clique direito&r com as mãos vazias carrega baús cheios e até mobs pequenos.',
       '&eCosmetic Armor&r: use o visual que quiser por cima da armadura real. &eExtreme Sound Muffler&r: silencie máquinas barulhentas no ícone do inventário!'],
      ['&eComforts&r: the &eSleeping Bag&r skips the night without moving your spawn; the &eHammock&r skips day to night.',
       '&eCarry On&r: &bShift + right-click&r empty-handed to pick up full chests and small mobs.',
       '&eCosmetic Armor&r: wear any look over your real armor. &eExtreme Sound Muffler&r: mute noisy machines from your inventory!'],
      [I('comforts:sleeping_bag_white')], deps=['intro'], optional=True, sub=('Sleeping Bag, Carry On e mais', 'Sleeping Bag, Carry On & more'))

    # Ramo cima: Utilidades poderosas
    q(c, 'villagers', -1, -3, ('Easy Villagers', 'Easy Villagers'),
      ['Chega de empurrar aldeões em barcos! Aperte &bShift + clique direito&r em qualquer aldeão para colocá-lo no inventário.',
       'Use os blocos do mod (&eTrader&r, &eBreeder&r, &eIron Farm&r, &eAuto Trader&r) para trocar e farmar sem lag!'],
      ['No more pushing villagers into boats! &bShift + right-click&r any villager to pick them up.',
       'Use the mod\'s blocks (&eTrader&r, &eBreeder&r, &eIron Farm&r, &eAuto Trader&r) for lag-free trading and farming!'],
      [I('easy_villagers:trader'), I('easy_villagers:iron_farm')], deps=['intro'], xp=60, optional=True,
      sub=('Aldeões em um bloco', 'One-block villagers'))
    q(c, 'tiab', 1.5, -3, ('Time in a Bottle', 'Time in a Bottle'),
      ['Guarda o tempo que você passa jogando enquanto estiver no inventário.',
       'Clique direito numa máquina, fornalha ou plantação para acelerá-la até &e256x&r gastando o tempo acumulado!'],
      ['Accumulates playtime while sitting in your inventory.',
       'Right-click any machine, furnace or crop to tick-accelerate it up to &e256x&r using stored time!'],
      [I('tiab:time_in_a_bottle')], deps=['intro'], xp=60, optional=True, sub=('Acelere máquinas em até 256x', 'Tick-accelerate up to 256x'))
    q(c, 'jetpack', 4, -3, ('Iron Jetpacks', 'Iron Jetpacks'),
      ['Voe com FE construindo jetpacks de vários níveis (madeira até esmeralda/netherite).',
       '&cLembrete:&r o carregamento sem fio do Flux Controller é desativado para jetpacks neste pack — leve um &eAcumulador de Bolso&r da Voltaic ou bateria do Powah para recarregar no inventário!'],
      ['Fly on FE by crafting tiered jetpacks (wood up to emerald/netherite).',
       '&cReminder:&r Flux Controller wireless charging is disabled for jetpacks in this pack — carry a Voltaic &ePocket Accumulator&r or Powah battery to charge in your inventory!'],
      [I('ironjetpacks:strap'), I('ironjetpacks:basic_coil')], deps=['tiab'], xp=60, optional=True,
      sub=('Voo com FE', 'FE flight'))

    # Ramo direita: Mineração, GeOre & Construção
    q(c, 'mining_gadget', 2.5, -1, ('Mining Gadgets', 'Mining Gadgets'),
      ['Um laser de mineração a FE que aceita upgrades na &eModification Table&r: 3x3, Fortune III, Silk Touch, Ímã, Void de pedra e até tochas automáticas!'],
      ['An FE mining laser upgradeable in a &eModification Table&r: 3x3, Fortune III, Silk Touch, Magnet, Void Junk and auto-lights!'],
      [I('mininggadgets:mininggadget_simple'), I('mininggadgets:modificationtable')], deps=['intro'], xp=60, optional=True,
      sub=('Laser de mineração 3x3', '3x3 mining laser'))
    q(c, 'building_gadgets', 2.5, 1, ('Building Gadgets & Sticks', 'Building Gadgets & Sticks'),
      ['&eConstruction Sticks&r estendem paredes e pisos rapidamente no começo do jogo.',
       '&eBuilding Gadgets&r oferece copiar/colar, trocar blocos em área (&eExchanging&r) e limpar terreno (&eDestruction&r). Pode vincular direto na rede AE2!'],
      ['&eConstruction Sticks&r quickly extend walls and floors early on.',
       '&eBuilding Gadgets&r adds copy/paste, area swapping (&eExchanging&r) and clearing (&eDestruction&r). Links directly to an AE2 network!'],
      [I('constructionstick:iron_stick'), I('buildinggadgets2:gadget_building')], deps=['intro'], xp=60, optional=True,
      sub=('Construa em grande escala', 'Large-scale building'))
    q(c, 'decoracao', 5, 1, ('Decoração: Chipped, Rechiseled & Framed', 'Decor: Chipped, Rechiseled & Framed'),
      ['Milhares de variações de blocos para deixar a base bonita:',
       '&eChipped&r: mesas temáticas (Mason, Carpenter, Glassblower...) criam variações de blocos vanilla.',
       '&eRechiseled&r: cinzel portátil com texturas conectadas.',
       '&eFramedBlocks&r e &eCamol&r: rampas, escadas e blocos camufláveis com qualquer textura!'],
      ['Thousands of block variants to spruce up your base:',
       '&eChipped&r: themed benches (Mason, Carpenter, Glassblower...) make vanilla block variants.',
       '&eRechiseled&r: portable chisel with connected textures.',
       '&eFramedBlocks&r & &eCamol&r: slopes, stairs and camo blocks using any texture!'],
      [I('chipped:mason_table'), I('rechiseled:chisel'), I('framedblocks:framed_cube')],
      deps=['building_gadgets'], optional=True, sub=('Estética da base', 'Base aesthetics'))

    # Ramo baixo: Mob Farms, GeOre & Artifacts
    q(c, 'swab', -1, 3, ('Spawn Eggs: Mob Swab', 'Spawn Eggs: Mob Swab'),
      ['O truque clássico do &eMob Grinding Utils&r para conseguir qualquer Spawn Egg:',
       '1. Clique direito num mob com o &eMob Swab&r.',
       '2. Combine o swab usado + sementes + balde de XP líquido para fazer &eGM Chicken Feed&r.',
       '3. Alimente uma galinha com ele — ela vira o Spawn Egg daquele mob (ótimo para &eApothic Spawners&r)!'],
      ['The classic &eMob Grinding Utils&r trick to get any Spawn Egg:',
       '1. Right-click a mob with a &eMob Swab&r.',
       '2. Craft the used swab + seeds + a bucket of fluid XP into &eGM Chicken Feed&r.',
       '3. Feed it to a chicken — it bursts into that mob\'s Spawn Egg (great for &eApothic Spawners&r)!'],
      [I('mob_grinding_utils:mob_swab')], deps=['intro'], xp=60, optional=True,
      sub=('Crie Spawn Eggs', 'Craft Spawn Eggs'))
    q(c, 'mob_farm', -1, 5, ('Farm de Mobs: Mob Masher', 'Mob Farm: Mob Masher'),
      ['&eDreadful Dirt&r gera monstros rapidamente no escuro; &eFans&r empurram tudo para um &eMob Masher&r (que aceita upgrades de Looting e Beheading) e um &eAbsorption Hopper&r coleta itens e XP!'],
      ['&eDreadful Dirt&r rapidly spawns monsters in the dark; &eFans&r push them into a &eMob Masher&r (takes Looting & Beheading upgrades) and an &eAbsorption Hopper&r collects drops and XP!'],
      [I('mob_grinding_utils:saw'), I('mob_grinding_utils:absorption_hopper')], deps=['swab'], xp=60, optional=True,
      sub=('Mob Grinding Utils', 'Mob Grinding Utils'))
    q(c, 'geore', 1.5, 3, ('GeOre: Geodos de Minérios', 'GeOre: Ore Geodes'),
      ['No subsolo existem geodos raros de &eferro, ouro, diamante, esmeralda, quartzo e até ancient debris&r, no estilo dos geodos de ametista.',
       'Os blocos &eBudding&r crescem cristais infinitamente! Use Cardboard Box do Mekanism ou mecanismos para automatizar a colheita.'],
      ['Underground you\'ll find rare geodes of &eiron, gold, diamond, emerald, quartz and even ancient debris&r, like amethyst geodes.',
       '&eBudding&r blocks grow crystal clusters forever! Automate harvesting them for steady resources.'],
      [I('geore:iron_shard', 4)], deps=['intro'], optional=True, sub=('Cristais renováveis de minério', 'Renewable ore crystals'))
    q(c, 'artifacts', 4, 3, ('Artifacts', 'Artifacts'),
      ['Ao explorar baús de masmorras e acampamentos (ou enfrentar &eMimics&r), você encontra &eArtifacts&r equipáveis nos slots Curios.',
       'De visão noturna e pulo duplo a bife infinito — sempre vale abrir os baús de estruturas (com &eLootr&r, cada jogador tem seu próprio loot!).'],
      ['Exploring dungeon chests and campsites (or fighting &eMimics&r) rewards &eArtifacts&r for your Curios slots.',
       'From night vision and double-jump to everlasting beef — always loot structures (with &eLootr&r, every player gets their own loot!).'],
      [T('artifacts:artifacts', 1, 'artifacts:cloud_in_a_bottle')], deps=['intro'], xp=60, optional=True,
      sub=('Relíquias equipáveis', 'Equipable relics'))
