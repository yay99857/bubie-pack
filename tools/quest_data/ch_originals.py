"""Grupo: Exclusivos do Pack (voltaic, bubie, just_reactors)."""
from . import C, I, T, chapter, link, q, rec


def register():
    # ================= Voltaic Dynamics =================
    c = chapter(
        'voltaic', '&bVoltaic Dynamics', '&bVoltaic Dynamics',
        'voltaicdynamics:combustion_generator', 3, group='exclusivos',
        sub=('Tecnologia compacta com FE feita para o pack', 'Compact FE tech made for the pack'),
    )
    link(c, 'primeiros_passos/ferro', -2.5, 0)
    q(c, 'lingote', 0, 0, ('Lingote Voltaico', 'Voltaic Ingot'),
      ['A &eVoltaic Dynamics&r é tecnologia compacta com FE, feita para o Bubie Pack. Tudo começa no &eLingote Voltaico&r.',
       'Para começar sem máquina: &eferro + cobre + redstone&r na mesa dá pó voltaico; derreta na fornalha.',
       'Depois, a Fundidora de Ligas e o Pulverizador rendem bem mais.'],
      ['&eVoltaic Dynamics&r is compact FE tech made for Bubie Pack. Everything starts with the &eVoltaic Ingot&r.',
       'To start without machines: &eiron + copper + redstone&r in the crafting grid makes voltaic dust; smelt it in a furnace.',
       'Later, the Alloy Smelter and the Pulverizer give much more.'],
      [I('voltaicdynamics:voltaic_ingot', 4)], shape='pentagon', size=1.5, xp=60,
      items=[('minecraft:redstone', 16)], deps=['primeiros_passos/ferro'], sub=('Material base', 'Core material'))
    q(c, 'combustao', -2.5, -2, ('Gerador a Combustão', 'Combustion Generator'),
      ['Queima qualquer combustível de fornalha a &e40 FE/t&r: um carvão dá 32.000 FE. Para quando enche, sem desperdiçar.'],
      ['Burns any furnace fuel at &e40 FE/t&r: one coal gives 32,000 FE. It pauses when full instead of wasting fuel.'],
      [I('voltaicdynamics:combustion_generator')], deps=['lingote'], xp=60, items=[('minecraft:coal', 32)],
      sub=('40 FE/t sem desperdício', '40 FE/t, zero waste'))
    q(c, 'termo', -5, -2, ('Gerador Termoelétrico', 'Thermoelectric Generator'),
      ['Energia de graça com &elado quente e lado frio&r: lava, fogo ou magma de um lado; gelo, neve ou água do outro. Até &e100 FE/t&r.',
       'Os blocos se desgastam devagar (a lava esfria, o gelo derrete): troque de vez em quando.'],
      ['Free power from a &ehot side and a cold side&r: lava, fire or magma on one side; ice, snow or water on the other. Up to &e100 FE/t&r.',
       'The blocks wear out slowly (lava cools, ice melts): replace them now and then.'],
      [I('voltaicdynamics:thermoelectric_generator')], deps=['combustao'], xp=60, items=[('minecraft:packed_ice', 8)],
      sub=('Até 100 FE/t passivo', 'Up to 100 FE/t passive'))
    q(c, 'fluido', -2.5, -4, ('Gerador a Fluido', 'Fluid Generator'),
      ['Queima &elava&r (e outros combustíveis líquidos) a &e80 FE/t&r, alimentado por canos: ninguém precisa abastecer.'],
      ['Burns &elava&r (and other liquid fuels) at &e80 FE/t&r, fed by pipes: nobody has to refuel it.'],
      [I('voltaicdynamics:fluid_generator')], deps=['combustao'], xp=60, sub=('80 FE/t com lava', '80 FE/t on lava'))
    q(c, 'acumulador', 0, -3, ('Acumulador', 'Accumulator'),
      ['Guarda &e1.000.000 FE&r e mantém a carga quando quebrado. Só empurra energia para máquinas e cabos, nunca para outras baterias.'],
      ['Stores &e1,000,000 FE&r and keeps its charge when broken. It only pushes energy into machines and cables, never other batteries.'],
      [I('voltaicdynamics:basic_accumulator')], deps=['combustao'], xp=60, sub=('1M FE portátil', '1M FE portable'))
    q(c, 'cabo', 2.5, -2, ('Cabo Voltaico', 'Voltaic Cable'),
      ['Leva energia entre geradores, acumuladores e máquinas, inclusive de outros mods (Mekanism, AE2, Powah, Just Reactors...).'],
      ['Carries energy between generators, accumulators and machines, other mods included (Mekanism, AE2, Powah, Just Reactors...).'],
      [I('voltaicdynamics:voltaic_cable', 8)], deps=['lingote'], items=[('voltaicdynamics:voltaic_cable', 16)],
      sub=('Compatível com todo FE', 'Works with all FE'))
    q(c, 'fornalha', 5, -2, ('Fornalha Elétrica', 'Electric Furnace'),
      ['Derrete qualquer receita de fornalha com energia, &eduas vezes mais rápido&r. Aceita melhorias.'],
      ['Smelts any furnace recipe on power, &etwice as fast&r. Takes upgrades.'],
      [I('voltaicdynamics:electric_furnace')], deps=['cabo', 'galvanica'], xp=60, sub=('2x mais rápida', '2x faster smelting'))
    q(c, 'fundidora', 2.5, 0.5, ('Fundidora de Ligas', 'Alloy Smelter'),
      ['Faz &eLingote Voltaico&r e &eLiga Galvânica&r direto dos lingotes ou dos pós, rendendo mais que à mão. Também fabrica os chips do &eBubie&r!'],
      ['Makes &eVoltaic Ingots&r and &eGalvanic Alloy&r straight from ingots or dusts, giving more than by hand. Also crafts &eBubie&r chips!'],
      [I('voltaicdynamics:alloy_smelter')], deps=['cabo'], xp=60, items=[('minecraft:redstone', 16)],
      sub=('Ligas e chips do Bubie', 'Alloys & Bubie chips'))
    q(c, 'pulverizador', 5, 0.5, ('Pulverizador', 'Pulverizer'),
      ['Minério de ferro, cobre ou ouro vira &e2 pós&r; minério bruto rende 1 pó e chance de outro. Derreta os pós na Fornalha Elétrica.'],
      ['Iron, copper or gold ore becomes &e2 dusts&r; raw ore gives 1 dust and a chance of another. Smelt the dusts in the Electric Furnace.'],
      [I('voltaicdynamics:pulverizer')], deps=['fundidora'], xp=60, sub=('Duplicação compacta', 'Compact ore doubling'))
    q(c, 'galvanica', 0, 2.5, ('Liga Galvânica', 'Galvanic Alloy'),
      ['Feita só na &eFundidora de Ligas&r: Lingote Voltaico + ouro + redstone. É uma liga, como as do Mekanism: não tem pó nem sai da fornalha.',
       'É o material do nível avançado (Fornalha Elétrica, Acumulador Avançado, melhorias e chips do Bubie).'],
      ['Made only in the &eAlloy Smelter&r: Voltaic Ingot + gold + redstone. It is an alloy, like Mekanism\'s: no dust, and it never comes out of a furnace.',
       'It is the material for the advanced tier (Electric Furnace, Advanced Accumulator, upgrades and Bubie chips).'],
      [I('voltaicdynamics:galvanic_alloy', 4)], deps=['fundidora'], items=[('minecraft:gold_ingot', 8)],
      sub=('Tier avançado Voltaic', 'Advanced Voltaic tier'))
    q(c, 'melhorias', 7.5, 0.5, ('Melhorias', 'Upgrades'),
      ['Cada máquina tem 2 espaços de melhoria: &eVelocidade&r (mais rápida, gasta mais) e &eEficiência&r (gasta menos).'],
      ['Each machine has 2 upgrade slots: &eSpeed&r (faster, uses more) and &eEfficiency&r (uses less).'],
      [I('voltaicdynamics:speed_upgrade'), I('voltaicdynamics:efficiency_upgrade')], deps=['pulverizador'], xp=60,
      sub=('Velocidade e Eficiência', 'Speed & Efficiency'))
    q(c, 'acumulador2', 0, 5, ('Acumulador Avançado', 'Advanced Accumulator'),
      ['Guarda &e8.000.000 FE&r e passa &e10.000 FE/t&r.'],
      ['Stores &e8,000,000 FE&r and moves &e10,000 FE/t&r.'],
      [I('voltaicdynamics:advanced_accumulator')], deps=['galvanica', 'acumulador'], xp=120,
      items=[('voltaicdynamics:voltaic_ingot', 16), ('voltaicdynamics:galvanic_alloy', 8)],
      sub=('8M FE / 10k FE/t', '8M FE / 10k FE/t'))
    q(c, 'bolso', -2.5, 5, ('Acumulador de Bolso', 'Pocket Accumulator'),
      ['Carrega o que você segura e veste direto do inventário — perfeito para jetpacks e também recarrega o Bubie sem se gastar!'],
      ['Charges what you hold and wear straight from your inventory — great for jetpacks and recharges a Bubie without being consumed!'],
      [I('voltaicdynamics:pocket_accumulator')], deps=['acumulador2'], xp=60, sub=('Carregador de inventário', 'Inventory charger'))
    q(c, 'logistica', -2.5, 2.5, ('Cabos de Itens e Fluidos', 'Item and Fluid Cables'),
      ['Conectores de &epuxar / entregar / desligado&r, sem itens em trânsito (sem lag). Use a &eChave Voltaica&r para configurar cada braço.'],
      ['&ePull / deliver / off&r connectors with no items in transit (no lag). Use the &eVoltaic Wrench&r to set each arm.'],
      [I('voltaicdynamics:item_cable', 4), I('voltaicdynamics:fluid_cable', 4)], deps=['chave'],
      sub=('Transporte sem lag', 'Lag-free transport'))
    q(c, 'chave', -5, 2.5, ('Chave Voltaica', 'Voltaic Wrench'),
      ['Clique direito gira a máquina; com &bShift&r, pega o bloco com o conteúdo dentro.'],
      ['Right-click turns a machine; &bShift&r-click to pick up the block keeping its contents.'],
      [I('voltaicdynamics:voltaic_wrench')], deps=['lingote'], sub=('Gira e recolhe máquinas', 'Rotates & picks up machines'))
    q(c, 'tanque', -5, 5, ('Tanque de Fluidos', 'Fluid Tank'),
      ['Guarda fluido e não perde nada ao ser quebrado; o ícone mostra o quanto está cheio.'],
      ['Stores fluid and keeps it when broken; its icon shows how full it is.'],
      [I('voltaicdynamics:fluid_tank')], deps=['logistica'], sub=('Tanque portátil', 'Portable tank'))

    # ================= Bubie =================
    c = chapter(
        'bubie', '&eBubie', '&eBubie',
        'bubie:bubie', 4, group='exclusivos',
        sub=('Seus robozinhos ajudantes em moletom', 'Your little robot helpers in hoodies'),
    )
    link(c, 'voltaic/lingote', -2.5, 0)
    q(c, 'bubie', 0, 0, ('Seu Bubie', 'Your Bubie'),
      ['O &eBubie&r é um robozinho ajudante: segue você, carrega itens e, com uma tarefa e uma área, junta recursos sozinho e guarda num baú.',
       'No Bubie Pack ele é feito com &elingotes voltaicos&r (capítulo Voltaic Dynamics), vidro, redstone e lã preta. Clique no chão com ele para ligar; clique direito nele abre o menu.',
       '{@pagebreak}',
       '&bShift + clique&r com a mão vazia guarda o Bubie no inventário, com tudo o que ele carrega.',
       'Ele é um robô: funciona com &eredstone&r (um pó = 5 minutos de trabalho) ou uma bateria com FE no slot de combustível. &cCarvão não serve.&r'],
      ['&eBubie&r is a little helper robot: it follows you, carries items and, given a job and an area, gathers resources on its own and stores them in a chest.',
       'In Bubie Pack it is made with &evoltaic ingots&r (Voltaic Dynamics chapter), glass, redstone and black wool. Click the ground with it to switch it on; right-click it to open its menu.',
       '{@pagebreak}',
       '&bShift + click&r with an empty hand folds the Bubie into your inventory, with everything it carries.',
       'It is a robot: it runs on &eredstone&r (one dust = 5 minutes of work) or an FE battery in its fuel slot. &cCoal does not work.&r'],
      [I('bubie:bubie')], shape='pentagon', size=1.5, xp=60, items=[('minecraft:redstone', 32)],
      deps=['voltaic/lingote'], sub=('O coração do pack', 'The heart of the pack'))
    q(c, 'prancheta', 2.5, -1.5, ('Prancheta do Bubie', 'Bubie Clipboard'),
      ['&bShift + clique&r num baú e depois clique no Bubie: ele guarda tudo ali e trabalha &eem volta do baú&r (o raio se ajusta com − e + na aba Área do menu). A Pedreira e o Escavador cavam na frente do baú, nunca embaixo da base.',
       'Quer uma área exata? Clique antes em &e2 blocos&r (os cantos). Qualquer bloco com inventário serve: baús, Sophisticated Storage, gavetas, cofres do Create. Para o AE2, ponha um Storage Bus no baú.'],
      ['&bShift + click&r a chest, then click the Bubie: it stores everything there and works &earound the chest&r (set the radius with − and + in the Area tab). The Quarry and the Digger dig in front of the chest, never under your base.',
       'Want an exact area? Click &e2 blocks&r (the corners) first. Any block with an inventory works: chests, Sophisticated Storage, drawers, Create vaults. For AE2, put a Storage Bus on the chest.'],
      [I('bubie:bubie_clipboard')], deps=['bubie'], items=[('minecraft:chest', 2)], sub=('Define baú e área', 'Sets chest & area'))
    q(c, 'tarefas', 2.5, 1.5, ('As tarefas', 'The jobs'),
      ['No menu, escolha &eTrabalhar&r e a tarefa:',
       '&eLenhador&r derruba a árvore inteira e replanta. &eEscavador&r tira areia, cascalho, terra e argila.',
       '&ePedreira&r escava a área e deixa uma escada; tampa lava e água com pedregulho. &eFazendeiro&r colhe e replanta (Mystical Agriculture também).',
       '&eMinerador&r pega veios expostos ou abre túneis. &eColetor&r junta os itens do chão.',
       'Dê a ferramenta certa no slot dele: ele para antes de ela quebrar.'],
      ['In the menu, pick &eWork&r and a job:',
       '&eLumberjack&r fells whole trees and replants. &eDigger&r takes sand, gravel, dirt and clay.',
       '&eQuarry&r digs out the area and leaves a staircase; plugs lava and water with cobblestone. &eFarmer&r harvests and replants (Mystical Agriculture too).',
       '&eMiner&r takes exposed veins or digs tunnels. &eCollector&r gathers items on the ground.',
       'Put the right tool in its slot: it stops before the tool breaks.'],
      [C], deps=['bubie'], sub=('8 profissões disponíveis', '8 available jobs'))
    q(c, 'visual', -2.5, 2, ('Editar meu Bubie', 'Edit my Bubie'),
      ['Na aba &eStatus&r do menu, &e✎ Editar meu Bubie&r troca a cor do casco, do moletom e da luz da tela, os olhos e a boca.',
       'Todo mundo no servidor vê o seu visual.'],
      ['In the &eStatus&r tab of the menu, &e✎ Edit my Bubie&r changes the casing, hoodie and screen-light colours, the eyes and the mouth.',
       'Everyone on the server sees your look.'],
      [C], deps=['bubie'], optional=True, sub=('Cores, olhos e boca', 'Colors, eyes & mouth'))
    q(c, 'estacao', 5, -1.5, ('Estação do Bubie', 'Bubie Station'),
      ['A casa do Bubie: guarda 27 pilhas e &erecarrega&r o Bubie com &eFE de qualquer cabo&r (Powah, Mekanism, Flux Networks, Voltaic) ou com carvão.',
       'Marque com &bShift + clique&r da Prancheta. Com casa, ele volta sozinho para carregar e descansa à noite: ligue a estação na energia e ele nunca para.',
       '{@pagebreak}',
       'Receita do pack: lingotes voltaicos e um &eAcumulador Básico&r da Voltaic. Um &eAcumulador de Bolso&r (ou tablet do Mekanism) no slot de combustível do Bubie também o recarrega, sem se gastar.',
       'Para ele trabalhar com você longe, carregue o chunk pelo FTB Chunks.'],
      ['The Bubie\'s home: holds 27 stacks and &echarges&r the Bubie with &eFE from any cable&r (Powah, Mekanism, Flux Networks, Voltaic) or with coal.',
       'Mark it with &bShift + click&r of the Clipboard. With a home it goes back to charge on its own and rests at night: power the station and it never stops.',
       '{@pagebreak}',
       'Pack recipe: voltaic ingots and a Voltaic &eBasic Accumulator&r. A &ePocket Accumulator&r (or Mekanism energy tablet) in the fuel slot of the Bubie charges it too, without being used up.',
       'To keep it working while you are away, force-load the chunk with FTB Chunks.'],
      [I('bubie:bubie_station')], deps=['prancheta'], xp=60, items=[('minecraft:coal_block', 4)],
      sub=('Casa e carregador FE', 'Home & FE charger'))
    q(c, 'chips', 5, 1.5, ('Chips de melhoria', 'Upgrade chips'),
      ['Quatro slots de chip: &eVelocidade&r, &eArmazenamento&r (+9 espaços), &eAlcance&r (áreas maiores), &eÍmã&r, &eFundição&r (minério sai em barra) e &eEficiência&r.',
       'No pack, os chips saem da &eFundidora de Ligas&r da Voltaic: 2 ligas galvânicas, 4 redstone e a peça do chip (açúcar, bússola, funil...). Veja no EMI.',
       'Clique no Bubie com o chip para instalar.'],
      ['Four chip slots: &eSpeed&r, &eStorage&r (+9 slots), &eRange&r (bigger areas), &eMagnet&r, &eSmelting&r (ores come out as ingots) and &eEfficiency&r.',
       'In the pack, chips come out of Voltaic\'s &eAlloy Smelter&r: 2 galvanic alloy, 4 redstone and the chip\'s part (sugar, compass, hopper...). Check EMI.',
       'Click the Bubie with a chip to install it.'],
      [T('bubie:chips', 1, 'bubie:chip_speed')], deps=['tarefas'],
      items=[('minecraft:redstone', 16), ('voltaicdynamics:galvanic_alloy', 4)], sub=('Até 4 chips por Bubie', 'Up to 4 chips per Bubie'))
    q(c, 'construtor', 2.5, 4, ('Bubie Construtor', 'Bubie the Builder'),
      ['Com a &ePlanta de Base&r, o Bubie constrói para você: configure a planta (forma, tamanho, material), leve o Bubie até o lugar e clique nele com ela. Ou olhe para o lugar e aperte &eConstruir com Bubie&r no menu da planta.',
       'Ele levanta a base bloco por bloco, pegando o material no baú dele. Se acabar, espera: ponha um &eLenhador&r ou uma &ePedreira&r enchendo o mesmo baú e eles trabalham em equipe.'],
      ['With the &eBase Blueprint&r, the Bubie builds for you: set up the blueprint (shape, size, material), take the Bubie to the spot and click it with the blueprint. Or look at the spot and press &eBuild with Bubie&r in the blueprint menu.',
       'It raises the base block by block, taking the blocks from its chest. When they run out it waits: set a &eLumberjack&r or a &eQuarry&r filling the same chest and they work as a team.'],
      [I('baseblueprint:base_blueprint')], deps=['tarefas', 'programa'], items=[('minecraft:spruce_planks', 64)],
      sub=('Levanta bases bloco a bloco', 'Raises bases block by block'))
    q(c, 'entregador', 5, 4, ('Bubie Entregador', 'Bubie the Courier'),
      ['O &eEntregador&r esvazia os baús, funis e saídas de fornalha da área dele e leva tudo para o baú dele (ou organiza baús marcados com Item Frames).',
       'Use para trazer a madeira do Lenhador até a base, ou para alimentar o &eConstrutor&r: se o baú de destino é de um Construtor, ele leva só o que a planta ainda precisa.'],
      ['The &eCourier&r empties chests, hoppers and furnace outputs in its area into its chest (or sorts chests marked with Item Frames).',
       'Use it to bring the Lumberjack\'s wood home, or to feed the &eBuilder&r: when the destination chest is a Builder\'s, it carries only what the blueprint still needs.'],
      [C], deps=['tarefas'], items=[('minecraft:chest', 4)], sub=('Coleta e organização', 'Gathering & sorting'))
    q(c, 'dj', -2.5, -2, ('Bubie DJ', 'Bubie the DJ'),
      ['Na aba &eDJ&r do menu, o Bubie toca o &edisco de música&r do slot da aba (de qualquer mod) e links de &e.mp3/.ogg&r, Dropbox, Google Drive ou Audius, para todo mundo por perto.',
       'A tela vira um equalizador, ele dança, e os Bubies em volta dançam junto. Dá para pular música e ajustar o volume.'],
      ['In the &eDJ&r tab of its menu, the Bubie plays the &emusic disc&r in the DJ tab slot (from any mod) and &e.mp3/.ogg&r, Dropbox, Google Drive or Audius links, for everyone nearby.',
       'Its screen becomes an equalizer, it dances, and the Bubies around dance along. You can skip songs and set the volume.'],
      [C], deps=['bubie'], items=[('minecraft:music_disc_cat', 1)], optional=True, sub=('Jukebox ambulante', 'Walking jukebox'))
    q(c, 'programa', 5, 6.5, ('Chip de programa', 'Program Chip'),
      ['No Bubie Pack, o &eMinerador&r, o &eConstrutor&r, o &eEntregador&r e o &eGuarda&r só trabalham com um &echip de programa&r instalado.',
       'Ele sai da &eFundidora de Ligas&r da Voltaic: 2 ligas galvânicas, 1 diamante e 4 redstone.'],
      ['In Bubie Pack, the &eMiner&r, &eBuilder&r, &eCourier&r and &eGuard&r only work with a &eProgram Chip&r installed.',
       'It comes out of Voltaic\'s &eAlloy Smelter&r: 2 galvanic alloy, 1 diamond and 4 redstone.'],
      [I('bubie:chip_program')], deps=['chips'], items=[('voltaicdynamics:galvanic_alloy', 2)],
      sub=('Libera tarefas avançadas', 'Unlocks advanced jobs'))
    q(c, 'guarda', 7.5, 6.5, ('Bubie Guarda', 'Bubie the Guard'),
      ['Dê uma &earma&r ao Bubie e escolha &eGuarda&r: ele enfrenta os monstros que entram na área (ou em volta da Estação), junta o que eles largam e fica de vigia à noite.',
       'Ele deixa os &ecreepers&r em paz: acertar um de perto só faz ele explodir na sua base.'],
      ['Give the Bubie a &eweapon&r and pick &eGuard&r: it fights the monsters that walk into its area (or around the Station), picks up their drops and keeps watch at night.',
       'It leaves &ecreepers&r alone: hitting one up close only makes it blow up in your base.'],
      [C], deps=['programa'], items=[('minecraft:iron_sword', 1)], sub=('Vigia da base', 'Base sentry'))
    q(c, 'amigo', 7.5, 0, ('Um amigo para o Bubie', 'A friend for your Bubie'),
      ['Seu Bubie já sabe trabalhar. Junte &e256 troncos&r (deixe o Lenhador fazer isso) e ganhe &eoutro Bubie&r para montar a sua equipe.',
       'No singleplayer você pode ter até &e12 Bubies&r ligados ao mesmo tempo (em servidor, até &e3 por jogador&r).'],
      ['Your Bubie knows the job. Gather &e256 logs&r (let the Lumberjack do it) and get &eanother Bubie&r to build your crew.',
       'In singleplayer you can have up to &e12 Bubies&r active at once (on a server, up to &e3 per player&r).'],
      [T('minecraft:logs', 256, 'minecraft:oak_log')], deps=['estacao', 'chips'], shape='gear', size=1.5, xp=250,
      items=[('bubie:bubie', 1)], sub=('Ganhe um 2º Bubie!', 'Earn a 2nd Bubie!'))

    # Novas quests do Bubie (novidades da 2.6.x)
    q(c, 'discos', 0, -2.5, ('HD & SSD do Bubie', 'Bubie HDD & SSD'),
      ['Tudo o que o Bubie carrega fica gravado no &edisco&r dele: &eHD&r guarda 18 espaços; &eSSD&r dobra para &e36 espaços&r!',
       'Se você tirar o disco, a carga vai junto — ótimo para trocar ou transportar inventários inteiros.'],
      ['Everything a Bubie carries is saved on its &edrive&r: an &eHDD&r holds 18 slots; an &eSSD&r doubles it to &e36 slots&r!',
       'Pull the drive out and the items come with it — great for swapping or moving whole inventories.'],
      [I('bubie:hard_drive'), I('bubie:solid_state_drive')], deps=['bubie'], xp=60,
      items=[('voltaicdynamics:voltaic_ingot', 8)], sub=('18 ou 36 espaços', '18 or 36 slots'))
    q(c, 'sem_fio', 7.5, -2.5, ('Estação Sem Fio', 'Wireless Station'),
      ['&bShift + clique&r numa Estação do Bubie para vincular o aparelho.',
       'Clique direito em qualquer lugar para ver onde estão os Bubies daquela estação, o que estão fazendo e até &eabastecer o combustível à distância&r!'],
      ['&bShift + click&r a Bubie Station to link this handheld.',
       'Right-click anywhere to see where its Bubies are, what they are doing and even &erefuel the station remotely&r!'],
      [I('bubie:wireless_station')], deps=['estacao'], xp=120, items=[('minecraft:redstone_block', 4)],
      sub=('Rastreie e abasteça de longe', 'Track & refuel remotely'))
    q(c, 'roupas', -5, 2, ('Roupas 3D (Outfits)', '3D Outfits'),
      ['Na aba &eRoupas&r do editor do Bubie você encontra visuais 3D completos (Papai Noel, Elfo, Empregada) e a opção de usar o chapéu da profissão por cima!'],
      ['In the &eOutfits&r tab of the Bubie editor you will find full 3D outfits (Santa, Elf, Maid) plus an option to keep the job hat on top!'],
      [C], deps=['visual'], optional=True, sub=('Papai Noel, Elfo e Empregada', 'Santa, Elf & Maid'))

    # ================= Just Reactors (NOVO — mod autoral do pack!) =================
    c = chapter(
        'just_reactors', '&aJust Reactors', '&aJust Reactors',
        'justreactors:reactor_controller', 5, group='exclusivos',
        sub=('Reatores, turbinas a vapor e baterias multibloco', 'Multiblock reactors, steam turbines and batteries'),
    )
    q(c, 'materiais', 0, 0, ('Urânio & Grafite', 'Uranium & Graphite'),
      ['&eJust Reactors&r é o mod de energia multibloco feito para o Bubie Pack.',
       'O &eUrânio&r vem do minério do All the Ores (camadas baixas / deepslate).',
       'O &eGrafite&r sai derretendo &ecarvão ou carvão vegetal&r numa fornalha!'],
      ['&eJust Reactors&r is the multiblock power mod made for Bubie Pack.',
       '&eUranium&r comes from All the Ores veins (deep underground / deepslate).',
       '&eGraphite&r is made by smelting &ecoal or charcoal&r in a furnace!'],
      [T('c:ingots/uranium', 8, 'justreactors:uranium_ingot'), T('c:ingots/graphite', 16, 'justreactors:graphite_ingot')],
      shape='pentagon', size=1.5, xp=60, items=[('justreactors:graphite_ingot', 16)],
      sub=('Combustível e moderador', 'Fuel & moderator'))
    q(c, 'carcaca', 2.5, 0, ('Carcaça & Vidro do Reator', 'Reactor Casing & Glass'),
      ['Um reator vai de &e3x3x3&r até &e32x32x32&r. As arestas e cantos precisam ser de &eCarcaça de Reator&r; as paredes podem usar &eVidro de Reator&r para ver o interior.'],
      ['A reactor can be anywhere from &e3x3x3&r up to &e32x32x32&r. Edges and corners must be &eReactor Casing&r; faces can use &eReactor Glass&r to see inside.'],
      [I('justreactors:reactor_casing', 24), I('justreactors:reactor_glass', 8)], deps=['materiais'], xp=60,
      sub=('Estrutura 3x3x3 até 32x32x32', '3x3x3 to 32x32x32 shell'))
    q(c, 'nucleo', 5, 0, rec('Coração do Reator', 'Heart of the Reactor'),
      ['Coloque &eHastes de Combustível&r em colunas verticais dentro do reator e uma &eHaste de Controle&r no teto acima de cada coluna.',
       'O &eControlador de Reator&r vai em uma das paredes e mostra geração, temperatura e eficiência.',
       '&aDica:&r preencher o espaço entre as hastes com moderadores (água, blocos de grafite, diamante ou esmeralda) resfria e melhora o rendimento!'],
      ['Stack &eReactor Fuel Rods&r vertically inside the reactor with a &eReactor Control Rod&r on the roof above each column.',
       'The &eReactor Controller&r goes on any wall and displays output, heat and efficiency.',
       '&aTip:&r filling the space between rods with moderators (water, graphite, diamond or emerald blocks) cools the core and boosts efficiency!'],
      [I('justreactors:reactor_controller'), I('justreactors:reactor_fuel_rod', 2), I('justreactors:reactor_control_rod')],
      deps=['carcaca'], xp=120, size=1.3, items=[('justreactors:reactor_fuel_rod', 2)],
      sub=('Controlador + Hastes', 'Controller + Rods'))
    q(c, 'portas', 5, -2.5, ('Portas de Energia e Acesso', 'Power Tap & Access Port'),
      ['Para um reator passivo (gera FE direto): coloque uma &eSaída de Energia&r (Power Tap) e ao menos uma &ePorta de Acesso&r (para entrar Urânio e sair Cianita).',
       'Conecte cabos de FE (Voltaic, Pipez, Mekanism ou Flux) na Saída de Energia e ligue o reator no Controlador!'],
      ['For a passive reactor (direct FE): place a &eReactor Power Tap&r and at least one &eReactor Access Port&r (Uranium in, Cyanite out).',
       'Connect FE cables (Voltaic, Pipez, Mekanism or Flux) to the Power Tap and toggle the reactor on in the Controller!'],
      [I('justreactors:reactor_power_tap'), I('justreactors:reactor_access_port', 2)], deps=['nucleo'], xp=120,
      sub=('Reator passivo (FE direto)', 'Passive reactor (direct FE)'))
    q(c, 'cianita', 7.5, -2.5, ('Reprocessador de Cianita', 'Cyanite Reprocessor'),
      ['O reator transforma Urânio gasto em &eCianita&r.',
       'O &eReprocessador de Cianita&r converte &e2 Cianita + 1.000 mB de Água + 20.000 FE&r em &e1 Barra de Blutônio&r — que volta para o reator como combustível!'],
      ['The reactor turns burnt Uranium into &eCyanite&r.',
       'The &eCyanite Reprocessor&r turns &e2 Cyanite + 1,000 mB Water + 20,000 FE&r into &e1 Blutonium Ingot&r — recyclable straight back into your reactor!'],
      [I('justreactors:cyanite_reprocessor'), I('justreactors:blutonium_ingot')], deps=['portas'], xp=120,
      items=[('justreactors:cyanite_ingot', 8)], sub=('Reciclagem de combustível', 'Fuel recycling'))

    # Ramo ativo: Refrigerante -> Trocador de Calor -> Turbina
    q(c, 'refrigerante', 7.5, 0, ('Reator Ativo (Vapor)', 'Active Reactor (Steam)'),
      ['Quer muito mais energia? Troque a Saída de Energia por &ePortas de Refrigerante&r (clique direito alterna Entrada / Saída).',
       'Alimente com &eÁgua&r (ex.: Sink do Cooking for Blockheads) para ferver em &eVapor&r direto para a Turbina — ou use &eRefrigerante&r para o Trocador de Calor!'],
      ['Want far more power? Swap the Power Tap for &eReactor Coolant Ports&r (right-click toggles Input / Output).',
       'Feed &eWater&r (e.g. a Cooking for Blockheads Sink) to boil into &eSteam&r for a Turbine — or use &eCoolant&r for a Heat Exchanger!'],
      [I('justreactors:reactor_coolant_port', 2)], deps=['nucleo'], xp=120,
      sub=('Modo resfriado a fluido', 'Actively cooled mode'))
    q(c, 'trocador', 10, -2, ('Trocador de Calor', 'Heat Exchanger'),
      ['O &eTrocador de Calor&r multibloco esfria &eRefrigerante Quente&r do reator de volta em Refrigerante frio (circuito fechado) enquanto ferve Água em Vapor.',
       'Monte uma caixa com &eCarcaça&r nas arestas, &eVidro&r, &eControlador&r, &ePortas de Fluido&r (clique direito alterna os 3 modos) e &eTubos&r dentro.'],
      ['The multiblock &eHeat Exchanger&r cools &eHot Coolant&r from the reactor back into cold Coolant (closed loop) while boiling Water into Steam.',
       'Build a shell with &eCasing&r edges, &eGlass&r, &eController&r, &eFluid Ports&r (right-click cycles the 3 modes) and &eTubes&r inside.'],
      [I('justreactors:heat_exchanger_controller'), I('justreactors:heat_exchanger_casing', 16),
       I('justreactors:heat_exchanger_tube', 4), I('justreactors:heat_exchanger_fluid_port', 2)],
      deps=['refrigerante'], xp=120, optional=True, sub=('Circuito fechado de refrigerante', 'Closed coolant loop'))
    q(c, 'turbina', 10, 0.5, ('Turbina a Vapor', 'Steam Turbine'),
      ['A &eTurbina a Vapor&r multibloco (mínimo &e5x4x5&r) gera energia massiva a partir do vapor do reator.',
       'Monte a carcaça com &eControlador&r, &ePorta de Fluido&r (entrada de vapor + saída de água condensada) e &eSaída de Energia&r.'],
      ['The multiblock &eSteam Turbine&r (min &e5x4x5&r) produces massive FE from reactor steam.',
       'Build the shell with a &eController&r, &eFluid Ports&r (steam in + condensed water out) and a &ePower Tap&r.'],
      [I('justreactors:turbine_controller'), I('justreactors:turbine_casing', 24),
       I('justreactors:turbine_fluid_port', 2), I('justreactors:turbine_power_tap')],
      deps=['refrigerante'], xp=250, size=1.3, shape='hexagon', sub=('Geração massiva de FE', 'Massive FE generation'))
    q(c, 'rotor', 12.5, 0.5, ('Rotor & Bobinas da Turbina', 'Turbine Rotor & Coils'),
      ['Dentro da turbina: coloque o &eMancal de Rotor&r numa parede, estenda o &eEixo de Rotor&r até o lado oposto e encaixe &ePás de Rotor&r nele.',
       'Envolva a ponta do eixo com anéis de blocos condutores (ferro, ouro, diamante, esmeralda ou platina) como &ebobinas&r para gerar FE — e veja o rotor girar animado pelo vidro!'],
      ['Inside the turbine: place the &eRotor Bearing&r on one wall, run &eRotor Shafts&r across and attach &eRotor Blades&r along it.',
       'Surround one end of the shaft with rings of metal/gem blocks (iron, gold, diamond, emerald or platinum) as &ecoils&r to generate FE — and watch it spin through the glass!'],
      [I('justreactors:turbine_rotor_bearing'), I('justreactors:turbine_rotor_shaft', 4),
       I('justreactors:turbine_rotor_blade', 8)],
      deps=['turbina'], xp_levels=5, items=[('justreactors:turbine_glass', 16), ('minecraft:gold_block', 8)],
      sub=('Pás + blocos de bobina', 'Blades + coil blocks'))

    # Ramo inferior: Bateria multibloco & Redstone
    q(c, 'bateria', 5, 2.5, ('Bateria Multibloco', 'Multiblock Battery'),
      ['Precisa guardar dezenas de milhões de FE do seu reator? Monte uma &eBateria Multibloco&r!',
       'Caixa de &eCarcaça da Bateria&r nas arestas, &eTerminal&r, &ePortas de Energia&r (clique direito alterna Entrada / Saída) e &eCélulas de Bateria&r por dentro. O Terminal também carrega itens!'],
      ['Need to store tens of millions of FE from your reactor? Build a &eMultiblock Battery&r!',
       'Shell of &eBattery Casing&r on the edges, a &eBattery Terminal&r, &ePower Ports&r (right-click toggles In / Out) and &eBattery Cells&r inside. The Terminal charges items too!'],
      [I('justreactors:battery_controller'), I('justreactors:battery_casing', 16),
       I('justreactors:battery_cell', 2), I('justreactors:battery_power_port', 2)],
      deps=['nucleo'], xp=120, sub=('Banco gigante de FE', 'Giant FE bank'))
    q(c, 'redstone_reator', 7.5, 2.5, ('Automação por Redstone', 'Redstone Automation'),
      ['Combine o &eSensor de Redstone da Bateria&r com a &ePorta de Redstone do Reator&r para desligar o reator automaticamente quando a bateria passar de 80% e religar abaixo de 20% — zero desperdício de Urânio!'],
      ['Pair a &eBattery Redstone Sensor&r with a &eReactor Redstone Port&r to shut the reactor off automatically above 80% charge and turn it back on below 20% — zero wasted Uranium!'],
      [I('justreactors:reactor_redstone_port'), I('justreactors:battery_redstone_sensor')],
      deps=['bateria'], optional=True, sub=('Liga/desliga automático', 'Auto on/off control'))
