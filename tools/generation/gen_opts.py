import json,re,sys
o=json.load(open('/tmp/work/rmopts.json'))
DOM={'Авиация':'Air','Наземные':'Terre','Флот':'Marine','БМК':'ACU','Здания':'Bâtiments','Разведка':'Renseignement','Спец':'Spécial','Экономика':'Économie'}
NAM={'Атака':'Attaque','Ветеранство':'Vétérance','Защита':'Défense','Мобильность':'Mobilité','Броня':'Blindage','Дальность':'Portée','Мощность стр-ва':'Puissance de construction','Скорострельность':'Cadence de tir','Скорость':'Vitesse','Урон':'Dégâts','Оптика':'Optique','Радарная сеть':'Réseau radar','Мощь щитов':'Puissance des boucliers','Радиус щитов':'Rayon des boucliers','Реген щитов':'Régénération des boucliers','Скидка на здания':'Réduction bâtiments','Скидка на юнитов':'Réduction unités','БП всех юнитов':'Puissance de construction (tout)','Выработка энергии':'Production d\'énergie','Добыча массы':'Extraction de masse','Мексы (фикс)':'Extracteurs (fixe)'}
BASE={
'+0.25 массы/с каждому своему мексу за уровень.':'+0,25 masse/s pour chacun de vos extracteurs par niveau.',
'+10% выработки энергии за уровень.':"+10 % de production d'énergie par niveau.",
'+10% дальности за уровень.':'+10 % de portée par niveau.',
'+10% здоровья и фиксированный реген (Т1=2..Т4=30 ХП/с) за уровень.':'+10 % de vie et une régénération fixe (T1=2..T4=30 PV/s) par niveau.',
'+10% здоровья и фиксированный реген 8 ХП/с за уровень.':'+10 % de vie et une régénération fixe de 8 PV/s par niveau.',
'+10% здоровья и фиксированный реген за уровень.':'+10 % de vie et une régénération fixe par niveau.',
'+10% мощности строительства за уровень.':'+10 % de puissance de construction par niveau.',
'+10% прочности щитов за уровень.':'+10 % de résistance des boucliers par niveau.',
'+10% радиуса радаров за уровень.':'+10 % de rayon radar par niveau.',
'+10% регенерации щитов за уровень.':'+10 % de régénération des boucliers par niveau.',
'+10% скорострельности за уровень.':'+10 % de cadence de tir par niveau.',
'+10% скорострельности и +5% скорости за уровень.':'+10 % de cadence de tir et +5 % de vitesse par niveau.',
'+10% строймощности всех юнитов за уровень.':'+10 % de puissance de construction de toutes les unités par niveau.',
'+10% урона БМК за уровень.':"+10 % de dégâts de l'ACU par niveau.",
'+10% урона и дальности за уровень.':'+10 % de dégâts et de portée par niveau.',
'+10% урона, дальности, скорости и времени жизни снарядов за уровень.':'+10 % de dégâts, de portée, de vitesse et de durée de vie des projectiles par niveau.',
'+10% урона, скорости и времени жизни снарядов за уровень.':'+10 % de dégâts, de vitesse et de durée de vie des projectiles par niveau.',
'+20% добычи массы за уровень (процентная).':"+20 % d'extraction de masse par niveau (en pourcentage).",
'+5% радиуса щитов за уровень (макс 20 уровней).':'+5 % de rayon des boucliers par niveau (20 niveaux max).',
'+5% скорости за уровень.':'+5 % de vitesse par niveau.',
'+8% радиуса обзора за уровень.':'+8 % de rayon de vision par niveau.',
'-5% цены зданий за уровень (макс 20 уровней).':'-5 % de coût des bâtiments par niveau (20 niveaux max).',
'-5% цены юнитов за уровень (макс 20 уровней).':'-5 % de coût des unités par niveau (20 niveaux max).',
}
DIS=' disabled = recherche indisponible dans cette partie.'
DISS=' disabled = section désactivée dans cette partie.'
FIX={
'RSR_Economy':('RM : économie',"rp = points de recherche tirés du revenu et des éliminations. resources = la masse et l'énergie sont prélevées du stockage pendant la recherche ; la banque d'éliminations (part de la masse détruite) est dépensée en premier et couvre aussi l'énergie. Prix de base sans multiplicateur : T2 = 10 000 PR (ressources : 10 000 masse + 400 000 énergie), T3 = 30 000 PR (30 000 masse + 1 200 000 énergie), bonus ordinaire = 237-771 PR (675-2200 masse), vétérance et réductions = 3 625 PR (10 000 masse), unité = sa masse en PR, minimum 100 (ressources : énergie = masse x40).",'Les recherches se paient en : %s'),
'RSR_TiersEnabled':('RM : recherche des niveaux',"enabled = T2/T3 doivent être recherchés (les améliorations d'ingénierie de l'ACU sont bloquées jusqu'au déblocage du niveau). disabled = progression technologique d'origine.",'Recherche des niveaux : %s'),
'RSR_UnitsEnabled':('RM : recherche des unités',"enabled = les unités des autres mods se recherchent une par une. disabled = toutes les unités de mods sont disponibles d'emblée.",'Recherche des unités de mods : %s'),
'RSR_CostMult':('RM : multiplicateur des prix',"Multiplie le prix de toutes les recherches (niveaux, unités, bonus) dans l'économie choisie ; se multiplie avec les multiplicateurs de prix des niveaux, des bonus et des unités. Base à x1 : T2 = 10 000 PR (ressources : 10 000 masse + 400 000 énergie), T3 = 30 000 PR (30 000 masse + 1 200 000 énergie), bonus ordinaire = 237-771 PR (675-2200 masse), unité = sa masse en PR, minimum 100 (énergie = masse x40).",'Le prix de toutes les recherches est multiplié par x%s'),
'RSR_TierCost':('RM : prix des niveaux',"Multiplicateur supplémentaire du prix de recherche des niveaux technologiques T2/T3 (les deux économies). Se multiplie avec le multiplicateur général des prix. Base à x1 : T2 = 10 000 PR (ressources : 10 000 masse + 400 000 énergie), T3 = 30 000 PR (30 000 masse + 1 200 000 énergie). Exemple : général x10 et ici x10 = T2 pour 1 000 000 PR.",'Le prix de recherche des niveaux est multiplié par x%s'),
'RSR_TierTime':('RM : durée des niveaux',"Multiplicateur de la durée de recherche de T2/T3 (les niveaux ne sont jamais accélérés par la puissance de construction). Base à x1 : T2 = 1200 s (20 minutes), T3 = 1800 s (30 minutes).",'La durée de recherche des niveaux est multipliée par x%s'),
'RSR_BuffCost':('RM : prix des bonus',"Multiplicateur du prix des bonus (terre, air, marine, bâtiments, ACU, économie, spécial). Les niveaux et les unités ne sont pas concernés. Se multiplie avec le multiplicateur général des prix. Base du niveau 1 à x1 : bonus ordinaire = 237-771 PR (ressources : 675-2200 de masse seulement), vétérance et réductions = 3 625 PR (10 000 masse). Chaque niveau suivant coûte 10 % de plus que le précédent (vétérance : 25 %, réductions : 50 %).",'Le prix des bonus est multiplié par x%s'),
'RSR_BuffPower':('RM : puissance des bonus',"Multiplicateur de la puissance des effets des bonus (dégâts, portée, PV, régénération, cadence de tir, vitesse, puissance de construction, boucliers, économie, réductions). Base à x1 : +10 % par niveau (vitesse +5 %, régénération +5 %, vision +8 %, rayon de bouclier +5 %, réduction de prix -5 %). La vétérance ne change pas d'échelle : son pas est un niveau entier.",'La puissance des effets des bonus est multipliée par x%s'),
'RSR_RpUnitMult':('RM : prix des unités',"Prix de recherche d'une unité = son coût en masse x multiplicateur (minimum 100 points). Base à x1 : une unité coûte autant de PR que sa masse (char de 200 masse = 200 PR ; ressources : énergie seulement = masse x40, ces mêmes 200 masse = 8 000 énergie), durée 60 s (accélérée par la puissance de construction).","La recherche d'une unité coûte x%s de sa masse"),
'RSR_RpIncomePct':('RM : PR tirés du revenu de masse',"Pourcentage du revenu de masse (récupération comprise) converti en points de recherche chaque seconde. Au-delà de 100 %, on gagne plus de points que le revenu de masse de l'armée.",'%s pour cent du revenu de masse deviennent des points de recherche'),
'RSR_RpKillPct':('RM : PR des éliminations',"Pourcentage de la masse des unités détruites par votre armée (alliés non comptés) ajouté aux points de recherche.",'%s pour cent de la masse des unités détruites deviennent des points de recherche'),
'RSR_BpCap':('RM : plafond d\'accélération par la PC',"Accélération maximale des recherches par la puissance de construction totale de l'armée (bonus et unités ; les niveaux ne sont jamais accélérés).",'La puissance de construction accélère les recherches jusqu\'à x%s'),
'RSR_LandAttack':('RM : bonus « attaque terrestre »','Attaque des forces terrestres (dégâts, portée, vitesse des projectiles).'+DIS,None),
'RSR_LandDefense':('RM : bonus « défense terrestre »','Défense des forces terrestres (vie et régénération).'+DIS,None),
'RSR_LandMobility':('RM : bonus « mobilité terrestre »','Mobilité des forces terrestres (cadence de tir et vitesse).'+DIS,None),
'RSR_AirAttack':('RM : bonus « attaque aérienne »',"Attaque de l'aviation (dégâts et portée)."+DIS,None),
'RSR_AirDefense':('RM : bonus « défense aérienne »',"Défense de l'aviation (vie et régénération)."+DIS,None),
'RSR_AirMobility':('RM : bonus « mobilité aérienne »',"Mobilité de l'aviation (cadence de tir et vitesse)."+DIS,None),
'RSR_NavyAttack':('RM : bonus « attaque navale »','Attaque de la marine (dégâts et portée).'+DIS,None),
'RSR_NavyDefense':('RM : bonus « défense navale »','Défense de la marine (vie et régénération).'+DIS,None),
'RSR_NavyMobility':('RM : bonus « mobilité navale »','Mobilité de la marine (cadence de tir et vitesse).'+DIS,None),
'RSR_Veterancy':('RM : bonus « vétérance »','Achat de niveaux de vétérance pour tous les domaines (terre, air, marine).'+DIS,None),
'RSR_Base':('RM : bonus « bâtiments et défense »','Tous les bonus de la section BÂTIMENTS (dégâts, cadence de tir, portée, blindage, vétérance des bâtiments). disabled = recherches indisponibles dans cette partie.',None),
'RSR_ACU':('RM : bonus « commandant (ACU) »','Tous les bonus de la section COMMANDANT (dégâts, cadence de tir, portée, blindage, vitesse, puissance de construction, vétérance). disabled = recherches indisponibles dans cette partie.',None),
'RSR_ECON':('RM : bonus « économie »',"Tous les bonus de la section ÉCO (extraction de masse, production d'énergie, rendement des extracteurs, puissance de construction de toutes les unités). disabled = recherches indisponibles dans cette partie.",None),
'RSR_INTEL':('RM : bonus « renseignement et capteurs »','Tous les bonus de la section RENSEIGNEMENT (optique et radars). disabled = recherches indisponibles dans cette partie.',None),
'RSR_SPEC':('RM : bonus « spéciaux »','Tous les bonus de la section SPÉCIAL (boucliers : résistance/régénération/rayon ; réductions sur le prix des unités et des bâtiments). disabled = recherches indisponibles dans cette partie.',None),
'RSR_Ability':('RM : section « capacités » (passives)','Toute la section CAPACITÉS : auras des vétérans, vampirisme, renaissance, critiques et autres passifs.'+DISS,None),
'RSR_Support':('RM : section « soutien du commandement » (actives)','Toute la section SOUTIEN : frappes, appels de renforts, reconnaissance et soutien des troupes avec temps de recharge (utilisable seulement sur une zone visible).'+DISS,None),
}
out={}
for x in o:
    k=x['key']; m=re.match(r'RSR_P([WC])_',k)
    if m:
        d,n=re.match(r'RM: (?:сила|цена) — (.*?): (.*)$',x['label']).groups()
        nm=f'{DOM[d]} : {NAM[n]}'
        if m.group(1)=='W':
            b=x['help'].split('База при x1: ',1)[1]
            out[k]={'label':f'RM : puissance — {nm}','help':f'Multiplicateur personnel de puissance de CE bonus seulement (total = « puissance des bonus » globale × cette valeur). Base à x1 : {BASE[b]}','value_help':f'La puissance de l\'effet « {nm} » est multipliée par x%s'}
        else:
            a,b=re.search(r'(\d+) РП \(ресурсы: (\d+) только массы\)',x['help']).groups()
            out[k]={'label':f'RM : prix — {nm}','help':f'Multiplicateur personnel du prix des niveaux de CE bonus seulement (se multiplie avec les multiplicateurs généraux des prix). Base du niveau 1 à x1 : {a} PR (ressources : {b} de masse seulement).','value_help':f'Le prix de « {nm} » est multiplié par x%s'}
    else:
        l,h,vh=FIX[k]; e={'label':l,'help':h}
        if vh: e['value_help']=vh
        out[k]=e
json.dump(out,open(sys.argv[1],'w'),ensure_ascii=False,indent=1)
print(len(out))
