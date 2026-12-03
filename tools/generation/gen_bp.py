import json,re
src=json.load(open('/tmp/work/bp_src.json'))
ROLE={'боевой':('de combat','combat'),'осадный':('de siège','siege'),'снайперский':('de précision','sniper'),'штурмовой':("d'assaut",'assault')}
W={'лёгкий':('léger','légère','light'),'лёгкая':('léger','légère','light'),'средний':('moyen','moyenne','medium'),'средняя':('moyen','moyenne','medium'),'тяжёлый':('lourd','lourde','heavy'),'тяжёлая':('lourd','lourde','heavy')}
N={'бомбардировщик':('bombardier',0,'bomber'),'бот':('bot',0,'bot'),'крейсер':('croiseur',0,'cruiser'),'самолёт':('avion',0,'aircraft'),
'спец-юнит':('unité spéciale',1,'special unit'),'танк':('char',0,'tank'),'фрегат':('frégate',1,'frigate'),'ховер':('aéroglisseur',0,'hover'),
'корабль':('navire',0,'ship'),'линкор':('cuirassé',0,'battleship'),'экспериментал':('expérimental',0,'experimental'),'эсминец':('destroyer',0,'destroyer'),
'катер':('vedette',1,'boat'),'штурмовик':("avion d'attaque",0,'gunship'),'перехватчик':('intercepteur',0,'interceptor'),'разведчик':('éclaireur',0,'scout'),
'транспорт':('transport',0,'transport'),'торпедоносец':('bombardier-torpilleur',0,'torpedo bomber'),'торпедный корабль':('navire lance-torpilles',0,'torpedo ship'),
'ПВО-установка':('DCA',1,'AA unit'),'ПРО-машина':('véhicule anti-missiles',0,'anti-missile vehicle'),'авианосец':('porte-avions',0,'carrier'),'инженер':('ingénieur',0,'engineer')}
def cap(s): return s[0].upper()+s[1:]
FIX={
'Автоматически собирает обломки юнитов вокруг себя.':('Récupère automatiquement les épaves d\'unités autour de lui.','Automatically reclaims unit wreckage around itself.'),
'Аэродром':('Aérodrome','Airfield'),'БМК: Макс.':('ACU : Max.','ACU: Max.'),'Береговая артиллерия':('Artillerie côtière','Coastal artillery'),
'Броня':('Blindage','Armor'),'Генератор щита':('Générateur de bouclier','Shield generator'),'Дальнобойная артиллерия':('Artillerie à longue portée','Long-range artillery'),
'Дальнобойная береговая артиллерия. Можно строить на воде и на суше. Атакует только морские цели.':('Artillerie côtière à longue portée. Se construit sur l\'eau et sur terre. N\'attaque que les cibles navales.','Long-range coastal artillery. Can be built on water and on land. Attacks naval targets only.'),
'Завод':('Usine','Factory'),'Инженерная станция':("Station d'ingénierie",'Engineering station'),'Легкая мина':('Mine légère','Light mine'),
'Масс-генератор':('Générateur de masse','Mass generator'),'Наблюдательная вышка':("Tour d'observation",'Observation tower'),'Оборонительная башня':('Tour défensive','Defense tower'),
'Осадная артиллерия':('Artillerie de siège','Siege artillery'),'ПВО-башня':('Tour de DCA','AA tower'),'Противоракетная оборона':('Défense anti-missiles','Missile defense'),
'Регенерация':('Régénération','Regeneration'),'Реклейм туррель':('Tourelle de récupération','Reclaim turret'),'Сенсорная вышка':('Tour de capteurs','Sensor tower'),
'Специальная постройка':('Bâtiment spécial','Special structure'),'Стена':('Mur','Wall'),'Стратегическая установка':('Installation stratégique','Strategic installation'),
'Торпедная башня':('Tour lance-torpilles','Torpedo tower'),'Тяжелый боевой бот':('Bot lourd de combat','Heavy combat bot'),
'Тяжелый бот. Эффективен против любой наземной техники. Уязвим для штурмовой авиации и тяжелых оборонительных укреплений':('Bot lourd. Efficace contre tout véhicule terrestre. Vulnérable aux avions d\'attaque et aux fortifications défensives lourdes','Heavy bot. Effective against any land vehicle. Vulnerable to gunships and heavy defensive fortifications'),
'Хранилище ресурсов':('Stockage de ressources','Resource storage'),'Щит':('Bouclier','Shield'),'Экономическая постройка':('Bâtiment économique','Economic structure'),
'Экспериментальный завод: строит наземные и воздушные войска':('Usine expérimentale : construit des troupes terrestres et aériennes','Experimental factory: builds land and air forces'),
'Экспериментальный завод: строит наземные и воздушные войска. ХП - 112000.':('Usine expérimentale : construit des troupes terrestres et aériennes. PV - 112000.','Experimental factory: builds land and air forces. HP - 112000.'),
'Экспериментальный фабрикатор массы':('Fabricateur de masse expérimental','Experimental mass fabricator'),
'легендарный командир (макс. апгрейд)':('Commandant légendaire (améliorations max)','Legendary commander (max upgrades)'),
'разведчик':('Éclaireur','Scout'),'торпедоносец':('Bombardier-torpilleur','Torpedo bomber'),
# Strategic Escalation names (proper names, transliterated)
'Апофис':('Apophis','Apophis'),'Бастион':('Bastion','Bastion'),'Возмездие':('Vengeance','Retribution'),'Завеса':('Voile','Veil'),'Зенит':('Zénith','Zenith'),
'Ила':('Ila','Ila'),'Ию':('Iyu','Iyu'),'Лансер':('Lancier','Lancer'),'Маяк':('Phare','Beacon'),'Никс':('Nyx','Nyx'),'Пелена':('Linceul','Shroud'),
'Расплата':('Châtiment','Reckoning'),'Страж':('Gardien','Guardian'),'Требюше':('Trébuchet','Trebuchet'),'Убежище':('Refuge','Sanctuary'),
'Уху':('Uhu','Uhu'),'Уша':('Usha','Usha'),'Химера':('Chimère','Chimera'),'Часовой':('Sentinelle','Sentinel'),
}
FAM=re.compile(r'^(Щит: \d+ HP, реген\. \d+/с|(Усиленный щит|Поле регенерации|Броневой каркас) Mk\d|Регенерация \+\d+ HP/с \(итог \+\d+\)|Макс\. ХП \+\d+% \(итог \+\d+%\))$')
fr={};en={};left=[]
for s in src:
    if s in FIX: fr[s],en[s]=FIX[s]; continue
    if FAM.match(s): continue
    p=s.split(' ')
    role=None
    if p[0] in ROLE: role=p.pop(0)
    w=p.pop(0); noun=' '.join(p)
    if w not in W or noun not in N: left.append(s); continue
    nf,fem,ne=N[noun]; adj=W[w][1 if fem else 0]
    if noun=='штурмовик' and role=='штурмовой': rf,re_='',''
    else: rf,re_=(ROLE[role] if role else ('',''))
    fr[s]=cap(f'{nf} {adj}'+(f' {rf}' if rf else ''))
    en[s]=cap(f'{W[w][2]} '+(f'{re_} ' if re_ else '')+ne)
print('left',left)
json.dump({'fr':fr,'en':en},open('/tmp/work/bp_tr.json','w'),ensure_ascii=False,indent=0)
for s in list(fr)[60:80]: print(s,'=>',fr[s],'|',en[s])
print(len(fr))
