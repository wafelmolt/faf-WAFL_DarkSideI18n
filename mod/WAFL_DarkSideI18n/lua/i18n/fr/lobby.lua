-- DarkSide's Collection i18n - options du lobby (Research Mode, DarkLegacyAI), par clé d'option (fr)
-- Fichier de données : T = table de traduction.

T = {
    RSR_Economy = {
        label = "RM : économie",
        help = "rp = points de recherche tirés du revenu et des éliminations. resources = la masse et l'énergie sont prélevées du stockage pendant la recherche ; la banque d'éliminations (part de la masse détruite) est dépensée en premier et couvre aussi l'énergie. Prix de base sans multiplicateur : T2 = 10 000 PR (ressources : 10 000 masse + 400 000 énergie), T3 = 30 000 PR (30 000 masse + 1 200 000 énergie), bonus ordinaire = 237-771 PR (675-2200 masse), vétérance et réductions = 3 625 PR (10 000 masse), unité = sa masse en PR, minimum 100 (ressources : énergie = masse x40).",
        value_help = "Les recherches se paient en : %s",
    },
    RSR_TiersEnabled = {
        label = "RM : recherche des niveaux",
        help = "enabled = T2/T3 doivent être recherchés (les améliorations d'ingénierie de l'ACU sont bloquées jusqu'au déblocage du niveau). disabled = progression technologique d'origine.",
        value_help = "Recherche des niveaux : %s",
    },
    RSR_UnitsEnabled = {
        label = "RM : recherche des unités",
        help = "enabled = les unités des autres mods se recherchent une par une. disabled = toutes les unités de mods sont disponibles d'emblée.",
        value_help = "Recherche des unités de mods : %s",
    },
    RSR_CostMult = {
        label = "RM : multiplicateur des prix",
        help = "Multiplie le prix de toutes les recherches (niveaux, unités, bonus) dans l'économie choisie ; se multiplie avec les multiplicateurs de prix des niveaux, des bonus et des unités. Base à x1 : T2 = 10 000 PR (ressources : 10 000 masse + 400 000 énergie), T3 = 30 000 PR (30 000 masse + 1 200 000 énergie), bonus ordinaire = 237-771 PR (675-2200 masse), unité = sa masse en PR, minimum 100 (énergie = masse x40).",
        value_help = "Le prix de toutes les recherches est multiplié par x%s",
    },
    RSR_TierCost = {
        label = "RM : prix des niveaux",
        help = "Multiplicateur supplémentaire du prix de recherche des niveaux technologiques T2/T3 (les deux économies). Se multiplie avec le multiplicateur général des prix. Base à x1 : T2 = 10 000 PR (ressources : 10 000 masse + 400 000 énergie), T3 = 30 000 PR (30 000 masse + 1 200 000 énergie). Exemple : général x10 et ici x10 = T2 pour 1 000 000 PR.",
        value_help = "Le prix de recherche des niveaux est multiplié par x%s",
    },
    RSR_TierTime = {
        label = "RM : durée des niveaux",
        help = "Multiplicateur de la durée de recherche de T2/T3 (les niveaux ne sont jamais accélérés par la puissance de construction). Base à x1 : T2 = 1200 s (20 minutes), T3 = 1800 s (30 minutes).",
        value_help = "La durée de recherche des niveaux est multipliée par x%s",
    },
    RSR_BuffCost = {
        label = "RM : prix des bonus",
        help = "Multiplicateur du prix des bonus (terre, air, marine, bâtiments, ACU, économie, spécial). Les niveaux et les unités ne sont pas concernés. Se multiplie avec le multiplicateur général des prix. Base du niveau 1 à x1 : bonus ordinaire = 237-771 PR (ressources : 675-2200 de masse seulement), vétérance et réductions = 3 625 PR (10 000 masse). Chaque niveau suivant coûte 10 % de plus que le précédent (vétérance : 25 %, réductions : 50 %).",
        value_help = "Le prix des bonus est multiplié par x%s",
    },
    RSR_BuffPower = {
        label = "RM : puissance des bonus",
        help = "Multiplicateur de la puissance des effets des bonus (dégâts, portée, PV, régénération, cadence de tir, vitesse, puissance de construction, boucliers, économie, réductions). Base à x1 : +10 % par niveau (vitesse +5 %, régénération +5 %, vision +8 %, rayon de bouclier +5 %, réduction de prix -5 %). La vétérance ne change pas d'échelle : son pas est un niveau entier.",
        value_help = "La puissance des effets des bonus est multipliée par x%s",
    },
    RSR_RpUnitMult = {
        label = "RM : prix des unités",
        help = "Prix de recherche d'une unité = son coût en masse x multiplicateur (minimum 100 points). Base à x1 : une unité coûte autant de PR que sa masse (char de 200 masse = 200 PR ; ressources : énergie seulement = masse x40, ces mêmes 200 masse = 8 000 énergie), durée 60 s (accélérée par la puissance de construction).",
        value_help = "La recherche d'une unité coûte x%s de sa masse",
    },
    RSR_RpIncomePct = {
        label = "RM : PR tirés du revenu de masse",
        help = "Pourcentage du revenu de masse (récupération comprise) converti en points de recherche chaque seconde. Au-delà de 100 %, on gagne plus de points que le revenu de masse de l'armée.",
        value_help = "%s pour cent du revenu de masse deviennent des points de recherche",
    },
    RSR_RpKillPct = {
        label = "RM : PR des éliminations",
        help = "Pourcentage de la masse des unités détruites par votre armée (alliés non comptés) ajouté aux points de recherche.",
        value_help = "%s pour cent de la masse des unités détruites deviennent des points de recherche",
    },
    RSR_BpCap = {
        label = "RM : plafond d'accélération par la PC",
        help = "Accélération maximale des recherches par la puissance de construction totale de l'armée (bonus et unités ; les niveaux ne sont jamais accélérés).",
        value_help = "La puissance de construction accélère les recherches jusqu'à x%s",
    },
    RSR_LandAttack = {
        label = "RM : bonus « attaque terrestre »",
        help = "Attaque des forces terrestres (dégâts, portée, vitesse des projectiles). disabled = recherche indisponible dans cette partie.",
    },
    RSR_LandDefense = {
        label = "RM : bonus « défense terrestre »",
        help = "Défense des forces terrestres (vie et régénération). disabled = recherche indisponible dans cette partie.",
    },
    RSR_LandMobility = {
        label = "RM : bonus « mobilité terrestre »",
        help = "Mobilité des forces terrestres (cadence de tir et vitesse). disabled = recherche indisponible dans cette partie.",
    },
    RSR_AirAttack = {
        label = "RM : bonus « attaque aérienne »",
        help = "Attaque de l'aviation (dégâts et portée). disabled = recherche indisponible dans cette partie.",
    },
    RSR_AirDefense = {
        label = "RM : bonus « défense aérienne »",
        help = "Défense de l'aviation (vie et régénération). disabled = recherche indisponible dans cette partie.",
    },
    RSR_AirMobility = {
        label = "RM : bonus « mobilité aérienne »",
        help = "Mobilité de l'aviation (cadence de tir et vitesse). disabled = recherche indisponible dans cette partie.",
    },
    RSR_NavyAttack = {
        label = "RM : bonus « attaque navale »",
        help = "Attaque de la marine (dégâts et portée). disabled = recherche indisponible dans cette partie.",
    },
    RSR_NavyDefense = {
        label = "RM : bonus « défense navale »",
        help = "Défense de la marine (vie et régénération). disabled = recherche indisponible dans cette partie.",
    },
    RSR_NavyMobility = {
        label = "RM : bonus « mobilité navale »",
        help = "Mobilité de la marine (cadence de tir et vitesse). disabled = recherche indisponible dans cette partie.",
    },
    RSR_Veterancy = {
        label = "RM : bonus « vétérance »",
        help = "Achat de niveaux de vétérance pour tous les domaines (terre, air, marine). disabled = recherche indisponible dans cette partie.",
    },
    RSR_Base = {
        label = "RM : bonus « bâtiments et défense »",
        help = "Tous les bonus de la section BÂTIMENTS (dégâts, cadence de tir, portée, blindage, vétérance des bâtiments). disabled = recherches indisponibles dans cette partie.",
    },
    RSR_ACU = {
        label = "RM : bonus « commandant (ACU) »",
        help = "Tous les bonus de la section COMMANDANT (dégâts, cadence de tir, portée, blindage, vitesse, puissance de construction, vétérance). disabled = recherches indisponibles dans cette partie.",
    },
    RSR_ECON = {
        label = "RM : bonus « économie »",
        help = "Tous les bonus de la section ÉCO (extraction de masse, production d'énergie, rendement des extracteurs, puissance de construction de toutes les unités). disabled = recherches indisponibles dans cette partie.",
    },
    RSR_INTEL = {
        label = "RM : bonus « renseignement et capteurs »",
        help = "Tous les bonus de la section RENSEIGNEMENT (optique et radars). disabled = recherches indisponibles dans cette partie.",
    },
    RSR_SPEC = {
        label = "RM : bonus « spéciaux »",
        help = "Tous les bonus de la section SPÉCIAL (boucliers : résistance/régénération/rayon ; réductions sur le prix des unités et des bâtiments). disabled = recherches indisponibles dans cette partie.",
    },
    RSR_Ability = {
        label = "RM : section « capacités » (passives)",
        help = "Toute la section CAPACITÉS : auras des vétérans, vampirisme, renaissance, critiques et autres passifs. disabled = section désactivée dans cette partie.",
    },
    RSR_Support = {
        label = "RM : section « soutien du commandement » (actives)",
        help = "Toute la section SOUTIEN : frappes, appels de renforts, reconnaissance et soutien des troupes avec temps de recharge (utilisable seulement sur une zone visible). disabled = section désactivée dans cette partie.",
    },
    RSR_PW_land_dmg = {
        label = "RM : puissance — Terre : Attaque",
        help = "Multiplicateur personnel de puissance de CE bonus seulement (total = « puissance des bonus » globale × cette valeur). Base à x1 : +10 % de dégâts, de portée, de vitesse et de durée de vie des projectiles par niveau.",
        value_help = "La puissance de l'effet « Terre : Attaque » est multipliée par x%s",
    },
    RSR_PC_land_dmg = {
        label = "RM : prix — Terre : Attaque",
        help = "Multiplicateur personnel du prix des niveaux de CE bonus seulement (se multiplie avec les multiplicateurs généraux des prix). Base du niveau 1 à x1 : 631 PR (ressources : 1800 de masse seulement).",
        value_help = "Le prix de « Terre : Attaque » est multiplié par x%s",
    },
    RSR_PW_land_hp = {
        label = "RM : puissance — Terre : Défense",
        help = "Multiplicateur personnel de puissance de CE bonus seulement (total = « puissance des bonus » globale × cette valeur). Base à x1 : +10 % de vie et une régénération fixe (T1=2..T4=30 PV/s) par niveau.",
        value_help = "La puissance de l'effet « Terre : Défense » est multipliée par x%s",
    },
    RSR_PC_land_hp = {
        label = "RM : prix — Terre : Défense",
        help = "Multiplicateur personnel du prix des niveaux de CE bonus seulement (se multiplie avec les multiplicateurs généraux des prix). Base du niveau 1 à x1 : 596 PR (ressources : 1700 de masse seulement).",
        value_help = "Le prix de « Terre : Défense » est multiplié par x%s",
    },
    RSR_PW_land_rof = {
        label = "RM : puissance — Terre : Mobilité",
        help = "Multiplicateur personnel de puissance de CE bonus seulement (total = « puissance des bonus » globale × cette valeur). Base à x1 : +10 % de cadence de tir et +5 % de vitesse par niveau.",
        value_help = "La puissance de l'effet « Terre : Mobilité » est multipliée par x%s",
    },
    RSR_PC_land_rof = {
        label = "RM : prix — Terre : Mobilité",
        help = "Multiplicateur personnel du prix des niveaux de CE bonus seulement (se multiplie avec les multiplicateurs généraux des prix). Base du niveau 1 à x1 : 561 PR (ressources : 1600 de masse seulement).",
        value_help = "Le prix de « Terre : Mobilité » est multiplié par x%s",
    },
    RSR_PC_land_vet = {
        label = "RM : prix — Terre : Vétérance",
        help = "Multiplicateur personnel du prix des niveaux de CE bonus seulement (se multiplie avec les multiplicateurs généraux des prix). Base du niveau 1 à x1 : 3625 PR (ressources : 10000 de masse seulement).",
        value_help = "Le prix de « Terre : Vétérance » est multiplié par x%s",
    },
    RSR_PW_air_dmg = {
        label = "RM : puissance — Air : Attaque",
        help = "Multiplicateur personnel de puissance de CE bonus seulement (total = « puissance des bonus » globale × cette valeur). Base à x1 : +10 % de dégâts et de portée par niveau.",
        value_help = "La puissance de l'effet « Air : Attaque » est multipliée par x%s",
    },
    RSR_PC_air_dmg = {
        label = "RM : prix — Air : Attaque",
        help = "Multiplicateur personnel du prix des niveaux de CE bonus seulement (se multiplie avec les multiplicateurs généraux des prix). Base du niveau 1 à x1 : 701 PR (ressources : 2000 de masse seulement).",
        value_help = "Le prix de « Air : Attaque » est multiplié par x%s",
    },
    RSR_PW_air_hp = {
        label = "RM : puissance — Air : Défense",
        help = "Multiplicateur personnel de puissance de CE bonus seulement (total = « puissance des bonus » globale × cette valeur). Base à x1 : +10 % de vie et une régénération fixe (T1=2..T4=30 PV/s) par niveau.",
        value_help = "La puissance de l'effet « Air : Défense » est multipliée par x%s",
    },
    RSR_PC_air_hp = {
        label = "RM : prix — Air : Défense",
        help = "Multiplicateur personnel du prix des niveaux de CE bonus seulement (se multiplie avec les multiplicateurs généraux des prix). Base du niveau 1 à x1 : 631 PR (ressources : 1800 de masse seulement).",
        value_help = "Le prix de « Air : Défense » est multiplié par x%s",
    },
    RSR_PW_air_rof = {
        label = "RM : puissance — Air : Mobilité",
        help = "Multiplicateur personnel de puissance de CE bonus seulement (total = « puissance des bonus » globale × cette valeur). Base à x1 : +10 % de cadence de tir et +5 % de vitesse par niveau.",
        value_help = "La puissance de l'effet « Air : Mobilité » est multipliée par x%s",
    },
    RSR_PC_air_rof = {
        label = "RM : prix — Air : Mobilité",
        help = "Multiplicateur personnel du prix des niveaux de CE bonus seulement (se multiplie avec les multiplicateurs généraux des prix). Base du niveau 1 à x1 : 631 PR (ressources : 1800 de masse seulement).",
        value_help = "Le prix de « Air : Mobilité » est multiplié par x%s",
    },
    RSR_PC_air_vet = {
        label = "RM : prix — Air : Vétérance",
        help = "Multiplicateur personnel du prix des niveaux de CE bonus seulement (se multiplie avec les multiplicateurs généraux des prix). Base du niveau 1 à x1 : 3625 PR (ressources : 10000 de masse seulement).",
        value_help = "Le prix de « Air : Vétérance » est multiplié par x%s",
    },
    RSR_PW_navy_dmg = {
        label = "RM : puissance — Marine : Attaque",
        help = "Multiplicateur personnel de puissance de CE bonus seulement (total = « puissance des bonus » globale × cette valeur). Base à x1 : +10 % de dégâts et de portée par niveau.",
        value_help = "La puissance de l'effet « Marine : Attaque » est multipliée par x%s",
    },
    RSR_PC_navy_dmg = {
        label = "RM : prix — Marine : Attaque",
        help = "Multiplicateur personnel du prix des niveaux de CE bonus seulement (se multiplie avec les multiplicateurs généraux des prix). Base du niveau 1 à x1 : 701 PR (ressources : 2000 de masse seulement).",
        value_help = "Le prix de « Marine : Attaque » est multiplié par x%s",
    },
    RSR_PW_navy_hp = {
        label = "RM : puissance — Marine : Défense",
        help = "Multiplicateur personnel de puissance de CE bonus seulement (total = « puissance des bonus » globale × cette valeur). Base à x1 : +10 % de vie et une régénération fixe (T1=2..T4=30 PV/s) par niveau.",
        value_help = "La puissance de l'effet « Marine : Défense » est multipliée par x%s",
    },
    RSR_PC_navy_hp = {
        label = "RM : prix — Marine : Défense",
        help = "Multiplicateur personnel du prix des niveaux de CE bonus seulement (se multiplie avec les multiplicateurs généraux des prix). Base du niveau 1 à x1 : 631 PR (ressources : 1800 de masse seulement).",
        value_help = "Le prix de « Marine : Défense » est multiplié par x%s",
    },
    RSR_PW_navy_rof = {
        label = "RM : puissance — Marine : Mobilité",
        help = "Multiplicateur personnel de puissance de CE bonus seulement (total = « puissance des bonus » globale × cette valeur). Base à x1 : +10 % de cadence de tir et +5 % de vitesse par niveau.",
        value_help = "La puissance de l'effet « Marine : Mobilité » est multipliée par x%s",
    },
    RSR_PC_navy_rof = {
        label = "RM : prix — Marine : Mobilité",
        help = "Multiplicateur personnel du prix des niveaux de CE bonus seulement (se multiplie avec les multiplicateurs généraux des prix). Base du niveau 1 à x1 : 596 PR (ressources : 1700 de masse seulement).",
        value_help = "Le prix de « Marine : Mobilité » est multiplié par x%s",
    },
    RSR_PC_navy_vet = {
        label = "RM : prix — Marine : Vétérance",
        help = "Multiplicateur personnel du prix des niveaux de CE bonus seulement (se multiplie avec les multiplicateurs généraux des prix). Base du niveau 1 à x1 : 3625 PR (ressources : 10000 de masse seulement).",
        value_help = "Le prix de « Marine : Vétérance » est multiplié par x%s",
    },
    RSR_PW_base_dmg = {
        label = "RM : puissance — Bâtiments : Dégâts",
        help = "Multiplicateur personnel de puissance de CE bonus seulement (total = « puissance des bonus » globale × cette valeur). Base à x1 : +10 % de dégâts, de vitesse et de durée de vie des projectiles par niveau.",
        value_help = "La puissance de l'effet « Bâtiments : Dégâts » est multipliée par x%s",
    },
    RSR_PC_base_dmg = {
        label = "RM : prix — Bâtiments : Dégâts",
        help = "Multiplicateur personnel du prix des niveaux de CE bonus seulement (se multiplie avec les multiplicateurs généraux des prix). Base du niveau 1 à x1 : 351 PR (ressources : 1000 de masse seulement).",
        value_help = "Le prix de « Bâtiments : Dégâts » est multiplié par x%s",
    },
    RSR_PW_base_rof = {
        label = "RM : puissance — Bâtiments : Cadence de tir",
        help = "Multiplicateur personnel de puissance de CE bonus seulement (total = « puissance des bonus » globale × cette valeur). Base à x1 : +10 % de cadence de tir par niveau.",
        value_help = "La puissance de l'effet « Bâtiments : Cadence de tir » est multipliée par x%s",
    },
    RSR_PC_base_rof = {
        label = "RM : prix — Bâtiments : Cadence de tir",
        help = "Multiplicateur personnel du prix des niveaux de CE bonus seulement (se multiplie avec les multiplicateurs généraux des prix). Base du niveau 1 à x1 : 237 PR (ressources : 675 de masse seulement).",
        value_help = "Le prix de « Bâtiments : Cadence de tir » est multiplié par x%s",
    },
    RSR_PW_base_rng = {
        label = "RM : puissance — Bâtiments : Portée",
        help = "Multiplicateur personnel de puissance de CE bonus seulement (total = « puissance des bonus » globale × cette valeur). Base à x1 : +10 % de portée par niveau.",
        value_help = "La puissance de l'effet « Bâtiments : Portée » est multipliée par x%s",
    },
    RSR_PC_base_rng = {
        label = "RM : prix — Bâtiments : Portée",
        help = "Multiplicateur personnel du prix des niveaux de CE bonus seulement (se multiplie avec les multiplicateurs généraux des prix). Base du niveau 1 à x1 : 351 PR (ressources : 1000 de masse seulement).",
        value_help = "Le prix de « Bâtiments : Portée » est multiplié par x%s",
    },
    RSR_PW_base_hp = {
        label = "RM : puissance — Bâtiments : Blindage",
        help = "Multiplicateur personnel de puissance de CE bonus seulement (total = « puissance des bonus » globale × cette valeur). Base à x1 : +10 % de vie et une régénération fixe par niveau.",
        value_help = "La puissance de l'effet « Bâtiments : Blindage » est multipliée par x%s",
    },
    RSR_PC_base_hp = {
        label = "RM : prix — Bâtiments : Blindage",
        help = "Multiplicateur personnel du prix des niveaux de CE bonus seulement (se multiplie avec les multiplicateurs généraux des prix). Base du niveau 1 à x1 : 421 PR (ressources : 1200 de masse seulement).",
        value_help = "Le prix de « Bâtiments : Blindage » est multiplié par x%s",
    },
    RSR_PC_base_vet = {
        label = "RM : prix — Bâtiments : Vétérance",
        help = "Multiplicateur personnel du prix des niveaux de CE bonus seulement (se multiplie avec les multiplicateurs généraux des prix). Base du niveau 1 à x1 : 3625 PR (ressources : 10000 de masse seulement).",
        value_help = "Le prix de « Bâtiments : Vétérance » est multiplié par x%s",
    },
    RSR_PW_acu_dmg = {
        label = "RM : puissance — ACU : Dégâts",
        help = "Multiplicateur personnel de puissance de CE bonus seulement (total = « puissance des bonus » globale × cette valeur). Base à x1 : +10 % de dégâts de l'ACU par niveau.",
        value_help = "La puissance de l'effet « ACU : Dégâts » est multipliée par x%s",
    },
    RSR_PC_acu_dmg = {
        label = "RM : prix — ACU : Dégâts",
        help = "Multiplicateur personnel du prix des niveaux de CE bonus seulement (se multiplie avec les multiplicateurs généraux des prix). Base du niveau 1 à x1 : 526 PR (ressources : 1500 de masse seulement).",
        value_help = "Le prix de « ACU : Dégâts » est multiplié par x%s",
    },
    RSR_PW_acu_rof = {
        label = "RM : puissance — ACU : Cadence de tir",
        help = "Multiplicateur personnel de puissance de CE bonus seulement (total = « puissance des bonus » globale × cette valeur). Base à x1 : +10 % de cadence de tir par niveau.",
        value_help = "La puissance de l'effet « ACU : Cadence de tir » est multipliée par x%s",
    },
    RSR_PC_acu_rof = {
        label = "RM : prix — ACU : Cadence de tir",
        help = "Multiplicateur personnel du prix des niveaux de CE bonus seulement (se multiplie avec les multiplicateurs généraux des prix). Base du niveau 1 à x1 : 491 PR (ressources : 1400 de masse seulement).",
        value_help = "Le prix de « ACU : Cadence de tir » est multiplié par x%s",
    },
    RSR_PW_acu_rng = {
        label = "RM : puissance — ACU : Portée",
        help = "Multiplicateur personnel de puissance de CE bonus seulement (total = « puissance des bonus » globale × cette valeur). Base à x1 : +10 % de portée par niveau.",
        value_help = "La puissance de l'effet « ACU : Portée » est multipliée par x%s",
    },
    RSR_PC_acu_rng = {
        label = "RM : prix — ACU : Portée",
        help = "Multiplicateur personnel du prix des niveaux de CE bonus seulement (se multiplie avec les multiplicateurs généraux des prix). Base du niveau 1 à x1 : 421 PR (ressources : 1200 de masse seulement).",
        value_help = "Le prix de « ACU : Portée » est multiplié par x%s",
    },
    RSR_PW_acu_hp = {
        label = "RM : puissance — ACU : Blindage",
        help = "Multiplicateur personnel de puissance de CE bonus seulement (total = « puissance des bonus » globale × cette valeur). Base à x1 : +10 % de vie et une régénération fixe de 8 PV/s par niveau.",
        value_help = "La puissance de l'effet « ACU : Blindage » est multipliée par x%s",
    },
    RSR_PC_acu_hp = {
        label = "RM : prix — ACU : Blindage",
        help = "Multiplicateur personnel du prix des niveaux de CE bonus seulement (se multiplie avec les multiplicateurs généraux des prix). Base du niveau 1 à x1 : 561 PR (ressources : 1600 de masse seulement).",
        value_help = "Le prix de « ACU : Blindage » est multiplié par x%s",
    },
    RSR_PW_acu_spd = {
        label = "RM : puissance — ACU : Vitesse",
        help = "Multiplicateur personnel de puissance de CE bonus seulement (total = « puissance des bonus » globale × cette valeur). Base à x1 : +5 % de vitesse par niveau.",
        value_help = "La puissance de l'effet « ACU : Vitesse » est multipliée par x%s",
    },
    RSR_PC_acu_spd = {
        label = "RM : prix — ACU : Vitesse",
        help = "Multiplicateur personnel du prix des niveaux de CE bonus seulement (se multiplie avec les multiplicateurs généraux des prix). Base du niveau 1 à x1 : 316 PR (ressources : 900 de masse seulement).",
        value_help = "Le prix de « ACU : Vitesse » est multiplié par x%s",
    },
    RSR_PW_acu_bp = {
        label = "RM : puissance — ACU : Puissance de construction",
        help = "Multiplicateur personnel de puissance de CE bonus seulement (total = « puissance des bonus » globale × cette valeur). Base à x1 : +10 % de puissance de construction par niveau.",
        value_help = "La puissance de l'effet « ACU : Puissance de construction » est multipliée par x%s",
    },
    RSR_PC_acu_bp = {
        label = "RM : prix — ACU : Puissance de construction",
        help = "Multiplicateur personnel du prix des niveaux de CE bonus seulement (se multiplie avec les multiplicateurs généraux des prix). Base du niveau 1 à x1 : 456 PR (ressources : 1300 de masse seulement).",
        value_help = "Le prix de « ACU : Puissance de construction » est multiplié par x%s",
    },
    RSR_PC_acu_vet = {
        label = "RM : prix — ACU : Vétérance",
        help = "Multiplicateur personnel du prix des niveaux de CE bonus seulement (se multiplie avec les multiplicateurs généraux des prix). Base du niveau 1 à x1 : 3625 PR (ressources : 10000 de masse seulement).",
        value_help = "Le prix de « ACU : Vétérance » est multiplié par x%s",
    },
    RSR_PW_econ_mass = {
        label = "RM : puissance — Économie : Extraction de masse",
        help = "Multiplicateur personnel de puissance de CE bonus seulement (total = « puissance des bonus » globale × cette valeur). Base à x1 : +20 % d'extraction de masse par niveau (en pourcentage).",
        value_help = "La puissance de l'effet « Économie : Extraction de masse » est multipliée par x%s",
    },
    RSR_PC_econ_mass = {
        label = "RM : prix — Économie : Extraction de masse",
        help = "Multiplicateur personnel du prix des niveaux de CE bonus seulement (se multiplie avec les multiplicateurs généraux des prix). Base du niveau 1 à x1 : 1402 PR (ressources : 4000 de masse seulement).",
        value_help = "Le prix de « Économie : Extraction de masse » est multiplié par x%s",
    },
    RSR_PW_econ_energy = {
        label = "RM : puissance — Économie : Production d'énergie",
        help = "Multiplicateur personnel de puissance de CE bonus seulement (total = « puissance des bonus » globale × cette valeur). Base à x1 : +10 % de production d'énergie par niveau.",
        value_help = "La puissance de l'effet « Économie : Production d'énergie » est multipliée par x%s",
    },
    RSR_PC_econ_energy = {
        label = "RM : prix — Économie : Production d'énergie",
        help = "Multiplicateur personnel du prix des niveaux de CE bonus seulement (se multiplie avec les multiplicateurs généraux des prix). Base du niveau 1 à x1 : 526 PR (ressources : 1500 de masse seulement).",
        value_help = "Le prix de « Économie : Production d'énergie » est multiplié par x%s",
    },
    RSR_PW_econ_massrate = {
        label = "RM : puissance — Économie : Extracteurs (fixe)",
        help = "Multiplicateur personnel de puissance de CE bonus seulement (total = « puissance des bonus » globale × cette valeur). Base à x1 : +0,25 masse/s pour chacun de vos extracteurs par niveau.",
        value_help = "La puissance de l'effet « Économie : Extracteurs (fixe) » est multipliée par x%s",
    },
    RSR_PC_econ_massrate = {
        label = "RM : prix — Économie : Extracteurs (fixe)",
        help = "Multiplicateur personnel du prix des niveaux de CE bonus seulement (se multiplie avec les multiplicateurs généraux des prix). Base du niveau 1 à x1 : 150 PR (ressources : 300 de masse seulement).",
        value_help = "Le prix de « Économie : Extracteurs (fixe) » est multiplié par x%s",
    },
    RSR_PW_econ_bp = {
        label = "RM : puissance — Économie : Puissance de construction (tout)",
        help = "Multiplicateur personnel de puissance de CE bonus seulement (total = « puissance des bonus » globale × cette valeur). Base à x1 : +10 % de puissance de construction de toutes les unités par niveau.",
        value_help = "La puissance de l'effet « Économie : Puissance de construction (tout) » est multipliée par x%s",
    },
    RSR_PC_econ_bp = {
        label = "RM : prix — Économie : Puissance de construction (tout)",
        help = "Multiplicateur personnel du prix des niveaux de CE bonus seulement (se multiplie avec les multiplicateurs généraux des prix). Base du niveau 1 à x1 : 631 PR (ressources : 1800 de masse seulement).",
        value_help = "Le prix de « Économie : Puissance de construction (tout) » est multiplié par x%s",
    },
    RSR_PW_intel_optics = {
        label = "RM : puissance — Renseignement : Optique",
        help = "Multiplicateur personnel de puissance de CE bonus seulement (total = « puissance des bonus » globale × cette valeur). Base à x1 : +8 % de rayon de vision par niveau.",
        value_help = "La puissance de l'effet « Renseignement : Optique » est multipliée par x%s",
    },
    RSR_PC_intel_optics = {
        label = "RM : prix — Renseignement : Optique",
        help = "Multiplicateur personnel du prix des niveaux de CE bonus seulement (se multiplie avec les multiplicateurs généraux des prix). Base du niveau 1 à x1 : 561 PR (ressources : 1600 de masse seulement).",
        value_help = "Le prix de « Renseignement : Optique » est multiplié par x%s",
    },
    RSR_PW_intel_radar = {
        label = "RM : puissance — Renseignement : Réseau radar",
        help = "Multiplicateur personnel de puissance de CE bonus seulement (total = « puissance des bonus » globale × cette valeur). Base à x1 : +10 % de rayon radar par niveau.",
        value_help = "La puissance de l'effet « Renseignement : Réseau radar » est multipliée par x%s",
    },
    RSR_PC_intel_radar = {
        label = "RM : prix — Renseignement : Réseau radar",
        help = "Multiplicateur personnel du prix des niveaux de CE bonus seulement (se multiplie avec les multiplicateurs généraux des prix). Base du niveau 1 à x1 : 631 PR (ressources : 1800 de masse seulement).",
        value_help = "Le prix de « Renseignement : Réseau radar » est multiplié par x%s",
    },
    RSR_PW_spec_shield = {
        label = "RM : puissance — Spécial : Puissance des boucliers",
        help = "Multiplicateur personnel de puissance de CE bonus seulement (total = « puissance des bonus » globale × cette valeur). Base à x1 : +10 % de résistance des boucliers par niveau.",
        value_help = "La puissance de l'effet « Spécial : Puissance des boucliers » est multipliée par x%s",
    },
    RSR_PC_spec_shield = {
        label = "RM : prix — Spécial : Puissance des boucliers",
        help = "Multiplicateur personnel du prix des niveaux de CE bonus seulement (se multiplie avec les multiplicateurs généraux des prix). Base du niveau 1 à x1 : 631 PR (ressources : 1800 de masse seulement).",
        value_help = "Le prix de « Spécial : Puissance des boucliers » est multiplié par x%s",
    },
    RSR_PW_spec_shield_regen = {
        label = "RM : puissance — Spécial : Régénération des boucliers",
        help = "Multiplicateur personnel de puissance de CE bonus seulement (total = « puissance des bonus » globale × cette valeur). Base à x1 : +10 % de régénération des boucliers par niveau.",
        value_help = "La puissance de l'effet « Spécial : Régénération des boucliers » est multipliée par x%s",
    },
    RSR_PC_spec_shield_regen = {
        label = "RM : prix — Spécial : Régénération des boucliers",
        help = "Multiplicateur personnel du prix des niveaux de CE bonus seulement (se multiplie avec les multiplicateurs généraux des prix). Base du niveau 1 à x1 : 526 PR (ressources : 1500 de masse seulement).",
        value_help = "Le prix de « Spécial : Régénération des boucliers » est multiplié par x%s",
    },
    RSR_PW_spec_shield_size = {
        label = "RM : puissance — Spécial : Rayon des boucliers",
        help = "Multiplicateur personnel de puissance de CE bonus seulement (total = « puissance des bonus » globale × cette valeur). Base à x1 : +5 % de rayon des boucliers par niveau (20 niveaux max).",
        value_help = "La puissance de l'effet « Spécial : Rayon des boucliers » est multipliée par x%s",
    },
    RSR_PC_spec_shield_size = {
        label = "RM : prix — Spécial : Rayon des boucliers",
        help = "Multiplicateur personnel du prix des niveaux de CE bonus seulement (se multiplie avec les multiplicateurs généraux des prix). Base du niveau 1 à x1 : 771 PR (ressources : 2200 de masse seulement).",
        value_help = "Le prix de « Spécial : Rayon des boucliers » est multiplié par x%s",
    },
    RSR_PW_spec_unit_cost = {
        label = "RM : puissance — Spécial : Réduction unités",
        help = "Multiplicateur personnel de puissance de CE bonus seulement (total = « puissance des bonus » globale × cette valeur). Base à x1 : -5 % de coût des unités par niveau (20 niveaux max).",
        value_help = "La puissance de l'effet « Spécial : Réduction unités » est multipliée par x%s",
    },
    RSR_PC_spec_unit_cost = {
        label = "RM : prix — Spécial : Réduction unités",
        help = "Multiplicateur personnel du prix des niveaux de CE bonus seulement (se multiplie avec les multiplicateurs généraux des prix). Base du niveau 1 à x1 : 3625 PR (ressources : 10000 de masse seulement).",
        value_help = "Le prix de « Spécial : Réduction unités » est multiplié par x%s",
    },
    RSR_PW_spec_base_cost = {
        label = "RM : puissance — Spécial : Réduction bâtiments",
        help = "Multiplicateur personnel de puissance de CE bonus seulement (total = « puissance des bonus » globale × cette valeur). Base à x1 : -5 % de coût des bâtiments par niveau (20 niveaux max).",
        value_help = "La puissance de l'effet « Spécial : Réduction bâtiments » est multipliée par x%s",
    },
    RSR_PC_spec_base_cost = {
        label = "RM : prix — Spécial : Réduction bâtiments",
        help = "Multiplicateur personnel du prix des niveaux de CE bonus seulement (se multiplie avec les multiplicateurs généraux des prix). Base du niveau 1 à x1 : 3625 PR (ressources : 10000 de masse seulement).",
        value_help = "Le prix de « Spécial : Réduction bâtiments » est multiplié par x%s",
    },
    DLAIMiniExps = {
        label = "DLAI : mini-expés des IA",
        help = "Construction des unités mini-expérimentales (mini-expés Total Mayhem, Wyvern, 4D, FBP, etc., construites par les ingénieurs). off = l'IA n'en construit jamais. moderate = rythme normal pour toutes les IA (début après 45 secondes, vérification toutes les 15 secondes, constructions simultanées limitées selon le revenu de l'équipe 8/15/30/60 de masse). auto (par défaut) = rythme selon le caractère de l'IA : agressif en général (début après 20 secondes, exigences économiques deux fois plus souples, +1 construction simultanée), modéré pour easy. Les mini-expés se débloquent toujours par la recherche (Research Mode). Fin de partie (ère T3) : priorité aux mini-expés T3 et plus, limites de constructions simultanées élargies, seuil de masse relevé ; un mini-expé en train de perdre se replie, couvert par les chars ordinaires.",
        value_help = "Construction des mini-expés des IA (DarkLegacyAI) : %s",
    },
}
