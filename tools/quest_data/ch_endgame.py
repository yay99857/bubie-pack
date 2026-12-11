"""Grupo: Exploração, Caçadas & Endgame (cacadas, endgame)."""
from . import C, D, I, K, S, chapter, q


def register():
    # ================= Quadro de Caçadas (NOVO — Bounty Board) =================
    c = chapter(
        'cacadas', '&cQuadro de Caçadas', '&cBounty Board',
        'minecraft:netherite_sword', 20, group='exploracao_endgame',
        sub=('Caçadas, dimensões e chefes vanilla + estruturas', 'Mob bounties, dimensions and vanilla bosses'),
    )
    q(c, 'intro', 0, 0, ('&cQuadro de Caçadas', '&cBounty Board'),
      ['Desafios opcionais de combate e exploração pelo mundo do Bubie Pack (com &eTerralith&r, &eYUNG\'s&r, &eDungeon Crawl&r, &eCreeper/Enderman Overhaul&r e &eLootr&r).',
       'Complete no seu ritmo — cada caçada dá XP e um sorteio de exploração!'],
      ['Optional combat and exploration bounties across Bubie Pack (featuring &eTerralith&r, &eYUNG\'s&r, &eDungeon Crawl&r, &eCreeper/Enderman Overhaul&r and &eLootr&r).',
       'Complete at your own pace — every bounty awards XP and an exploration draw!'],
      [C], shape='pentagon', size=2.0, sub=('Combate e exploração', 'Combat & exploration'))

    # Caçadas iniciais (Overworld)
    q(c, 'mortos_vivos', -2.5, -1.5, ('Limpeza Noturna', 'Night Cleanup'),
      ['Teste suas armas contra as hordas clássicas da noite: derrote &e25 Zumbis&r e &e25 Esqueletos&r.'],
      ['Test your weapons against the classic night horde: slay &e25 Zombies&r and &e25 Skeletons&r.'],
      [K('minecraft:zombie', 25), K('minecraft:skeleton', 25)], deps=['intro'], xp=60,
      sub=('25 Zumbis + 25 Esqueletos', '25 Zombies + 25 Skeletons'))
    q(c, 'overhaul_mobs', -2.5, 1.5, ('Creepers & Endermen', 'Creepers & Endermen'),
      ['O pack inclui &eCreeper Overhaul&r e &eEnderman Overhaul&r, com variantes únicas em cada bioma.',
       'Derrote &e15 Creepers&r e &e15 Endermen&r (os vanilla contam; fique de olho nas variantes especiais também!).'],
      ['The pack includes &eCreeper Overhaul&r and &eEnderman Overhaul&r, adding biome-specific variants.',
       'Slay &e15 Creepers&r and &e15 Endermen&r!'],
      [K('minecraft:creeper', 15), K('minecraft:enderman', 15)], deps=['intro'], xp=120,
      sub=('15 Creepers + 15 Endermen', '15 Creepers + 15 Endermen'))
    q(c, 'mimic', -5, 0, ('Armadilha: Mímico!', 'It\'s a Trap: Mimic!'),
      ['Cuidado ao abrir baús solitários em acampamentos subterrâneos: alguns são &eMimics&r do mod &eArtifacts&r!',
       'Derrote um Mimic para garantir um Artifact!'],
      ['Watch out when opening lone chests in underground campsites: some are &eMimics&r from &eArtifacts&r!',
       'Slay a Mimic for a guaranteed Artifact drop!'],
      [K('artifacts:mimic', 1)], deps=['mortos_vivos'], xp=120, optional=True, sub=('Drop garantido de Artifact', 'Guaranteed Artifact drop'))

    # Ramo Nether -> Wither
    q(c, 'nether', 2.5, -2, ('Rumo ao Nether', 'Into the Nether'),
      ['Atravesse o portal do &cNether&r e cace &e12 Blazes&r nas fortalezas redesenhadas pelos YUNG\'s!'],
      ['Step through the &cNether&r portal and hunt &e12 Blazes&r inside YUNG\'s redesigned fortresses!'],
      [D('minecraft:the_nether', ('Entrar no Nether', 'Enter the Nether')), K('minecraft:blaze', 12)],
      deps=['intro'], xp=120, sub=('Dimensão + 12 Blazes', 'Dimension + 12 Blazes'))
    q(c, 'fortaleza', 5, -2, ('Fortaleza do Nether', 'Nether Fortress'),
      ['Localize uma &eFortaleza do Nether&r e derrote &e15 Wither Skeletons&r em busca das cabeças para o Wither.'],
      ['Find a &eNether Fortress&r and defeat &e15 Wither Skeletons&r to gather skulls for the Wither.'],
      [S('betterfortresses:fortress', ('Encontrar Fortaleza do Nether', 'Find a Nether Fortress')),
       K('minecraft:wither_skeleton', 15)], deps=['nether'], xp=120, sub=('Estrutura + 15 Wither Skeletons', 'Structure + 15 Wither Skeletons'))
    q(c, 'wither', 7.5, -2, ('&8O Wither', '&8The Wither'),
      ['Invoque e derrote o &eWither&r (dica: use &eWitherproof Blocks&r do Mystical Agriculture ou &eStasis Chamber&r do Industrial Foregoing para segurança!).'],
      ['Summon and defeat &eThe Wither&r (tip: Mystical Agriculture &eWitherproof Blocks&r or an Industrial Foregoing &eStasis Chamber&r keep your base safe!).'],
      [K('minecraft:wither', 1)], deps=['fortaleza'], xp_levels=5, shape='hexagon', size=1.3,
      items=[('minecraft:nether_star', 1)], sub=('Chefe clássico', 'Classic boss'))

    # Ramo End -> Ender Dragon
    q(c, 'the_end', 2.5, 2, ('&dO Fim: Ender Dragon', '&dThe End: Ender Dragon'),
      ['Encontre a Stronghold (redesenhada pelos YUNG\'s!), entre no &dThe End&r e derrote a &dEnder Dragon&r na ilha reformulada!'],
      ['Locate the Stronghold (redesigned by YUNG\'s!), enter &dThe End&r and defeat the &dEnder Dragon&r on the overhauled island!'],
      [D('minecraft:the_end', ('Entrar no The End', 'Enter The End')), K('minecraft:ender_dragon', 1)],
      deps=['intro'], xp_levels=5, shape='hexagon', size=1.3, sub=('Chefe do End', 'End boss'))

    # Ramo Chefes Overworld: Warden & Elder Guardian
    q(c, 'warden', 5, 0, ('&3O Warden', '&3The Warden'),
      ['Desça até uma &3Ancient City&r (use a Explorer\'s Compass!) e enfrente o &3Warden&r — o mob mais forte do Minecraft vanilla!'],
      ['Venture into an &3Ancient City&r (use the Explorer\'s Compass!) and take down the &3Warden&r — vanilla Minecraft\'s deadliest foe!'],
      [K('minecraft:warden', 1)], deps=['intro'], xp_levels=5, shape='hexagon', size=1.3,
      items=[('minecraft:echo_shard', 8)], sub=('Terror do Deep Dark', 'Terror of the Deep Dark'))
    q(c, 'elder_guardian', 5, 2.5, ('Guardião Ancião', 'Elder Guardian'),
      ['Explore um &bMonumento Oceânico&r (redesenhado pelos YUNG\'s!) e derrote um &bElder Guardian&r.'],
      ['Explore an &bOcean Monument&r (redesigned by YUNG\'s!) and defeat an &bElder Guardian&r.'],
      [S('betteroceanmonuments:ocean_monument', ('Encontrar Monumento Oceânico', 'Find an Ocean Monument')),
       K('minecraft:elder_guardian', 1)], deps=['intro'], xp=250, sub=('Monumento Oceânico', 'Ocean Monument'))

    # Marco final do Quadro de Caçadas
    q(c, 'cacador_mestre', 10, 0, ('&6Caçador Lendário', '&6Legendary Hunter'),
      ['Você derrotou os quatro grandes desafios vanilla (&eWither&r, &dEnder Dragon&r, &3Warden&r e &bElder Guardian&r)!',
       'Agora você está mais do que pronto para encarar os &68 Chefes do Cataclysm&r no capítulo Objetivo Final!'],
      ['You have conquered all four major vanilla foes (&eWither&r, &dEnder Dragon&r, &3Warden&r and &bElder Guardian&r)!',
       'You are more than ready to take on all &68 Cataclysm Bosses&r in the Final Goal chapter!'],
      [C], deps=['wither', 'the_end', 'warden', 'elder_guardian'], xp_levels=15, shape='gear', size=1.6,
      items=[('minecraft:totem_of_undying', 2), ('minecraft:enchanted_golden_apple', 2)],
      sub=('4 chefes vanilla derrotados', '4 vanilla bosses slain'))

    # ================= Objetivo Final & Cataclysm =================
    c = chapter(
        'endgame', '&6Objetivo Final & Cataclysm', '&6Final Goal & Cataclysm',
        'cataclysm:ignitium_ingot', 21, group='exploracao_endgame',
        sub=('Todos os 8 chefes do Cataclysm e os pilares do pack', 'All 8 Cataclysm bosses and the pack pillars'),
    )
    q(c, 'inicio', 0, 0, ('&6O Desafio Final', '&6The Final Challenge'),
      ['Hora de testar tudo o que você automatizou, encantou com &eApotheosis&r e alimentou com seus reatores.',
       'Cace os &e8 grandes chefes do L_Ender\'s Cataclysm&r e domine os seis pilares do Bubie Pack (Create, Mekanism, AE2, Ars Nouveau, Voltaic e Bubie).'],
      ['Time to put everything you automated, enchanted with &eApotheosis&r and powered with reactors to the test.',
       'Hunt all &e8 great bosses of L_Ender\'s Cataclysm&r and master the six pillars of Bubie Pack (Create, Mekanism, AE2, Ars Nouveau, Voltaic and Bubie).'],
      [C], shape='pentagon', size=2.0, sub=('O teste definitivo', 'The ultimate test'))
    q(c, 'olhos', -2.5, 0, ('Olhos do Cataclysm', 'Cataclysm Eyes'),
      ['Cada um dos &e8 chefes do Cataclysm&r tem sua própria arena. Crie um &eOlho&r (Flame, Monstrous, Mech, Curse, Void, Abyss, Desert ou Storm) e jogue-o no ar para localizar a estrutura!'],
      ['Each of the &e8 Cataclysm bosses&r has its own arena. Craft an &eEye&r (Flame, Monstrous, Mech, Curse, Void, Abyss, Desert or Storm) and throw it to locate the structure!'],
      [I('cataclysm:flame_eye')], deps=['inicio'], xp=60, table='exploracao', sub=('Localize as 8 arenas', 'Locate all 8 arenas'))

    # Os 4 chefes originais (chaves preservadas + kill task adicionada!)
    q(c, 'monstrosity', -5, -3, ('Netherite Monstrosity', 'Netherite Monstrosity'),
      ['Use o &eEye of Monstrous&r no Nether para achar a &eSoul Blacksmith&r.',
       'Enfrente a &eNetherite Monstrosity&r e colete o &eMonstrous Horn&r!'],
      ['Use the &eEye of Monstrous&r in the Nether to find the &eSoul Blacksmith&r.',
       'Defeat the &eNetherite Monstrosity&r and claim the &eMonstrous Horn&r!'],
      [K('cataclysm:netherite_monstrosity', 1), I('cataclysm:monstrous_horn')], deps=['olhos'], xp_levels=5,
      items=[('minecraft:netherite_scrap', 4)], sub=('Soul Blacksmith (Nether)', 'Soul Blacksmith (Nether)'))
    q(c, 'ignis', -5, -1, ('Ignis', 'Ignis'),
      ['Use o &eEye of Flame&r no Nether para encontrar a &eBurning Arena&r. Derrote um Ignited Revenant para obter Burning Ashes e acenda o Altar of Fire.',
       'Derrote &eIgnis&r e forje o &eIgnitium Ingot&r com as cinzas!'],
      ['Use the &eEye of Flame&r in the Nether to locate the &eBurning Arena&r. Slay an Ignited Revenant for Burning Ashes and light the Altar of Fire.',
       'Defeat &eIgnis&r and forge the &eIgnitium Ingot&r!'],
      [K('cataclysm:ignis', 1), I('cataclysm:ignitium_ingot')], deps=['olhos'], xp_levels=5,
      items=[('minecraft:netherite_ingot', 1)], sub=('Burning Arena (Nether)', 'Burning Arena (Nether)'))
    q(c, 'harbinger', -5, 1, ('The Harbinger', 'The Harbinger'),
      ['Use o &eEye of Mech&r no Overworld para achar a &eAncient Factory&r.',
       'Acorde &eThe Harbinger&r com uma &eNether Star&r e derrote-o para obter o &eWitherite Ingot&r!'],
      ['Use the &eEye of Mech&r in the Overworld to find the &eAncient Factory&r.',
       'Awaken &eThe Harbinger&r with a &eNether Star&r and defeat it for the &eWitherite Ingot&r!'],
      [K('cataclysm:the_harbinger', 1), I('cataclysm:witherite_ingot')], deps=['olhos'], xp_levels=5,
      items=[('minecraft:nether_star', 1)], sub=('Ancient Factory (Overworld)', 'Ancient Factory (Overworld)'))
    q(c, 'maledictus', -5, 3, ('Maledictus', 'Maledictus'),
      ['Use o &eEye of Curse&r em biomas nevados para achar a &eFrosted Prison&r.',
       'Derrote &eMaledictus&r e conquiste o &eCursium Ingot&r!'],
      ['Use the &eEye of Curse&r in snowy biomes to find the &eFrosted Prison&r.',
       'Defeat &eMaledictus&r to claim the &eCursium Ingot&r!'],
      [K('cataclysm:maledictus', 1), I('cataclysm:cursium_ingot')], deps=['olhos'], xp_levels=5,
      items=[('minecraft:diamond_block', 2)], sub=('Frosted Prison (Overworld)', 'Frosted Prison (Overworld)'))

    # Os 4 chefes que faltavam do Cataclysm!
    q(c, 'ender_guardian', -7.5, -3, ('Ender Guardian', 'Ender Guardian'),
      ['Use o &eEye of Void&r nas ilhas externas do &dThe End&r para achar a &dRuined Citadel&r.',
       'Derrote o &dEnder Guardian&r e obtenha a &eGauntlet of Guard&r!'],
      ['Use the &eEye of Void&r in the outer &dEnd&r islands to find the &dRuined Citadel&r.',
       'Defeat the &dEnder Guardian&r and claim the &eGauntlet of Guard&r!'],
      [K('cataclysm:ender_guardian', 1), I('cataclysm:gauntlet_of_guard')], deps=['olhos'], xp_levels=5,
      items=[('minecraft:shulker_shell', 4)], sub=('Ruined Citadel (End)', 'Ruined Citadel (End)'))
    q(c, 'leviathan', -7.5, -1, ('The Leviathan', 'The Leviathan'),
      ['Use o &eEye of Abyss&r no oceano para achar a &9Sunken City&r. Coloque um &eAbyssal Sacrifice&r no Altar of Abyss (leve poção ou elmo de respiração aquática!).',
       'Derrote &9The Leviathan&r e consiga as &eTidal Claws&r!'],
      ['Use the &eEye of Abyss&r in the ocean to find the &9Sunken City&r. Place an &eAbyssal Sacrifice&r on the Altar of Abyss (bring water breathing!).',
       'Defeat &9The Leviathan&r and claim the &eTidal Claws&r!'],
      [K('cataclysm:the_leviathan', 1), I('cataclysm:tidal_claws')], deps=['olhos'], xp_levels=5,
      items=[('minecraft:heart_of_the_sea', 2)], sub=('Sunken City (Oceano)', 'Sunken City (Ocean)'))
    q(c, 'remnant', -7.5, 1, ('Ancient Remnant', 'Ancient Remnant'),
      ['Use o &eEye of Desert&r no deserto para localizar a &eCursed Pyramid&r e desperte o chefe com o &eNecklace of the Desert&r.',
       'Derrote o &eAncient Remnant&r e leve o &eRemnant Skull&r!'],
      ['Use the &eEye of Desert&r in a desert to find the &eCursed Pyramid&r and awaken the boss with the &eNecklace of the Desert&r.',
       'Defeat the &eAncient Remnant&r and claim the &eRemnant Skull&r!'],
      [K('cataclysm:ancient_remnant', 1), I('cataclysm:remnant_skull')], deps=['olhos'], xp_levels=5,
      items=[('minecraft:gold_block', 4)], sub=('Cursed Pyramid (Deserto)', 'Cursed Pyramid (Desert)'))
    q(c, 'scylla', -7.5, 3, ('Scylla', 'Scylla'),
      ['Use o &eEye of Storm&r no oceano para localizar a &bAcropolis&r e invoque &bScylla&r com a tempestade.',
       'Derrote &bScylla&r para conquistar a &eEssence of the Storm&r (e forjar &eCeraunus&r)!'],
      ['Use the &eEye of Storm&r over the ocean to find the &bAcropolis&r and awaken &bScylla&r.',
       'Defeat &bScylla&r to obtain the &eEssence of the Storm&r (used to craft &eCeraunus&r)!'],
      [K('cataclysm:scylla', 1), I('cataclysm:essence_of_the_storm')], deps=['olhos'], xp_levels=5,
      items=[('minecraft:emerald_block', 4)], sub=('Acropolis (Oceano)', 'Acropolis (Ocean)'))

    q(c, 'forja_mitica', -2.5, 3, ('Forja Mítica do Cataclysm', 'Cataclysm Mythic Forge'),
      ['A &eMechanical Fusion Anvil&r combina os troféus dos chefes em armas e armaduras lendárias (The Incinerator, W.A.S.W., Ignitium Armor, Cursium Armor, Ceraunus...).'],
      ['The &eMechanical Fusion Anvil&r fuses boss trophies into legendary weapons and armor (The Incinerator, W.A.S.W., Ignitium Armor, Cursium Armor, Ceraunus...).'],
      [I('cataclysm:mechanical_fusion_anvil')], deps=['olhos'], xp=120, optional=True,
      sub=('Armas e armaduras míticas', 'Mythic weapons & armor'))
    q(c, 'lenda_cataclysm', -10, 0, ('&6Lenda do Cataclysm', '&6Cataclysm Legend'),
      ['Você derrotou &etodos os 8 chefes do L_Ender\'s Cataclysm&r — uma conquista digna dos maiores aventureiros do servidor!'],
      ['You have defeated &eall 8 L_Ender\'s Cataclysm bosses&r — a feat worthy of the server\'s greatest adventurers!'],
      [C], deps=['monstrosity', 'ignis', 'harbinger', 'maledictus', 'ender_guardian', 'leviathan', 'remnant', 'scylla'],
      xp_levels=25, shape='gear', size=1.8, optional=True,
      items=[('minecraft:netherite_block', 2), ('cataclysm:ignitium_ingot', 2)],
      sub=('Todos os 8 chefes derrotados!', 'All 8 bosses slain!'))

    # Pilares & Mestre do Bubie Pack (chaves preservadas!)
    q(c, 'pilares', 2.5, 0, ('Os Seis Pilares', 'The Six Pillars'),
      ['Reúna os marcos dos principais mods do pack: &eCreate&r, &eMekanism&r, &eAE2&r, &eArs Nouveau&r, &eVoltaic Dynamics&r e &eBubie&r.'],
      ['Gather the milestones from the pack\'s main mods: &eCreate&r, &eMekanism&r, &eAE2&r, &eArs Nouveau&r, &eVoltaic Dynamics&r and &eBubie&r.'],
      [I('create:precision_mechanism', 4), I('mekanism:digital_miner'), I('ae2:controller'),
       I('ars_nouveau:apprentice_spell_book'), I('voltaicdynamics:advanced_accumulator'), I('bubie:bubie_station')],
      deps=['inicio'], xp_levels=10, size=1.3, items=[('minecraft:nether_star', 2)],
      sub=('Domínio técnico e mágico', 'Tech & magic mastery'))
    q(c, 'mestre', 5, 0, ('&6Mestre do Bubie Pack', '&6Bubie Pack Master'),
      ['Com os troféus do Cataclysm e os seis pilares completos, você zerou o &eBubie Pack&r!',
       'Pegue seu Bubie comemorativo e aproveite a base com os amigos.'],
      ['With the Cataclysm trophies and all six pillars complete, you beat &eBubie Pack&r!',
       'Claim your celebratory Bubie and enjoy the base with your friends.'],
      [I('cataclysm:ignitium_ingot'), I('cataclysm:witherite_ingot'), I('cataclysm:cursium_ingot'),
       I('cataclysm:monstrous_horn'), I('minecraft:nether_star', 2), I('bubie:bubie')],
      deps=['pilares', 'monstrosity', 'ignis', 'harbinger', 'maledictus'], shape='gear', size=2.0, xp_levels=30,
      items=[('bubie:bubie', 1), ('minecraft:nether_star', 4)], sub=('100% Bubie Pack!', '100% Bubie Pack!'))
