"""Grupo: Magia, Encantamentos & Recursos (apotheosis, ars, mystical, hnn, abelhas)."""
from . import C, D, I, chapter, q, rec


def register():
    # ================= Apotheosis (NOVO) =================
    c = chapter(
        'apotheosis', '&5Apotheosis', '&5Apotheosis',
        'apotheosis:reforging_table', 15, group='magia_recursos',
        sub=('World Tiers, Gemas, Encantamento Apótico e Spawners', 'World Tiers, Gems, Apothic Enchanting & Spawners'),
    )
    q(c, 'world_tiers', 0, 0, ('&5World Tiers & Invasores', '&5World Tiers & Invaders'),
      ['O &eApotheosis&r transforma o combate, o loot e os encantamentos do Minecraft!',
       'Aperte &bCtrl + T&r para abrir a tela de &eWorld Tiers&r: &7Haven&r → &aFrontier&r → &9Ascent&r → &5Summit&r → &6Pinnacle&r.',
       '{@pagebreak}',
       'Subir o World Tier torna os mobs mais fortes, mas libera equipamentos de raridade maior (Épico/Mítico), gemas melhores e limites mais altos na mesa de encantamento!',
       'Chefes invasores aparecem de tempos em tempos com um aviso no chat e um raio de luz — derrote-os para saquear equipamentos com afixos e gemas.'],
      ['&eApotheosis&r overhauls combat, loot and enchanting!',
       'Press &bCtrl + T&r to open the &eWorld Tiers&r screen: &7Haven&r → &aFrontier&r → &9Ascent&r → &5Summit&r → &6Pinnacle&r.',
       '{@pagebreak}',
       'Advancing World Tiers makes mobs tougher, but unlocks higher-rarity loot (Epic/Mythic), stronger gems and higher enchanting caps!',
       'Apothic Invader bosses spawn periodically with a chat alert and beam of light — defeat them for affixed gear and gems.'],
      [C], shape='pentagon', size=2.0, sub=('Aperte Ctrl+T para World Tiers', 'Press Ctrl+T for World Tiers'))

    # Ramo esquerda: Gear & Gemas
    q(c, 'salvaging', -2.5, -1.5, ('Salvaging Table & Gem Dust', 'Salvaging Table & Gem Dust'),
      ['Desmonte equipamentos com afixos na &eSalvaging Table&r para ganhar materiais de raridade (Comum até Mítico).',
       'Para fazer &eGem Dust&r: jogue gemas no chão e derrube uma &ebigorna&r em cima delas!'],
      ['Break down affixed gear in a &eSalvaging Table&r for rarity materials (Common up to Mythic).',
       'To make &eGem Dust&r: drop gems on the ground and drop an &eanvil&r on top of them!'],
      [I('apotheosis:salvaging_table'), I('apotheosis:gem_dust', 4)], deps=['world_tiers'], xp=60,
      sub=('Recicle loot e triture gemas', 'Recycle loot & crush gems'))
    q(c, 'gem_cutting', -5, -1.5, ('Gem Cutting & Socketing', 'Gem Cutting & Socketing'),
      ['Na &eGem Cutting Table&r, combine duas gemas idênticas + Gem Dust + materiais de raridade para subir a pureza da gema até &6Perfect&r!',
       'Use a &eSigil of Socketing&r na Smithing Table para abrir mais encaixes (até 3 ou 4) em armas e armaduras, e encaixe as gemas lá mesmo!'],
      ['In the &eGem Cutting Table&r, merge two identical gems + Gem Dust + rarity materials to upgrade gems up to &6Perfect&r!',
       'Use a &eSigil of Socketing&r in a Smithing Table to add gem sockets to gear, then socket your gems there!'],
      [I('apotheosis:gem_cutting_table'), I('apotheosis:sigil_of_socketing')], deps=['salvaging'], xp=120,
      sub=('Gemas perfeitas e soquetes', 'Perfect gems & sockets'))
    q(c, 'reforging', -2.5, 1.5, ('Reforging Table', 'Reforging Table'),
      ['Coloque qualquer ferramenta, arma ou armadura (até de outros mods!) na &eReforging Table&r com materiais de raridade + Gem Dust para rolar afixos novos!',
       'A &eSimple Reforging Table&r vai até Raro; a &eReforging Table&r completa chega até &6Mítico&r!'],
      ['Put any tool, weapon or armor (even from other mods!) into a &eReforging Table&r with rarity materials + Gem Dust to roll affixes!',
       'The &eSimple Reforging Table&r goes up to Rare; the full &eReforging Table&r reaches &6Mythic&r!'],
      [I('apotheosis:simple_reforging_table'), I('apotheosis:reforging_table')], deps=['salvaging'], xp=120,
      sub=('Crie gear Épico e Mítico', 'Craft Epic & Mythic gear'))
    q(c, 'augmenting', -5, 1.5, ('Augmenting Table & Godforged Pearl', 'Augmenting Table & Godforged Pearl'),
      ['Na &eAugmenting Table&r você troca um afixo específico sem perder os outros ou melhora os valores até o máximo, usando &eSigil of Enhancement&r.',
       'A &eGodforged Pearl&r (feita com materiais míticos) é a chave para forjar o topo absoluto de equipamento — essencial antes dos chefes do Cataclysm!'],
      ['In the &eAugmenting Table&r you reroll a single affix without losing the rest or upgrade its values to max with &eSigil of Enhancement&r.',
       'The &eGodforged Pearl&r unlocks peak Mythic gear — huge help before tackling Cataclysm bosses!'],
      [I('apotheosis:augmenting_table'), I('apotheosis:godforged_pearl')], deps=['reforging'], xp=250,
      shape='hexagon', size=1.3, sub=('Refino fino de afixos', 'Precision affix tuning'))

    # Ramo direita: Encantamento Apótico
    q(c, 'encantamento', 2.5, 0, ('Encantamento: Eterna, Quanta e Arcana', 'Enchanting: Eterna, Quanta & Arcana'),
      ['O &eApothic Enchanting&r muda completamente a mesa de encantamento com 3 atributos:', '',
       '&aEterna&r: aumenta o nível máximo de encantamento (estantes normais chegam a 30; estantes especiais passam de 100!).',
       '&cQuanta&r: aleatoriedade (pode dar encantamentos muito maiores ou menores — controle com Rectification!).',
       '&dArcana&r: aumenta a raridade e a quantidade de encantamentos simultâneos.',
       '{@pagebreak}',
       'Alguns itens e estantes avançadas precisam de &eInfusion Enchanting&r: coloque a estante comum na mesa de encantamento com os valores exatos de Eterna/Quanta/Arcana pedidos no EMI!'],
      ['&eApothic Enchanting&r overhauls the Enchanting Table with 3 stats:', '',
       '&aEterna&r: raises max enchanting level (vanilla shelves cap at 30; modded shelves go past 100!).',
       '&cQuanta&r: randomness (can roll much stronger or weaker enchants — tame it with Rectification!).',
       '&dArcana&r: boosts enchantment rarity and how many enchants roll at once.',
       '{@pagebreak}',
       'Advanced shelves use &eInfusion Enchanting&r: place a base shelf into the Enchanting Table at the exact Eterna/Quanta/Arcana range shown in EMI!'],
      [C], deps=['world_tiers'], sub=('Como funciona a mesa nova', 'How the new table works'))
    q(c, 'estantes1', 5, -1.5, ('Hellshelf & Seashelf', 'Hellshelf & Seashelf'),
      ['&eHellshelves&r (Nether) elevam &aEterna&r e &cQuanta&r; &eSeashelves&r (Oceano) elevam &aEterna&r e &dArcana&r.',
       'Passe-as pela mesa de encantamento (Infusion) para evoluí-las para &eInfused&r e destravar Eterna até 60+!'],
      ['&eHellshelves&r (Nether) raise &aEterna&r and &cQuanta&r; &eSeashelves&r (Ocean) raise &aEterna&r and &dArcana&r.',
       'Infuse them in the Enchanting Table to upgrade them to &eInfused&r variants and break past 60 Eterna!'],
      [I('apothic_enchanting:hellshelf'), I('apothic_enchanting:seashelf')], deps=['encantamento'], xp=60,
      sub=('Quebrando o teto vanilla', 'Breaking the vanilla cap'))
    q(c, 'estantes2', 7.5, -1.5, ('Endshelf & Deepshelf', 'Endshelf & Deepshelf'),
      ['&eEndshelves&r (End) e &eDeepshelves&r (Deep Dark) levam sua mesa ao nível máximo (Eterna 80–100!), liberando encantamentos absurdamente fortes acima do limite vanilla!'],
      ['&eEndshelves&r (End) and &eDeepshelves&r (Deep Dark) push your table to peak levels (80–100 Eterna!), unlocking sky-high enchantments well beyond vanilla caps!'],
      [I('apothic_enchanting:endshelf'), I('apothic_enchanting:deepshelf')], deps=['estantes1'], xp=120,
      sub=('Encantamento endgame', 'Endgame enchanting'))
    q(c, 'biblioteca', 5, 1.5, ('Biblioteca de Encantamentos', 'Library of Alexandria'),
      ['Chega de baús lotados de livros encantados! A &eEnchantment Library&r (e depois a &eEnder Library&r) armazena todos os seus encantamentos em pontos e deixa você extrair o livro exato que quiser no nível máximo guardado!'],
      ['No more chests full of enchanted books! The &eEnchantment Library&r (and &eEnder Library&r) stores all enchantments as points and lets you pull out exact books at your highest stored level!'],
      [I('apothic_enchanting:library')], deps=['encantamento'], xp=120,
      sub=('Banco digital de encantamentos', 'Digital enchantment bank'))
    q(c, 'tomos', 7.5, 1.5, ('Tomos de Desencantamento', 'Disenchanting Tomes'),
      ['Junte na bigorna com um item encantado para extrair encantamentos para livros:',
       '&eTome of Scrapping&r: tira metade dos encantamentos e destrói o item.',
       '&eTome of Extraction&r (infundido na mesa!): extrai &etodos&r os encantamentos e &amantém o item intacto&r!'],
      ['Combine in an anvil with enchanted gear to pull enchantments onto books:',
       '&eTome of Scrapping&r: extracts half the enchants and destroys the item.',
       '&eTome of Extraction&r (table-infused!): pulls &eall&r enchants while &akeeping the item intact&r!'],
      [I('apothic_enchanting:scrap_tome'), I('apothic_enchanting:extraction_tome')], deps=['biblioteca'], xp=120,
      sub=('Extraia encantamentos', 'Strip enchantments cleanly'))

    # Ramo baixo: Apothic Spawners
    q(c, 'spawners', 0, 3, ('Apothic Spawners', 'Apothic Spawners'),
      ['Qualquer Spawner do mundo pode ser coletado com &eSilk Touch&r e modificado clicando nele com itens (veja a lista completa no EMI clicando com &bU&r num Spawner!):', '',
       '&eAçúcar:&r diminui tempo mínimo | &eRelógio:&r diminui tempo máximo | &eFermented Spider Eye:&r mais mobs por onda.',
       '&eComparador:&r liga/desliga por redstone | &eLanterna da Alma:&r ignora luz | &eChorus Fruit:&r remove IA (mobs ficam parados!).',
       '&eNether Star:&r ignora presença de jogador | &eOvo de Dragão:&r ignora todas as condições!',
       'Clique com &eQuartz&r na mão secundária para inverter qualquer modificador!'],
      ['Any world Spawner can be mined with &eSilk Touch&r and upgraded by right-clicking items onto it (press &bU&r on a Spawner in EMI for the full list!):', '',
       '&eSugar:&r lowers min delay | &eClock:&r lowers max delay | &eFermented Spider Eye:&r more mobs per spawn.',
       '&eComparator:&r redstone toggle | &eSoul Lantern:&r ignores light | &eChorus Fruit:&r disables AI (mobs stand still!).',
       '&eNether Star:&r ignores players | &eDragon Egg:&r ignores all conditions!',
       'Hold &eQuartz&r in your offhand to invert any modifier!'],
      [C], deps=['world_tiers'], sub=('Spawners customizáveis', 'Customizable spawners'))

    # ================= Ars Nouveau =================
    c = chapter(
        'ars', '&5Ars Nouveau', '&5Ars Nouveau',
        'ars_nouveau:novice_spell_book', 16, group='magia_recursos',
        sub=('Feitiços customizados, Source, familiares e pontes', 'Custom spells, Source, familiars and bridges'),
    )
    q(c, 'livro', 0, 0, ('Livro de feitiços', 'Spell book'),
      ['O &eNovice Spell Book&r é o começo do Ars Nouveau. O &eWorn Notebook&r é o guia do mod: leia quando tiver dúvida.'],
      ['The &eNovice Spell Book&r is where Ars Nouveau begins. The &eWorn Notebook&r is the mod guide: read it when in doubt.'],
      [I('ars_nouveau:novice_spell_book')], shape='pentagon', size=1.5, xp=60,
      items=[('ars_nouveau:source_gem', 8)], sub=('Comece a lançar feitiços', 'Start casting spells'))
    q(c, 'feitico', 2.5, -2, ('Seu primeiro feitiço', 'Your first spell'),
      ['Um feitiço é uma &eforma&r (Projectile, Touch, Self) mais &eefeitos&r (Break, Harm, Light...).',
       'Abra o livro (&bC&r), monte &eProjectile + Break&r e você tem uma picareta à distância!'],
      ['A spell is a &eform&r (Projectile, Touch, Self) plus &eeffects&r (Break, Harm, Light...).',
       'Open the book (&bC&r), build &eProjectile + Break&r and you have a ranged pickaxe!'],
      [C], deps=['livro'], sub=('Forma + Efeito + Aumentos', 'Form + Effect + Augments'))
    q(c, 'source', 2.5, 2, ('Source gems', 'Source gems'),
      ['As &esource gems&r saem de ametista ou lápis-lazúli na &eImbuement Chamber&r (funciona até sem Source por perto, só demora um pouco mais!).'],
      ['&eSource gems&r come from amethyst or lapis in the &eImbuement Chamber&r (works even without nearby Source, just slower!).'],
      [I('ars_nouveau:source_gem', 8)], deps=['livro'], sub=('Recurso mágico base', 'Core magic gem'))
    q(c, 'jarro', 5, 2, ('Gerando source', 'Making source'),
      ['A &eSource&r é a energia da magia. Guarde num &eSource Jar&r.',
       'Os &eSourcelinks&r geram source: o Agronomic com plantas crescendo, o Volcanic queimando combustível, o Vitalic com mobs.'],
      ['&eSource&r is the energy of magic. Store it in a &eSource Jar&r.',
       '&eSourcelinks&r generate it: Agronomic from growing crops, Volcanic from burning fuel, Vitalic from mobs.'],
      [I('ars_nouveau:source_jar'), I('ars_nouveau:agronomic_sourcelink')], deps=['source'], xp=60,
      sub=('Energia mágica', 'Magical power'))
    q(c, 'imbuement', 7.5, 2, ('Imbuement Chamber', 'Imbuement Chamber'),
      ['A &eImbuement Chamber&r usa source para transformar itens: source gems e as &eessências&r dos elementos (com pedestais em volta!).'],
      ['The &eImbuement Chamber&r uses source to transform items: source gems and the elemental &eessences&r (with pedestals around it!).'],
      [I('ars_nouveau:imbuement_chamber')], deps=['jarro'], sub=('Infusão de essências', 'Essence infusion'))
    q(c, 'glifos', 5, -2, ('Mesa do escriba', "Scribe's Table"),
      ['Novos &eglifos&r (peças de feitiço) são feitos na &eScribe\'s Table&r. Clique direito no glifo pronto para aprendê-lo.'],
      ["New &eglyphs&r (spell parts) are made at the &eScribe's Table&r. Right-click a crafted glyph to learn it."],
      [I('ars_nouveau:scribes_table'), I('ars_nouveau:glyph_projectile'), I('ars_nouveau:glyph_break')],
      deps=['feitico'], xp=60, sub=('Aprenda novos glifos', 'Learn new glyphs'))
    q(c, 'aparato', 10, 0, ('Enchanting Apparatus', 'Enchanting Apparatus'),
      ['O &eEnchanting Apparatus&r em cima de um &eArcane Core&r, com &epedestais&r em volta e um Source Jar por perto, faz os itens mágicos mais fortes.'],
      ['The &eEnchanting Apparatus&r on an &eArcane Core&r, with &epedestals&r and a nearby Source Jar, crafts the strongest magic items.'],
      [I('ars_nouveau:enchanting_apparatus'), I('ars_nouveau:arcane_core'), I('ars_nouveau:arcane_pedestal', 4)],
      deps=['glifos', 'imbuement'], xp=120, items=[('ars_nouveau:source_gem', 16)], sub=('Mesa ritual de crafting', 'Ritual crafting table'))
    q(c, 'aprendiz', 12.5, 0, ('Livro de aprendiz', 'Apprentice book'),
      ['O &eApprentice Spell Book&r guarda feitiços maiores e libera glifos de nível 2.'],
      ['The &eApprentice Spell Book&r holds bigger spells and unlocks tier 2 glyphs.'],
      [I('ars_nouveau:apprentice_spell_book')], deps=['aparato'], xp=120, size=1.3,
      items=[('ars_nouveau:source_gem_block', 4)], sub=('Tier 2 de feitiços', 'Tier 2 spells'))
    q(c, 'familiares', 10, 2.5, ('Ajudantes', 'Helpers'),
      ['O &eStarbuncle&r carrega itens entre baús; o &eWixie&r faz crafting e poções; o &eDrygmy&r gera loot de mobs pacíficos/hostis sem matá-los; o &eWhirlisprig&r duplica plantas!'],
      ['The &eStarbuncle&r moves items between chests; the &eWixie&r autocrafts items & potions; the &eDrygmy&r harvests mob loot peacefully; the &eWhirlisprig&r duplicates plants!'],
      [I('ars_nouveau:starbuncle_charm')], deps=['aparato'], sub=('Automação mágica viva', 'Living magic automation'))

    # Novas quests Ars Nouveau
    q(c, 'magebloom', 7.5, -2, ('Magebloom & Armadura de Mago', 'Magebloom & Mage Armor'),
      ['Cultive &eMagebloom&r para tecer &eMagebloom Fiber&r e criar armaduras mágicas (&eArcanist&r, &eSorcerer&r ou &eBattlemage&r) que aumentam muito sua mana máxima e regeneração!'],
      ['Grow &eMagebloom&r to weave &eMagebloom Fiber&r into mage armor (&eArcanist&r, &eSorcerer&r or &eBattlemage&r) that boosts max mana and mana regen!'],
      [I('ars_nouveau:magebloom_crop', 4), I('ars_nouveau:arcanist_robes')], deps=['aparato'], xp=60,
      sub=('Mais mana e regeneração', 'More mana & regen'))
    q(c, 'aneis', 10, -2.5, ('Anéis de Desconto', 'Rings of Discount'),
      ['Os &eRings of Discount&r (Lesser / Greater) reduzem o custo de mana de todo feitiço e aumentam a mana máxima. Use dois nos slots de anel!'],
      ['&eRings of Discount&r (Lesser / Greater) cut spell mana cost and boost max mana. Wear two in your ring slots!'],
      [I('ars_nouveau:ring_of_lesser_discount')], deps=['magebloom'], optional=True, sub=('Feitiços mais baratos', 'Cheaper spells'))
    q(c, 'arquimago', 15, 0, ('Livro de Arquimago', 'Archmage Spell Book'),
      ['O topo do Ars Nouveau: o &eArchmage Spell Book&r libera todos os glifos de Tier 3 (como Orbit, Blink, Lingering e Explosion de alto poder)!'],
      ['The pinnacle of Ars Nouveau: the &eArchmage Spell Book&r unlocks all Tier 3 glyphs (Orbit, Blink, Lingering and high-power combos)!'],
      [I('ars_nouveau:archmage_spell_book')], deps=['aprendiz'], xp=250, shape='hexagon', size=1.3,
      sub=('Tier 3 de feitiços', 'Tier 3 spells'))
    q(c, 'lectern', 12.5, 2.5, ('Storage Lectern & Drygmy', 'Storage Lectern & Drygmy'),
      ['O &eStorage Lectern&r com Bookwyrms vira um sistema de armazenamento mágico pesquisável ligado aos seus baús — ótimo no começo antes do AE2!',
       'E o &eDrygmy Charm&r coleta drops até de chefes engaiolados em Containment Jars!'],
      ['The &eStorage Lectern&r with Bookwyrms gives you a searchable magical chest network — great early on before AE2!',
       'And a &eDrygmy Charm&r passively farms drops even from mobs sealed in Containment Jars!'],
      [I('ars_nouveau:storage_lectern'), I('ars_nouveau:drygmy_charm')], deps=['familiares'], xp=120, optional=True,
      sub=('Estoque mágico e farm pacífica', 'Magic storage & peaceful loot'))
    q(c, 'pontes_ars', 15, 2.5, ('Pontes: Ars Creo & Ars Énergistique', 'Bridges: Ars Creo & Ars Énergistique'),
      ['&eArs Creo&r: coloque um Starbuncle na &eStarbuncle Wheel&r para gerar rotação contínua do Create!',
       '&eArs Énergistique&r: ligue o &eME Source Acceptor&r para guardar e distribuir Source pela sua rede AE2!'],
      ['&eArs Creo&r: put a Starbuncle in a &eStarbuncle Wheel&r for continuous Create rotational power!',
       '&eArs Énergistique&r: hook up an &eME Source Acceptor&r to store and route Source inside your AE2 network!'],
      [I('ars_creo:starbuncle_wheel'), I('arseng:cable_source_acceptor')], deps=['lectern'], optional=True,
      sub=('Ars + Create + AE2', 'Ars + Create + AE2'))

    # ================= Mystical Agriculture =================
    c = chapter(
        'mystical', '&2Mystical Agriculture', '&2Mystical Agriculture',
        'mysticalagriculture:inferium_essence', 17, group='magia_recursos',
        sub=('Plante minérios, essências e recursos infinitos', 'Grow ores, essences and infinite resources'),
    )
    q(c, 'essencia', 0, 0, ('Essência de inferium', 'Inferium essence'),
      ['A &eessência de inferium&r vem do minério de inferium e às vezes cai de mobs. É a base de todo o mod.'],
      ['&eInferium essence&r comes from inferium ore and sometimes drops from mobs. It is the base of the whole mod.'],
      [I('mysticalagriculture:inferium_essence', 32)], shape='pentagon', size=1.5, xp=60,
      items=[('mysticalagriculture:inferium_essence', 32)], sub=('Base de tudo no mod', 'Mod foundation'))
    q(c, 'sementes', 2.5, -1.5, ('Sementes de inferium', 'Inferium seeds'),
      ['Plante as &esementes de inferium&r para colher mais essência. Em terra de inferium (ou superior), rendem bem mais essência por colheita!'],
      ['Plant &einferium seeds&r to grow more essence. On inferium (or higher) farmland they yield extra essence per harvest!'],
      [I('mysticalagriculture:inferium_seeds'), I('mysticalagriculture:inferium_farmland', 4)], deps=['essencia'],
      items=[('mysticalagriculture:inferium_seeds', 2)], sub=('Essência renovável', 'Renewable essence'))
    q(c, 'prosperidade', 2.5, 1.5, ('Fragmentos de prosperidade', 'Prosperity shards'),
      ['O &eminério de prosperidade&r dá fragmentos, usados em quase todas as sementes de recurso.'],
      ['&eProsperity ore&r drops shards, used in almost every resource seed.'],
      [I('mysticalagriculture:prosperity_shard', 16)], deps=['essencia'], sub=('Base das sementes', 'Seed base'))
    q(c, 'altar', 5, 0, ('Altar de infusão', 'Infusion altar'),
      ['As sementes de recurso são feitas no &eInfusion Altar&r com 8 &epedestais&r em volta. Ative com um pulso de redstone.'],
      ['Resource seeds are made on the &eInfusion Altar&r with 8 &epedestals&r around it. Trigger it with a redstone pulse.'],
      [I('mysticalagriculture:infusion_altar'), I('mysticalagriculture:infusion_pedestal', 8)],
      deps=['sementes', 'prosperidade'], xp=120, items=[('mysticalagriculture:prosperity_shard', 16)],
      sub=('Forja de sementes', 'Seed crafting altar'))
    q(c, 'ferro', 7.5, 0, rec('Sementes de ferro', 'Iron seeds'),
      ['A primeira semente de recurso que vale a pena: ferro infinito sem minerar.'],
      ['The first resource seed worth making: endless iron without mining.'],
      [I('mysticalagriculture:iron_seeds')], deps=['altar'], xp=120, size=1.3,
      items=[('mysticalagriculture:inferium_farmland', 8), ('mysticalagriculture:prudentium_essence', 16)],
      sub=('Recursos plantáveis', 'Farmable metals'))
    q(c, 'tiers', 5, 2.5, ('Essências melhores', 'Better essences'),
      ['4 essências de um nível viram 1 do próximo: &aInferium&r → &2Prudentium&r → &6Tertium&r → &bImperium&r → &cSupremium&r.',
       'Sementes melhores pedem essências melhores.'],
      ['4 essences of one tier craft into 1 of the next: &aInferium&r → &2Prudentium&r → &6Tertium&r → &bImperium&r → &cSupremium&r.',
       'Better seeds need better essences.'],
      [I('mysticalagriculture:prudentium_essence', 16), I('mysticalagriculture:tertium_essence', 4)], deps=['altar'],
      sub=('Escada de tiers', 'Essence ladder'))
    q(c, 'regador', 5, -2.5, ('Regador', 'Watering can'),
      ['O &eregador&r acelera as plantas em volta enquanto você segura o clique. Melhore com essências para ampliar a área (até 9x9!).'],
      ['The &ewatering can&r speeds up nearby crops while you hold right-click. Upgrade it with essences for a wider area (up to 9x9!).'],
      [I('mysticalagriculture:inferium_watering_can')], deps=['sementes'], sub=('Crescimento rápido manual', 'Fast manual growth'))
    q(c, 'cristal', 10, 0, ('Cristal de infusão', 'Infusion crystal'),
      ['O &eInfusion Crystal&r converte essências de nível e dura 1000 usos. Evolua para o &eMaster Infusion Crystal&r (infinito — excelente para colocar no autocrafting do AE2!).'],
      ['The &eInfusion Crystal&r upgrades essences and lasts 1000 uses. Upgrade to the &eMaster Infusion Crystal&r (infinite — ideal for AE2 autocrafting!).'],
      [I('mysticalagriculture:infusion_crystal')], deps=['ferro'], sub=('Suba de tier facilmente', 'Easy tier upgrades'))
    q(c, 'fazenda', 10, 2.5, ('Fazenda automática', 'Automated farm'),
      ['As sementes do Mystical Agriculture precisam de plantio no mundo: use o &eBubie Fazendeiro&r, o &eMechanical Harvester&r do Create ou o &eHydroponic Bed&r do Industrial Foregoing.',
       "Os &eBotany Pots&r continuam ótimos para plantações comuns, árvores e ingredientes do Farmer's Delight."],
      ['Mystical Agriculture seeds must be farmed in the world: use a &eBubie Farmer&r, Create\'s &eMechanical Harvester&r or Industrial Foregoing\'s &eHydroponic Bed&r.',
       "&eBotany Pots&r remain great for regular crops, trees and Farmer's Delight ingredients."],
      [C], deps=['ferro'], sub=('Bubie, Create ou IF', 'Bubie, Create or IF'))

    # Novas quests Mystical Agriculture
    q(c, 'aceleradores', 7.5, -2.5, ('Growth Accelerators', 'Growth Accelerators'),
      ['Empilhe &eGrowth Accelerators&r embaixo da terra arada! Cada bloco acelera as plantas acima dele — tiers maiores alcançam mais blocos de altura (até 60 blocos no Awakened Supremium!).'],
      ['Stack &eGrowth Accelerators&r underneath your farmland! Each block speeds up crops above it — higher tiers reach further up (up to 60 blocks at Awakened Supremium!).'],
      [I('mysticalagriculture:inferium_growth_accelerator', 4)], deps=['regador', 'ferro'], xp=60,
      sub=('Acelere fazendas passivamente', 'Passive farm turbo'))
    q(c, 'supremium', 12.5, 0, ('Supremium & Master Crystal', 'Supremium & Master Crystal'),
      ['Com &cSupremium&r você libera o &eMaster Infusion Crystal&r (usos infinitos!), ferramentas com &eAugments&r e sementes de tier 5 (diamante, esmeralda, netherite)!'],
      ['&cSupremium&r unlocks the &eMaster Infusion Crystal&r (infinite uses!), &eAugmentable&r gear and tier 5 seeds (diamond, emerald, netherite)!'],
      [I('mysticalagriculture:supremium_essence', 4), I('mysticalagriculture:master_infusion_crystal')],
      deps=['cristal', 'tiers'], xp=120, sub=('Tier 5 + cristal infinito', 'Tier 5 + infinite crystal'))
    q(c, 'awakened', 15, 0, ('Awakened Supremium', 'Awakened Supremium'),
      ['Monte o &eAwakening Altar&r com 4 &eAwakening Pedestals&r e 4 &eEssence Vessels&r (cheios de essências elementais de fogo, água, terra e ar) para despertar o &6Awakened Supremium&r!'],
      ['Build the &eAwakening Altar&r with 4 &eAwakening Pedestals&r and 4 &eEssence Vessels&r (filled with fire, water, earth and air essences) to craft &6Awakened Supremium&r!'],
      [I('mysticalagriculture:awakening_altar'), I('mysticalagriculture:awakening_pedestal', 4),
       I('mysticalagriculture:essence_vessel', 4), I('mysticalagriculture:awakened_supremium_essence')],
      deps=['supremium'], xp=250, shape='hexagon', size=1.3, sub=('Altar do Despertar', 'Awakening Altar'))
    q(c, 'insanium', 15, 2.5, ('Insanium & Blocos Anti-Wither', 'Insanium & Witherproof Blocks'),
      ['&eMystical Agradditions&r vai um passo além com &5Insanium&r (sementes de Nether Star e Dragon Egg com Crux embaixo!).',
       'E os &eWitherproof Blocks / Glass&r seguram explosões de Wither sem arranhão!'],
      ['&eMystical Agradditions&r goes one tier further with &5Insanium&r (Nether Star & Dragon Egg seeds with a Crux beneath!).',
       'And &eWitherproof Blocks / Glass&r shrug off Wither blasts effortlessly!'],
      [I('mysticalagradditions:insanium_essence'), I('mysticalagriculture:witherproof_block', 8)],
      deps=['awakened'], xp=120, optional=True, sub=('Tier 6 + jaula anti-Wither', 'Tier 6 + Wither cage'))

    # ================= Hostile Neural Networks (NOVO — super enxuto!) =================
    c = chapter(
        'hnn', '&cHostile Neural Networks', '&cHostile Neural Networks',
        'hostilenetworks:sim_chamber', 18, group='magia_recursos',
        sub=('Farm de drops de mobs sem mobs nem lag', 'Lag-free mob loot without mob farms'),
    )
    q(c, 'learner', 0, 0, ('Deep Learner & Data Model', 'Deep Learner & Data Model'),
      ['Quer drops de Ender Pearl, Blaze Rod, Wither Skull ou Ghast Tear sem construir uma mob farm barulhenta?',
       'Clique direito num mob segurando um &eBlank Data Model&r, coloque o modelo no &eDeep Learner&r no inventário e mate alguns daquele mob até atingir o tier &aBasic&r!'],
      ['Want Ender Pearls, Blaze Rods, Wither Skulls or Ghast Tears without a laggy mob farm?',
       'Right-click a mob with a &eBlank Data Model&r, put it in a &eDeep Learner&r in your inventory and slay a few until it reaches &aBasic&r tier!'],
      [I('hostilenetworks:deep_learner'), I('hostilenetworks:blank_data_model')],
      shape='pentagon', size=1.5, xp=60, items=[('hostilenetworks:blank_data_model', 2)],
      sub=('Treine modelos de mobs', 'Train mob models'))
    q(c, 'matrix', 2.5, -1.5, ('Prediction Matrix', 'Prediction Matrix'),
      ['A &ePrediction Matrix&r é o consumível usado pela Simulation Chamber em cada simulação. Fácil de automatizar no AE2!'],
      ['The &ePrediction Matrix&r is the consumable burned by the Simulation Chamber each cycle. Easy to autocraft in AE2!'],
      [I('hostilenetworks:prediction_matrix', 16)], deps=['learner'], items=[('hostilenetworks:prediction_matrix', 16)],
      sub=('Combustível das simulações', 'Simulation fuel'))
    q(c, 'sim_chamber', 2.5, 1.5, rec('Simulation Chamber', 'Simulation Chamber'),
      ['Coloque o Data Model (tier Basic ou superior) + Prediction Matrices + energia FE na &eSimulation Chamber&r.',
       'Ela treina o modelo sozinha até &6Self-Aware&r (99.5% de acerto!) enquanto gera &eGeneralized Predictions&r e &eMob Predictions&r!'],
      ['Insert a Basic+ Data Model + Prediction Matrices + FE into the &eSimulation Chamber&r.',
       'It trains the model all the way to &6Self-Aware&r (99.5% accuracy!) while outputting &eGeneralized&r and &eMob Predictions&r!'],
      [I('hostilenetworks:sim_chamber')], deps=['learner'], xp=120, size=1.3, sub=('Simula abates com FE', 'Simulates kills on FE'))
    q(c, 'fabricator', 5, 0, ('Loot Fabricator', 'Loot Fabricator'),
      ['Alimente o &eLoot Fabricator&r com as &eMob Predictions&r e escolha exatamente qual drop do mob você quer fabricar — até &eNether Stars&r de modelos do Wither!'],
      ['Feed &eMob Predictions&r into the &eLoot Fabricator&r and pick the exact mob drop you want — even &eNether Stars&r from a Wither model!'],
      [I('hostilenetworks:loot_fabricator')], deps=['matrix', 'sim_chamber'], xp=120, shape='hexagon', size=1.3,
      sub=('Escolha o drop exato', 'Pick the exact drop'))
    q(c, 'pred_overworld', 7.5, -2, ('Overworld Prediction', 'Overworld Prediction'),
      ['&eGeneralized Overworld Predictions&r podem virar XP ou materiais comuns do Overworld (ferro, pólvora, teia, slime...).'],
      ['&eGeneralized Overworld Predictions&r convert into XP or common Overworld materials (iron, gunpowder, string, slime...).'],
      [I('hostilenetworks:overworld_prediction', 8)], deps=['fabricator'], sub=('Subproduto do Overworld', 'Overworld byproduct'))
    q(c, 'pred_nether', 7.5, 0, ('Nether Prediction', 'Nether Prediction'),
      ['&eGeneralized Nether Predictions&r dão quartzo, glowstone, lágrimas de ghast e muito XP!'],
      ['&eGeneralized Nether Predictions&r yield quartz, glowstone, ghast tears and tons of XP!'],
      [I('hostilenetworks:nether_prediction', 8)], deps=['fabricator'], sub=('Subproduto do Nether', 'Nether byproduct'))
    q(c, 'pred_end', 7.5, 2, ('End Prediction', 'End Prediction'),
      ['&eGeneralized End Predictions&r rendem Ender Pearls, Chorus Fruit e bastante XP — perfeito para treinar modelos de Enderman, Shulker e Wither!'],
      ['&eGeneralized End Predictions&r give Ender Pearls, Chorus Fruit and huge XP — great alongside Enderman, Shulker and Wither models!'],
      [I('hostilenetworks:end_prediction', 8)], deps=['fabricator'], xp=120, sub=('Subproduto do End', 'End byproduct'))

    # ================= Productive Bees & Bumblezone (NOVO) =================
    c = chapter(
        'abelhas', '&6Productive Bees & Bumblezone', '&6Productive Bees & Bumblezone',
        'productivebees:advanced_oak_beehive', 19, group='magia_recursos',
        sub=('Abelhas de recursos e a dimensão da colmeia', 'Resource bees and the hive dimension'),
    )
    q(c, 'ninhos', 0, 0, ('Ninhos, Gaiolas & Honey Treat', 'Nests, Cages & Honey Treat'),
      ['No &eProductive Bees&r, abelhas produzem quase qualquer recurso do pack!',
       'Comece fazendo &eWood/Stone/Sand Nests&r e clicando com &eHoney Treat&r para atrair abelhas solitárias, e capture-as com &eBee Cages&r.'],
      ['In &eProductive Bees&r, bees produce almost any resource in the pack!',
       'Start by crafting &eWood/Stone/Sand Nests&r, right-clicking them with a &eHoney Treat&r to attract solitary bees, and catching them in &eBee Cages&r.'],
      [I('productivebees:oak_wood_nest'), I('productivebees:bee_cage', 2), I('productivebees:honey_treat', 4)],
      shape='pentagon', size=1.5, xp=60, items=[('productivebees:honey_treat', 8)], sub=('Atrair e capturar abelhas', 'Lure & catch bees'))
    q(c, 'colmeia', 2.5, 0, rec('Colmeia Avançada & Expansão', 'Advanced Beehive & Expansion'),
      ['A &eAdvanced Beehive&r guarda até 3 abelhas (ou &e5 abelhas&r se você colocar uma &eExpansion Box&r em cima!) e aceita 4 upgrades.',
       'Coloque o bloco de alimentação (veja no EMI) em frente à entrada da colmeia!'],
      ['The &eAdvanced Beehive&r houses 3 bees (or &e5 bees&r with an &eExpansion Box&r on top!) and accepts 4 upgrades.',
       'Place the bee\'s feeding block (check EMI) right in front of the hive entrance!'],
      [I('productivebees:advanced_oak_beehive'), I('productivebees:expansion_box_oak')], deps=['ninhos'], xp=120, size=1.3,
      sub=('Casa de 5 abelhas', '5-bee housing'))
    q(c, 'centrifuga', 5, -1.5, ('Centrífuga', 'Centrifuge'),
      ['Extraia recursos e mel dos favos na &eCentrifuge&r manual — e assim que tiver energia, evolua para a &ePowered Centrifuge&r (e depois &eHeated Centrifuge&r para blocos de favo)!'],
      ['Spin resources and honey out of combs in a manual &eCentrifuge&r — then upgrade to a &ePowered&r (and &eHeated&r) Centrifuge as soon as you have FE!'],
      [I('productivebees:centrifuge'), I('productivebees:powered_centrifuge')], deps=['colmeia'], xp=60,
      sub=('Favos → recursos', 'Combs → resources'))
    q(c, 'upgrades_abelha', 5, 1.5, ('Upgrades: Simulator & Produtividade', 'Upgrades: Simulator & Productivity'),
      ['O &eSimulator Upgrade&r é obrigatório em servidor: as abelhas &enão saem da colmeia&r (zero lag e nunca se perdem!) — basta colocar uma &eFeeding Slab&r com o item/bloco de alimentação na frente!',
       'Combine com &eProductivity&r e &eSpeed Upgrades&r para multiplicação absurda de favos.'],
      ['The &eSimulator Upgrade&r is a server must-have: bees &enever leave the hive&r (zero lag and never wander off!) — just put a &eFeeding Slab&r in front!',
       'Pair with &eProductivity&r and &eSpeed Upgrades&r for huge comb output.'],
      [I('productivelib:upgrade_simulator'), I('productivelib:upgrade_productivity'), I('productivelib:upgrade_time')],
      deps=['colmeia'], xp=120, sub=('Zero lag + mais favos', 'Zero lag + more combs'))
    q(c, 'genetica', 7.5, 0, ('Incubadora & Genética', 'Incubator & Genetics'),
      ['Use a &eBreeding Chamber&r para cruzar espécies, a &eIncubator&r para chocar ovos/crescer filhotes rápido e o &eGene Indexer&r para combinar genes de &aVery High Productivity&r, &aMetaturnal&r e &aAny Weather&r!'],
      ['Use the &eBreeding Chamber&r to breed new species, the &eIncubator&r to hatch/grow bees quickly and the &eGene Indexer&r to merge &aVery High Productivity&r, &aMetaturnal&r and &aAny Weather&r genes!'],
      [I('productivebees:incubator'), I('productivebees:breeding_chamber'), I('productivebees:gene_indexer')],
      deps=['centrifuga', 'upgrades_abelha'], xp=120, sub=('Abelhas 24/7 superprodutivas', '24/7 super-bees'))

    # Ramo Bumblezone
    q(c, 'bumblezone_dim', 2.5, 3, ('Entrando no Bumblezone', 'Entering The Bumblezone'),
      ['Jogue uma &eEnder Pearl&r diretamente numa colmeia (Bee Nest ou Beehive) para ser teleportado para &6The Bumblezone&r — uma dimensão inteira dentro de uma colmeia gigante!',
       '&aDica:&r para sair, cave até o fundo ou suba até o teto da dimensão. Cuidado para não irritar as abelhas!'],
      ['Throw an &eEnder Pearl&r directly at a Bee Nest or Beehive to teleport into &6The Bumblezone&r — an entire dimension inside a giant beehive!',
       '&aTip:&r to leave, dig down to the bottom or climb past the ceiling. Don\'t anger the bees!'],
      [D('the_bumblezone:the_bumblezone', ('Visitar The Bumblezone', 'Visit The Bumblezone'))],
      deps=['ninhos'], xp=120, shape='hexagon', sub=('Jogue Ender Pearl na colmeia!', 'Throw Ender Pearl at a hive!'))
    q(c, 'bumblezone_itens', 5, 3.5, ('Bússola de Mel & Flor Cristalina', 'Honey Compass & Crystalline Flower'),
      ['A &eHoney Compass&r aponta para estruturas raras do Bumblezone (como o Throne Pillar da Queen Bee!).',
       'A &eCrystalline Flower&r consome blocos/XP para encantar itens escolhendo os encantamentos exatos que você quer!'],
      ['The &eHoney Compass&r locates rare Bumblezone structures (like the Bee Queen\'s Throne Pillar!).',
       'The &eCrystalline Flower&r consumes blocks/XP to enchant items with your exact chosen enchantments!'],
      [I('the_bumblezone:honey_compass'), I('the_bumblezone:crystalline_flower')], deps=['bumblezone_dim'], xp=120,
      sub=('Exploração e encantamento de mel', 'Exploration & honey enchanting'))
    q(c, 'bumblezone_gear', 7.5, 3.5, ('Geleia Real & Equipamentos', 'Royal Jelly & Bee Gear'),
      ['Troque com a &eBee Queen&r para conseguir &eRoyal Jelly&r (poção incrível de regeneração + absorção!) e forje a &eStinger Spear&r ou o &eHoney Crystal Shield&r!'],
      ['Trade with the &eBee Queen&r for &eRoyal Jelly&r (amazing regen + absorption!) and craft the &eStinger Spear&r or &eHoney Crystal Shield&r!'],
      [I('the_bumblezone:royal_jelly_bottle'), I('the_bumblezone:stinger_spear')],
      deps=['bumblezone_itens'], xp=120, optional=True, sub=('Presentes da Bee Queen', 'Gifts from the Bee Queen'))
