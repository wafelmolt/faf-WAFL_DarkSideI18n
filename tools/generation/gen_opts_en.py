import json,re,sys
o=json.load(open('/tmp/work/rmopts.json'))
DOM={'Авиация':'Air','Наземные':'Land','Флот':'Navy','БМК':'ACU','Здания':'Buildings','Разведка':'Intel','Спец':'Special','Экономика':'Economy'}
NAM={'Атака':'Attack','Ветеранство':'Veterancy','Защита':'Defense','Мобильность':'Mobility','Броня':'Armor','Дальность':'Range','Мощность стр-ва':'Build power','Скорострельность':'Rate of fire','Скорость':'Speed','Урон':'Damage','Оптика':'Optics','Радарная сеть':'Radar network','Мощь щитов':'Shield strength','Радиус щитов':'Shield radius','Реген щитов':'Shield regen','Скидка на здания':'Building discount','Скидка на юнитов':'Unit discount','БП всех юнитов':'Build power (all units)','Выработка энергии':'Energy generation','Добыча массы':'Mass extraction','Мексы (фикс)':'Extractors (flat)'}
BASE={
'+0.25 массы/с каждому своему мексу за уровень.':'+0.25 mass/s to each of your extractors per level.',
'+10% выработки энергии за уровень.':'+10% energy generation per level.',
'+10% дальности за уровень.':'+10% range per level.',
'+10% здоровья и фиксированный реген (Т1=2..Т4=30 ХП/с) за уровень.':'+10% health and a flat regen (T1=2..T4=30 HP/s) per level.',
'+10% здоровья и фиксированный реген 8 ХП/с за уровень.':'+10% health and a flat regen of 8 HP/s per level.',
'+10% здоровья и фиксированный реген за уровень.':'+10% health and a flat regen per level.',
'+10% мощности строительства за уровень.':'+10% build power per level.',
'+10% прочности щитов за уровень.':'+10% shield strength per level.',
'+10% радиуса радаров за уровень.':'+10% radar radius per level.',
'+10% регенерации щитов за уровень.':'+10% shield regeneration per level.',
'+10% скорострельности за уровень.':'+10% rate of fire per level.',
'+10% скорострельности и +5% скорости за уровень.':'+10% rate of fire and +5% speed per level.',
'+10% строймощности всех юнитов за уровень.':'+10% build power of all units per level.',
'+10% урона БМК за уровень.':'+10% ACU damage per level.',
'+10% урона и дальности за уровень.':'+10% damage and range per level.',
'+10% урона, дальности, скорости и времени жизни снарядов за уровень.':'+10% damage, range, projectile speed and lifetime per level.',
'+10% урона, скорости и времени жизни снарядов за уровень.':'+10% damage, projectile speed and lifetime per level.',
'+20% добычи массы за уровень (процентная).':'+20% mass extraction per level (percentage).',
'+5% радиуса щитов за уровень (макс 20 уровней).':'+5% shield radius per level (max 20 levels).',
'+5% скорости за уровень.':'+5% speed per level.',
'+8% радиуса обзора за уровень.':'+8% vision radius per level.',
'-5% цены зданий за уровень (макс 20 уровней).':'-5% building cost per level (max 20 levels).',
'-5% цены юнитов за уровень (макс 20 уровней).':'-5% unit cost per level (max 20 levels).',
}
DIS=' disabled = the research is unavailable in this match.'
DISP=' disabled = these researches are unavailable in this match.'
DISS=' disabled = the section is turned off in this match.'
FIX={
'RSR_Economy':('RM: economy','rp = research points from income and kills. resources = mass + energy are drained from storage while the research runs; the kill bank (a share of destroyed mass) is spent first and also covers energy. Base prices without multipliers: T2 = 10,000 RP (resources: 10,000 mass + 400,000 energy), T3 = 30,000 RP (30,000 mass + 1,200,000 energy), regular upgrade = 237-771 RP (675-2200 mass), veterancy and discounts = 3,625 RP (10,000 mass), unit = its mass in RP, min 100 (resources: energy = mass x40).','Research is paid with: %s'),
'RSR_TiersEnabled':('RM: tier research','enabled = T2/T3 must be researched (ACU engineering upgrades are locked until the tier is unlocked). disabled = vanilla tech progression.','Tier research: %s'),
'RSR_UnitsEnabled':('RM: unit research','enabled = units from other mods are researched one by one. disabled = all mod units are available at once.','Mod unit research: %s'),
'RSR_CostMult':('RM: price multiplier','Multiplies the price of all research (tiers, units, upgrades) in the chosen economy; multiplies with the tier, upgrade and unit price multipliers. Base at x1: T2 = 10,000 RP (resources: 10,000 mass + 400,000 energy), T3 = 30,000 RP (30,000 mass + 1,200,000 energy), regular upgrade = 237-771 RP (675-2200 mass), unit = its mass in RP, min 100 (energy = mass x40).','All research prices are multiplied by x%s'),
'RSR_TierCost':('RM: tier price','Extra multiplier of the T2/T3 tech tier research price (both economies). Multiplies with the general price multiplier. Base at x1: T2 = 10,000 RP (resources: 10,000 mass + 400,000 energy), T3 = 30,000 RP (30,000 mass + 1,200,000 energy). Example: general x10 and x10 here = T2 for 1,000,000 RP.','Tier research price is multiplied by x%s'),
'RSR_TierTime':('RM: tier time','Multiplier of the T2/T3 research time (tiers are never sped up by build power). Base at x1: T2 = 1200 s (20 minutes), T3 = 1800 s (30 minutes).','Tier research time is multiplied by x%s'),
'RSR_BuffCost':('RM: upgrade price','Upgrade price multiplier (land, air, navy, buildings, ACU, economy, special). Tiers and units are not affected. Multiplies with the general price multiplier. Level 1 base at x1: regular upgrade = 237-771 RP (resources: 675-2200 mass only), veterancy and discounts = 3,625 RP (10,000 mass). Each next level costs 10% more than the previous one (veterancy 25%, discounts 50%).','Upgrade price is multiplied by x%s'),
'RSR_BuffPower':('RM: upgrade power','Multiplier of upgrade effect power (damage, range, HP, regen, rate of fire, speed, build power, shields, economy, discounts). Base at x1: +10% per level (speed +5%, regen +5%, vision +8%, shield radius +5%, price discount -5%). Veterancy does not scale: its step is a whole level.','Upgrade effect power is multiplied by x%s'),
'RSR_RpUnitMult':('RM: unit price','Unit research price = its mass cost x multiplier (min 100 points). Base at x1: a unit costs as many RP as its mass (a 200-mass tank = 200 RP; resources: energy only = mass x40, the same 200 mass = 8,000 energy), time 60 s (sped up by build power).','Unit research costs x%s of its mass'),
'RSR_RpIncomePct':('RM: RP from mass income','Percentage of mass income (reclaim included) converted into research points every second. Values above 100% give more points than the army mass income.','%s percent of mass income becomes research points'),
'RSR_RpKillPct':('RM: RP from kills','Percentage of the mass of units destroyed by your army (allies not counted) added to research points.','%s percent of destroyed unit mass becomes research points'),
'RSR_BpCap':('RM: build power speed-up cap','Maximum research speed-up from the total army build power (upgrades and units; tiers are never sped up).','Build power speeds up research up to x%s'),
'RSR_LandAttack':('RM: upgrade "land attack"','Land forces attack (damage, range, projectile speed).'+DIS,None),
'RSR_LandDefense':('RM: upgrade "land defense"','Land forces defense (health and regeneration).'+DIS,None),
'RSR_LandMobility':('RM: upgrade "land mobility"','Land forces mobility (rate of fire and speed).'+DIS,None),
'RSR_AirAttack':('RM: upgrade "air attack"','Air force attack (damage and range).'+DIS,None),
'RSR_AirDefense':('RM: upgrade "air defense"','Air force defense (health and regeneration).'+DIS,None),
'RSR_AirMobility':('RM: upgrade "air mobility"','Air force mobility (rate of fire and speed).'+DIS,None),
'RSR_NavyAttack':('RM: upgrade "naval attack"','Navy attack (damage and range).'+DIS,None),
'RSR_NavyDefense':('RM: upgrade "naval defense"','Navy defense (health and regeneration).'+DIS,None),
'RSR_NavyMobility':('RM: upgrade "naval mobility"','Navy mobility (rate of fire and speed).'+DIS,None),
'RSR_Veterancy':('RM: upgrade "veterancy"','Buying veterancy levels for all domains (land, air, navy).'+DIS,None),
'RSR_Base':('RM: upgrades "buildings and defense"','All upgrades of the BUILDINGS section (damage, rate of fire, range, armor, building veterancy).'+DISP,None),
'RSR_ACU':('RM: upgrades "commander (ACU)"','All upgrades of the COMMANDER section (damage, rate of fire, range, armor, speed, build power, veterancy).'+DISP,None),
'RSR_ECON':('RM: upgrades "economy"','All upgrades of the ECO section (mass extraction, energy generation, extractor yield, build power of all units).'+DISP,None),
'RSR_INTEL':('RM: upgrades "intel and sensors"','All upgrades of the INTEL section (optics and radars).'+DISP,None),
'RSR_SPEC':('RM: upgrades "special"','All upgrades of the SPECIAL section (shields: strength/regen/radius; unit and building price discounts).'+DISP,None),
'RSR_Ability':('RM: section "abilities" (passive)','The whole ABILITIES section: veteran auras, vampirism, rebirth, crits and other passives.'+DISS,None),
'RSR_Support':('RM: section "command support" (active)','The whole SUPPORT section: strikes, summons, recon and troop support on cooldowns (usable only on visible ground).'+DISS,None),
}
out={}
for x in o:
    k=x['key']; m=re.match(r'RSR_P([WC])_',k)
    if m:
        d,n=re.match(r'RM: (?:сила|цена) — (.*?): (.*)$',x['label']).groups()
        nm=f'{DOM[d]}: {NAM[n]}'
        if m.group(1)=='W':
            b=x['help'].split('База при x1: ',1)[1]
            out[k]={'label':f'RM: power — {nm}','help':f'Personal power multiplier of THIS upgrade only (total = global "upgrade power" × this value). Base at x1: {BASE[b]}','value_help':f'Effect power of "{nm}" is multiplied by x%s'}
        else:
            a,b=re.search(r'(\d+) РП \(ресурсы: (\d+) только массы\)',x['help']).groups()
            out[k]={'label':f'RM: price — {nm}','help':f'Personal level price multiplier of THIS upgrade only (multiplies with the general price multipliers). Level 1 base at x1: {a} RP (resources: {b} mass only).','value_help':f'Price of "{nm}" is multiplied by x%s'}
    else:
        l,h,vh=FIX[k]; e={'label':l,'help':h}
        if vh: e['value_help']=vh
        out[k]=e
json.dump(out,open(sys.argv[1],'w'),ensure_ascii=False,indent=1)
print(len(out))
