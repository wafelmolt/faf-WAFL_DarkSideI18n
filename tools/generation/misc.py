MODDESC = {
'fr': {
'Adaptive Shields': """Boucliers adaptatifs pour FAF : aucune consommation passive d'énergie tant que le dôme est levé. L'énergie ne sert qu'à la régénération : plus le dôme est endommagé, plus il se régénère vite, et plus la régénération est rapide, plus elle coûte d'énergie (1 PV rendu = N énergie). Sans énergie, le bouclier ne tombe pas, il arrête juste de se régénérer.
Les accumulateurs d'énergie collés au bouclier (adjacence) le renforcent : PV du dôme, vitesse de régénération et rayon (mécanique M&B). Un accumulateur T2 donne 2 fois plus qu'un T1, un T3 2 fois plus qu'un T2.
Les missiles nucléaires (v10) explosent contre le dôme : il absorbe les dégâts jusqu'à ses PV, le reste touche les unités dessous.
Fonctionne sur tous les boucliers du jeu.
Détails et historique des versions dans README.txt.""",
'AreaMexBuild': """Sélectionnez des ingénieurs et entourez une zone avec Ctrl : chaque point de masse libre reçoit un extracteur du même tier que l'ingénieur (T1/T2/T3), chaque point d'hydrocarbure une centrale, et vos bâtiments terminés s'entourent de stockages : extracteurs 4 stockages de masse, centrales à hydrocarbure 12 accumulateurs, usines 16 stockages de masse, boucliers T1 1 accumulateur par face, T2+ et générateurs T2 3, générateurs T3 un anneau serré. Seulement vos bâtiments. Le travail est réparti entre les ingénieurs, qui construisent à portée maximale. Maj = ajouter à la file. Mod de simulation : tout le monde doit l'avoir dans le lobby, partie non classée.""",
'DarkLegacy': """Mod de liaison de la collection DarkLegacy : Adaptive Shields, AreaAttack, AreaMexBuild, AreaReclaim, DarkLegacyAI, DarkLegacy Units, InfiniteMassExtractors, LegacyACU, RandomQuests, Research Mode, SmartFormations, Strategic Escalation FAF, VeterancyUnlimited.
Il ajoute : contrôle automatique de la consommation de ressources ; améliorations de puissance de construction, défense, aura et bouclier pour toutes les usines ; nouvelles adjacences (murs : PV, stockage d'énergie : dégâts des défenses, stockage de masse : puissance de construction des usines) ; portée de construction de 15 cases pour l'ACU et les ingénieurs ; ordre de chargement unique de tous les mods de la collection pour éviter les désynchronisations.
Détails et historique des versions dans README.txt.
Serveur Discord de la collection : https://discord.gg/avfrEMbas""",
'DarkLegacy Units': """Pack d'unités de la collection DarkLegacy, qui fusionne plusieurs mods : BlackOps FAF Unleashed, Total Mayhem, BrewLAN et ses packs, PJ Infrastructure Pack, Ultra Shields, Commander Survival Kit, Wyvern Battle Pack, 4th Dimension, Future Battlefield Pack, XtremWars, BlackOps EXUnits / AR / Alien Nations, BrewLAN 2026 Recycler, Jay Infrastructure Pack, Quantum Resource Generators, Infinite Mass Extractors (extracteurs T4 à T9), Global War (476 unités ; expérimentaux devenus mini-expés T1/T2/T3, faction QAI rattachée aux Cybrans), Reclaim Turret Aggressive, Firey Explosions, Extreme T1 Shields Remastered.
Ne pas activer avec les mods d'origine : ce pack les remplace.
Compilation pour un groupe d'amis ; tout le mérite revient aux auteurs d'origine listés dans le copyright.""",
'DarkLegacyGlobalWar': """Portage de GlobalWar pour FAF : beaucoup de nouvelles unités et mécaniques (téléportations de masse, trous noirs, etc.).
Serveur Discord de la collection : https://discord.gg/avfrEMbas""",
'LegacyACU': """Arbre d'améliorations de l'ACU propre aux quatre factions. Toutes les améliorations peuvent être prises ; une nouvelle amélioration dans un emplacement ne remplace pas la précédente, contrairement au jeu de base. Basé sur GlobalCommanders, réécrit pour FAF.""",
'LegacyACU Icons': """Icônes des améliorations d'ACU pour LegacyACU (mod d'interface séparé : la recherche de textures du jeu ne voit que les mods d'interface). À activer avec LegacyACU.""",
'Smart Formations': """7 formations qui tiennent compte du type d'unité : cercle compact et large, anneau, triangle compact et large, ligne fine et épaisse. Les chars mènent, l'artillerie et les snipers suivent, la DCA mobile et les boucliers sont répartis dans toute la formation, le soutien reste protégé au centre. Sélectionnez des unités, tracez un ordre de déplacement (ou d'attaque-déplacement) et utilisez la molette pour changer de formation. Détails dans README.txt.""",
'Strategic Escalation FAF': """Ajoute une vraie composante nucléaire à Supreme Commander et renforce l'importance de la planification en fin de partie.
Lanceurs nucléaires T1, T2 et T4 pour toutes les factions, et défenses anti-missiles stratégiques T1 et T2. Chaque faction a son propre style d'explosion nucléaire. L'interception dépend des dégâts de la défense et de la résistance du missile.
Missiles nécessaires pour abattre : défense T1 T1/1, T2/2, T3/4, T4/8 ; défense T2 T1/1, T2/1, T3/2, T4/4 ; défense T3 T1/1, T2/1, T3/1, T4/2.
Les missiles nucléaires explosent contre le dôme des boucliers : le dôme absorbe l'explosion, le reste passe s'il est percé.
Missiles tactiques nucléaires (« billy nukes ») sur les lanceurs tactiques T2 fixes (TML) et mobiles (MML) : munitions produites à part, tir manuel ; l'attaque automatique n'utilise que les missiles normaux. 250 masse, 3600 énergie, 30 s de production, portée d'un TML ; dégâts 6000 au centre, 1200 à l'extérieur. Interceptés par les anti-missiles tactiques.
Tous les missiles tactiques standard sont autoguidés (ils suivent la cible vivante).
Les explosions d'artillerie suivent le vrai rayon de dégâts ; l'artillerie mobile T3 reçoit des obus nucléaires ; anneau extérieur des lanceurs T4 renforcé (25000 dégâts, rayon 150). Yolona Oss rééquilibré par rapport aux lanceurs T4.
Historique des versions dans README.txt.""",
'Research Mode': """Research Mode - panneau de recherche à la Supreme Commander 2 pour FAF classique (pas de bâtiment séparé comme dans BrewLAN) : les niveaux technologiques, les bonus d'armée et les unités des autres mods se recherchent d'abord, puis se construisent.
Détails et historique des versions dans README.txt.""",
'Supreme Unit Viewer': """Supreme Unit Viewer - base d'unités en jeu, sur le modèle de celle du client FAF.
Fenêtre listant TOUTES les unités de la partie (FAF de base + tous les mods actifs) : filtres par faction, tier et classe, recherche par nom ; tri en cliquant un en-tête de colonne (PV, DPS, masse, énergie, durée) ; comparaison de 4 unités à la fois avec toutes les caractéristiques et les meilleures valeurs en surbrillance.
Ouvrir : Ctrl+Alt+U ou le bouton-icône au bord gauche de l'écran.
Mod d'interface seulement : ne change pas la simulation, marche en replay et en observateur.""",
},
'en': {
'Adaptive Shields': """Adaptive shields for FAF: no passive energy drain while the dome is up. Energy is spent only on regeneration: the more damaged the dome, the faster it regenerates, and the faster the regen, the higher the energy cost (1 restored HP = N energy). Out of energy, the shield does not drop, it just stops regenerating.
Energy storages placed next to the shield (adjacency) boost it: dome HP, regen speed and radius (M&B mechanic). A T2 storage gives 2x a T1, a T3 2x a T2.
Nukes (v10) detonate on the dome: it absorbs damage up to its HP, the rest hits the units below.
Works on every shield in the game.
See README.txt for details and version history.""",
'AreaMexBuild': """Select engineers and draw an area with Ctrl: every free mass point gets an extractor of the engineer's tier (T1/T2/T3), every hydrocarbon point a hydrocarbon plant, and your finished buildings get surrounded by storages: extractors 4 mass storages, hydrocarbon plants 12 energy storages, factories 16 mass storages, T1 shields 1 storage per side, T2+ and T2 generators 3, T3 generators a tight ring. Your own buildings only. Work is split evenly between engineers, who build from max range. Shift = queue. Sim mod: everyone needs it in the lobby, the game is unranked.""",
'DarkLegacy': """Glue mod of the DarkLegacy collection: Adaptive Shields, AreaAttack, AreaMexBuild, AreaReclaim, DarkLegacyAI, DarkLegacy Units, InfiniteMassExtractors, LegacyACU, RandomQuests, Research Mode, SmartFormations, Strategic Escalation FAF, VeterancyUnlimited.
It adds: automatic resource consumption control; build power, defense, aura and shield upgrades for all factories; new adjacency bonuses (walls: HP, energy storage: defense damage, mass storage: factory build power); 15-cell build range for the ACU and engineers; a single load order for all mods of the collection to avoid desyncs.
See README.txt for the full pack list and version history.
Collection Discord server: https://discord.gg/avfrEMbas""",
'DarkLegacy Units': """Unit pack of the DarkLegacy collection, merging several mods: BlackOps FAF Unleashed, Total Mayhem, BrewLAN and its unit packs, PJ Infrastructure Pack, Ultra Shields, Commander Survival Kit, Wyvern Battle Pack, 4th Dimension, Future Battlefield Pack, XtremWars, BlackOps EXUnits / AR / Alien Nations, BrewLAN 2026 Recycler, Jay Infrastructure Pack, Quantum Resource Generators, Infinite Mass Extractors (T4-T9 extractors), Global War (476 units; experimentals turned into T1/T2/T3 mini-exps, QAI faction merged into Cybran), Reclaim Turret Aggressive, Firey Explosions, Extreme T1 Shields Remastered.
Do not enable together with the source mods: this pack replaces them.
Compilation for a private group of friends; all credit to the original authors listed in copyright; will be taken down on request.""",
'DarkLegacyGlobalWar': """GlobalWar port for FAF: adds many units and new mechanics (mass teleports, black holes, etc.).
Collection Discord server: https://discord.gg/avfrEMbas""",
'LegacyACU': """Custom ACU upgrade tree for all four factions. Every upgrade can be taken; a new upgrade in a slot does not replace the previous one, unlike vanilla. Based on GlobalCommanders, rewritten for FAF.""",
'LegacyACU Icons': """Icon pack for the LegacyACU ACU enhancement tree. UI-only companion mod: the stock UIFile texture fallback only scans ui-only mods, so the sim mod's folder is invisible to it. Enable together with LegacyACU.""",
'Smart Formations': """7 new class-aware formations: compact and wide circle, ring, compact and wide triangle, thin and thick rank line. Tanks lead, artillery and snipers trail, mobile AA and shields are spread evenly across the whole formation, support stays protected in the middle. Select units, drag a move (or attack-move) order and scroll the mouse wheel to cycle formations. See README.txt for details.""",
'Strategic Escalation FAF': """Adds a full nuclear layer to Supreme Commander and makes late-game planning matter more.
T1, T2 and T4 nuke launchers for all factions, and T1 and T2 strategic missile defenses. Each faction has its own nuke explosion style. Interception depends on the defense damage and the missile's durability.
Missiles needed to shoot down: T1 defense T1/1, T2/2, T3/4, T4/8; T2 defense T1/1, T2/1, T3/2, T4/4; T3 defense T1/1, T2/1, T3/1, T4/2.
Nukes detonate on shield domes: the dome absorbs the blast, the rest goes through if it breaks.
Tactical nukes ("billy nukes") on T2 static (TML) and mobile (MML) tactical launchers: ammo built separately, fired manually; auto-attack only uses regular missiles. 250 mass, 3600 energy, 30 s to build, TML range; damage 6000 inner ring, 1200 outer. Intercepted by tactical missile defense.
All standard tactical missiles home in on their target.
Artillery explosions match the real damage radius; T3 mobile artillery gets nuclear shells; T4 launcher outer ring boosted (25000 damage, radius 150). Yolona Oss rebalanced against T4 launchers.
See README.txt for version history.""",
'Research Mode': """Research Mode - a Supreme Commander 2 style research panel for classic FAF (not a separate building as in BrewLAN): tiers, army upgrades and units from other mods are researched first, then built.
See README.txt for details and version history.""",
},
}
DLAI = {
'fr': {'DLAIMiniExps': {'label': 'DLAI : mini-expés des IA',
  'help': "Construction des unités mini-expérimentales (mini-expés Total Mayhem, Wyvern, 4D, FBP, etc., construites par les ingénieurs). off = l'IA n'en construit jamais. moderate = rythme normal pour toutes les IA (début après 45 secondes, vérification toutes les 15 secondes, constructions simultanées limitées selon le revenu de l'équipe 8/15/30/60 de masse). auto (par défaut) = rythme selon le caractère de l'IA : agressif en général (début après 20 secondes, exigences économiques deux fois plus souples, +1 construction simultanée), modéré pour easy. Les mini-expés se débloquent toujours par la recherche (Research Mode). Fin de partie (ère T3) : priorité aux mini-expés T3 et plus, limites de constructions simultanées élargies, seuil de masse relevé ; un mini-expé en train de perdre se replie, couvert par les chars ordinaires.",
  'value_help': 'Construction des mini-expés des IA (DarkLegacyAI) : %s'}},
'en': {'DLAIMiniExps': {'label': 'DLAI: AI mini-exps',
  'help': 'Building of mini-experimental units (Total Mayhem, Wyvern, 4D, FBP mini-exps and others, built by engineers). off = the AI never builds them. moderate = normal pace for every AI (starts after 45 seconds, checks every 15 seconds, parallel builds limited by team income 8/15/30/60 mass). auto (default) = pace by AI personality: usually aggressive (starts after 20 seconds, economic requirements twice as soft, +1 parallel build), moderate for easy. Mini-exps are still unlocked by research (Research Mode). Late game (T3 era): T3+ mini-exps get priority, parallel build limits are widened, the mini-exp mass threshold is raised; a losing mini-exp retreats while regular tanks cover it.',
  'value_help': 'AI mini-exp building (DarkLegacyAI): %s'}},
}
HOTKEY = {'fr': 'DL : cadre de récupération de masse', 'en': 'DL: mass reclaim area'}
