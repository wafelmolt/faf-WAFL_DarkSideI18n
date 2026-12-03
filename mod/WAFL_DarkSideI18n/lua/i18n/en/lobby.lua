-- DarkSide's Collection i18n - options du lobby (Research Mode, DarkLegacyAI), par clé d'option (en)
-- Fichier de données : T = table de traduction.

T = {
    RSR_Economy = {
        label = "RM: economy",
        help = "rp = research points from income and kills. resources = mass + energy are drained from storage while the research runs; the kill bank (a share of destroyed mass) is spent first and also covers energy. Base prices without multipliers: T2 = 10,000 RP (resources: 10,000 mass + 400,000 energy), T3 = 30,000 RP (30,000 mass + 1,200,000 energy), regular upgrade = 237-771 RP (675-2200 mass), veterancy and discounts = 3,625 RP (10,000 mass), unit = its mass in RP, min 100 (resources: energy = mass x40).",
        value_help = "Research is paid with: %s",
    },
    RSR_TiersEnabled = {
        label = "RM: tier research",
        help = "enabled = T2/T3 must be researched (ACU engineering upgrades are locked until the tier is unlocked). disabled = vanilla tech progression.",
        value_help = "Tier research: %s",
    },
    RSR_UnitsEnabled = {
        label = "RM: unit research",
        help = "enabled = units from other mods are researched one by one. disabled = all mod units are available at once.",
        value_help = "Mod unit research: %s",
    },
    RSR_CostMult = {
        label = "RM: price multiplier",
        help = "Multiplies the price of all research (tiers, units, upgrades) in the chosen economy; multiplies with the tier, upgrade and unit price multipliers. Base at x1: T2 = 10,000 RP (resources: 10,000 mass + 400,000 energy), T3 = 30,000 RP (30,000 mass + 1,200,000 energy), regular upgrade = 237-771 RP (675-2200 mass), unit = its mass in RP, min 100 (energy = mass x40).",
        value_help = "All research prices are multiplied by x%s",
    },
    RSR_TierCost = {
        label = "RM: tier price",
        help = "Extra multiplier of the T2/T3 tech tier research price (both economies). Multiplies with the general price multiplier. Base at x1: T2 = 10,000 RP (resources: 10,000 mass + 400,000 energy), T3 = 30,000 RP (30,000 mass + 1,200,000 energy). Example: general x10 and x10 here = T2 for 1,000,000 RP.",
        value_help = "Tier research price is multiplied by x%s",
    },
    RSR_TierTime = {
        label = "RM: tier time",
        help = "Multiplier of the T2/T3 research time (tiers are never sped up by build power). Base at x1: T2 = 1200 s (20 minutes), T3 = 1800 s (30 minutes).",
        value_help = "Tier research time is multiplied by x%s",
    },
    RSR_BuffCost = {
        label = "RM: upgrade price",
        help = "Upgrade price multiplier (land, air, navy, buildings, ACU, economy, special). Tiers and units are not affected. Multiplies with the general price multiplier. Level 1 base at x1: regular upgrade = 237-771 RP (resources: 675-2200 mass only), veterancy and discounts = 3,625 RP (10,000 mass). Each next level costs 10% more than the previous one (veterancy 25%, discounts 50%).",
        value_help = "Upgrade price is multiplied by x%s",
    },
    RSR_BuffPower = {
        label = "RM: upgrade power",
        help = "Multiplier of upgrade effect power (damage, range, HP, regen, rate of fire, speed, build power, shields, economy, discounts). Base at x1: +10% per level (speed +5%, regen +5%, vision +8%, shield radius +5%, price discount -5%). Veterancy does not scale: its step is a whole level.",
        value_help = "Upgrade effect power is multiplied by x%s",
    },
    RSR_RpUnitMult = {
        label = "RM: unit price",
        help = "Unit research price = its mass cost x multiplier (min 100 points). Base at x1: a unit costs as many RP as its mass (a 200-mass tank = 200 RP; resources: energy only = mass x40, the same 200 mass = 8,000 energy), time 60 s (sped up by build power).",
        value_help = "Unit research costs x%s of its mass",
    },
    RSR_RpIncomePct = {
        label = "RM: RP from mass income",
        help = "Percentage of mass income (reclaim included) converted into research points every second. Values above 100% give more points than the army mass income.",
        value_help = "%s percent of mass income becomes research points",
    },
    RSR_RpKillPct = {
        label = "RM: RP from kills",
        help = "Percentage of the mass of units destroyed by your army (allies not counted) added to research points.",
        value_help = "%s percent of destroyed unit mass becomes research points",
    },
    RSR_BpCap = {
        label = "RM: build power speed-up cap",
        help = "Maximum research speed-up from the total army build power (upgrades and units; tiers are never sped up).",
        value_help = "Build power speeds up research up to x%s",
    },
    RSR_LandAttack = {
        label = "RM: upgrade \"land attack\"",
        help = "Land forces attack (damage, range, projectile speed). disabled = the research is unavailable in this match.",
    },
    RSR_LandDefense = {
        label = "RM: upgrade \"land defense\"",
        help = "Land forces defense (health and regeneration). disabled = the research is unavailable in this match.",
    },
    RSR_LandMobility = {
        label = "RM: upgrade \"land mobility\"",
        help = "Land forces mobility (rate of fire and speed). disabled = the research is unavailable in this match.",
    },
    RSR_AirAttack = {
        label = "RM: upgrade \"air attack\"",
        help = "Air force attack (damage and range). disabled = the research is unavailable in this match.",
    },
    RSR_AirDefense = {
        label = "RM: upgrade \"air defense\"",
        help = "Air force defense (health and regeneration). disabled = the research is unavailable in this match.",
    },
    RSR_AirMobility = {
        label = "RM: upgrade \"air mobility\"",
        help = "Air force mobility (rate of fire and speed). disabled = the research is unavailable in this match.",
    },
    RSR_NavyAttack = {
        label = "RM: upgrade \"naval attack\"",
        help = "Navy attack (damage and range). disabled = the research is unavailable in this match.",
    },
    RSR_NavyDefense = {
        label = "RM: upgrade \"naval defense\"",
        help = "Navy defense (health and regeneration). disabled = the research is unavailable in this match.",
    },
    RSR_NavyMobility = {
        label = "RM: upgrade \"naval mobility\"",
        help = "Navy mobility (rate of fire and speed). disabled = the research is unavailable in this match.",
    },
    RSR_Veterancy = {
        label = "RM: upgrade \"veterancy\"",
        help = "Buying veterancy levels for all domains (land, air, navy). disabled = the research is unavailable in this match.",
    },
    RSR_Base = {
        label = "RM: upgrades \"buildings and defense\"",
        help = "All upgrades of the BUILDINGS section (damage, rate of fire, range, armor, building veterancy). disabled = these researches are unavailable in this match.",
    },
    RSR_ACU = {
        label = "RM: upgrades \"commander (ACU)\"",
        help = "All upgrades of the COMMANDER section (damage, rate of fire, range, armor, speed, build power, veterancy). disabled = these researches are unavailable in this match.",
    },
    RSR_ECON = {
        label = "RM: upgrades \"economy\"",
        help = "All upgrades of the ECO section (mass extraction, energy generation, extractor yield, build power of all units). disabled = these researches are unavailable in this match.",
    },
    RSR_INTEL = {
        label = "RM: upgrades \"intel and sensors\"",
        help = "All upgrades of the INTEL section (optics and radars). disabled = these researches are unavailable in this match.",
    },
    RSR_SPEC = {
        label = "RM: upgrades \"special\"",
        help = "All upgrades of the SPECIAL section (shields: strength/regen/radius; unit and building price discounts). disabled = these researches are unavailable in this match.",
    },
    RSR_Ability = {
        label = "RM: section \"abilities\" (passive)",
        help = "The whole ABILITIES section: veteran auras, vampirism, rebirth, crits and other passives. disabled = the section is turned off in this match.",
    },
    RSR_Support = {
        label = "RM: section \"command support\" (active)",
        help = "The whole SUPPORT section: strikes, summons, recon and troop support on cooldowns (usable only on visible ground). disabled = the section is turned off in this match.",
    },
    RSR_PW_land_dmg = {
        label = "RM: power — Land: Attack",
        help = "Personal power multiplier of THIS upgrade only (total = global \"upgrade power\" × this value). Base at x1: +10% damage, range, projectile speed and lifetime per level.",
        value_help = "Effect power of \"Land: Attack\" is multiplied by x%s",
    },
    RSR_PC_land_dmg = {
        label = "RM: price — Land: Attack",
        help = "Personal level price multiplier of THIS upgrade only (multiplies with the general price multipliers). Level 1 base at x1: 631 RP (resources: 1800 mass only).",
        value_help = "Price of \"Land: Attack\" is multiplied by x%s",
    },
    RSR_PW_land_hp = {
        label = "RM: power — Land: Defense",
        help = "Personal power multiplier of THIS upgrade only (total = global \"upgrade power\" × this value). Base at x1: +10% health and a flat regen (T1=2..T4=30 HP/s) per level.",
        value_help = "Effect power of \"Land: Defense\" is multiplied by x%s",
    },
    RSR_PC_land_hp = {
        label = "RM: price — Land: Defense",
        help = "Personal level price multiplier of THIS upgrade only (multiplies with the general price multipliers). Level 1 base at x1: 596 RP (resources: 1700 mass only).",
        value_help = "Price of \"Land: Defense\" is multiplied by x%s",
    },
    RSR_PW_land_rof = {
        label = "RM: power — Land: Mobility",
        help = "Personal power multiplier of THIS upgrade only (total = global \"upgrade power\" × this value). Base at x1: +10% rate of fire and +5% speed per level.",
        value_help = "Effect power of \"Land: Mobility\" is multiplied by x%s",
    },
    RSR_PC_land_rof = {
        label = "RM: price — Land: Mobility",
        help = "Personal level price multiplier of THIS upgrade only (multiplies with the general price multipliers). Level 1 base at x1: 561 RP (resources: 1600 mass only).",
        value_help = "Price of \"Land: Mobility\" is multiplied by x%s",
    },
    RSR_PC_land_vet = {
        label = "RM: price — Land: Veterancy",
        help = "Personal level price multiplier of THIS upgrade only (multiplies with the general price multipliers). Level 1 base at x1: 3625 RP (resources: 10000 mass only).",
        value_help = "Price of \"Land: Veterancy\" is multiplied by x%s",
    },
    RSR_PW_air_dmg = {
        label = "RM: power — Air: Attack",
        help = "Personal power multiplier of THIS upgrade only (total = global \"upgrade power\" × this value). Base at x1: +10% damage and range per level.",
        value_help = "Effect power of \"Air: Attack\" is multiplied by x%s",
    },
    RSR_PC_air_dmg = {
        label = "RM: price — Air: Attack",
        help = "Personal level price multiplier of THIS upgrade only (multiplies with the general price multipliers). Level 1 base at x1: 701 RP (resources: 2000 mass only).",
        value_help = "Price of \"Air: Attack\" is multiplied by x%s",
    },
    RSR_PW_air_hp = {
        label = "RM: power — Air: Defense",
        help = "Personal power multiplier of THIS upgrade only (total = global \"upgrade power\" × this value). Base at x1: +10% health and a flat regen (T1=2..T4=30 HP/s) per level.",
        value_help = "Effect power of \"Air: Defense\" is multiplied by x%s",
    },
    RSR_PC_air_hp = {
        label = "RM: price — Air: Defense",
        help = "Personal level price multiplier of THIS upgrade only (multiplies with the general price multipliers). Level 1 base at x1: 631 RP (resources: 1800 mass only).",
        value_help = "Price of \"Air: Defense\" is multiplied by x%s",
    },
    RSR_PW_air_rof = {
        label = "RM: power — Air: Mobility",
        help = "Personal power multiplier of THIS upgrade only (total = global \"upgrade power\" × this value). Base at x1: +10% rate of fire and +5% speed per level.",
        value_help = "Effect power of \"Air: Mobility\" is multiplied by x%s",
    },
    RSR_PC_air_rof = {
        label = "RM: price — Air: Mobility",
        help = "Personal level price multiplier of THIS upgrade only (multiplies with the general price multipliers). Level 1 base at x1: 631 RP (resources: 1800 mass only).",
        value_help = "Price of \"Air: Mobility\" is multiplied by x%s",
    },
    RSR_PC_air_vet = {
        label = "RM: price — Air: Veterancy",
        help = "Personal level price multiplier of THIS upgrade only (multiplies with the general price multipliers). Level 1 base at x1: 3625 RP (resources: 10000 mass only).",
        value_help = "Price of \"Air: Veterancy\" is multiplied by x%s",
    },
    RSR_PW_navy_dmg = {
        label = "RM: power — Navy: Attack",
        help = "Personal power multiplier of THIS upgrade only (total = global \"upgrade power\" × this value). Base at x1: +10% damage and range per level.",
        value_help = "Effect power of \"Navy: Attack\" is multiplied by x%s",
    },
    RSR_PC_navy_dmg = {
        label = "RM: price — Navy: Attack",
        help = "Personal level price multiplier of THIS upgrade only (multiplies with the general price multipliers). Level 1 base at x1: 701 RP (resources: 2000 mass only).",
        value_help = "Price of \"Navy: Attack\" is multiplied by x%s",
    },
    RSR_PW_navy_hp = {
        label = "RM: power — Navy: Defense",
        help = "Personal power multiplier of THIS upgrade only (total = global \"upgrade power\" × this value). Base at x1: +10% health and a flat regen (T1=2..T4=30 HP/s) per level.",
        value_help = "Effect power of \"Navy: Defense\" is multiplied by x%s",
    },
    RSR_PC_navy_hp = {
        label = "RM: price — Navy: Defense",
        help = "Personal level price multiplier of THIS upgrade only (multiplies with the general price multipliers). Level 1 base at x1: 631 RP (resources: 1800 mass only).",
        value_help = "Price of \"Navy: Defense\" is multiplied by x%s",
    },
    RSR_PW_navy_rof = {
        label = "RM: power — Navy: Mobility",
        help = "Personal power multiplier of THIS upgrade only (total = global \"upgrade power\" × this value). Base at x1: +10% rate of fire and +5% speed per level.",
        value_help = "Effect power of \"Navy: Mobility\" is multiplied by x%s",
    },
    RSR_PC_navy_rof = {
        label = "RM: price — Navy: Mobility",
        help = "Personal level price multiplier of THIS upgrade only (multiplies with the general price multipliers). Level 1 base at x1: 596 RP (resources: 1700 mass only).",
        value_help = "Price of \"Navy: Mobility\" is multiplied by x%s",
    },
    RSR_PC_navy_vet = {
        label = "RM: price — Navy: Veterancy",
        help = "Personal level price multiplier of THIS upgrade only (multiplies with the general price multipliers). Level 1 base at x1: 3625 RP (resources: 10000 mass only).",
        value_help = "Price of \"Navy: Veterancy\" is multiplied by x%s",
    },
    RSR_PW_base_dmg = {
        label = "RM: power — Buildings: Damage",
        help = "Personal power multiplier of THIS upgrade only (total = global \"upgrade power\" × this value). Base at x1: +10% damage, projectile speed and lifetime per level.",
        value_help = "Effect power of \"Buildings: Damage\" is multiplied by x%s",
    },
    RSR_PC_base_dmg = {
        label = "RM: price — Buildings: Damage",
        help = "Personal level price multiplier of THIS upgrade only (multiplies with the general price multipliers). Level 1 base at x1: 351 RP (resources: 1000 mass only).",
        value_help = "Price of \"Buildings: Damage\" is multiplied by x%s",
    },
    RSR_PW_base_rof = {
        label = "RM: power — Buildings: Rate of fire",
        help = "Personal power multiplier of THIS upgrade only (total = global \"upgrade power\" × this value). Base at x1: +10% rate of fire per level.",
        value_help = "Effect power of \"Buildings: Rate of fire\" is multiplied by x%s",
    },
    RSR_PC_base_rof = {
        label = "RM: price — Buildings: Rate of fire",
        help = "Personal level price multiplier of THIS upgrade only (multiplies with the general price multipliers). Level 1 base at x1: 237 RP (resources: 675 mass only).",
        value_help = "Price of \"Buildings: Rate of fire\" is multiplied by x%s",
    },
    RSR_PW_base_rng = {
        label = "RM: power — Buildings: Range",
        help = "Personal power multiplier of THIS upgrade only (total = global \"upgrade power\" × this value). Base at x1: +10% range per level.",
        value_help = "Effect power of \"Buildings: Range\" is multiplied by x%s",
    },
    RSR_PC_base_rng = {
        label = "RM: price — Buildings: Range",
        help = "Personal level price multiplier of THIS upgrade only (multiplies with the general price multipliers). Level 1 base at x1: 351 RP (resources: 1000 mass only).",
        value_help = "Price of \"Buildings: Range\" is multiplied by x%s",
    },
    RSR_PW_base_hp = {
        label = "RM: power — Buildings: Armor",
        help = "Personal power multiplier of THIS upgrade only (total = global \"upgrade power\" × this value). Base at x1: +10% health and a flat regen per level.",
        value_help = "Effect power of \"Buildings: Armor\" is multiplied by x%s",
    },
    RSR_PC_base_hp = {
        label = "RM: price — Buildings: Armor",
        help = "Personal level price multiplier of THIS upgrade only (multiplies with the general price multipliers). Level 1 base at x1: 421 RP (resources: 1200 mass only).",
        value_help = "Price of \"Buildings: Armor\" is multiplied by x%s",
    },
    RSR_PC_base_vet = {
        label = "RM: price — Buildings: Veterancy",
        help = "Personal level price multiplier of THIS upgrade only (multiplies with the general price multipliers). Level 1 base at x1: 3625 RP (resources: 10000 mass only).",
        value_help = "Price of \"Buildings: Veterancy\" is multiplied by x%s",
    },
    RSR_PW_acu_dmg = {
        label = "RM: power — ACU: Damage",
        help = "Personal power multiplier of THIS upgrade only (total = global \"upgrade power\" × this value). Base at x1: +10% ACU damage per level.",
        value_help = "Effect power of \"ACU: Damage\" is multiplied by x%s",
    },
    RSR_PC_acu_dmg = {
        label = "RM: price — ACU: Damage",
        help = "Personal level price multiplier of THIS upgrade only (multiplies with the general price multipliers). Level 1 base at x1: 526 RP (resources: 1500 mass only).",
        value_help = "Price of \"ACU: Damage\" is multiplied by x%s",
    },
    RSR_PW_acu_rof = {
        label = "RM: power — ACU: Rate of fire",
        help = "Personal power multiplier of THIS upgrade only (total = global \"upgrade power\" × this value). Base at x1: +10% rate of fire per level.",
        value_help = "Effect power of \"ACU: Rate of fire\" is multiplied by x%s",
    },
    RSR_PC_acu_rof = {
        label = "RM: price — ACU: Rate of fire",
        help = "Personal level price multiplier of THIS upgrade only (multiplies with the general price multipliers). Level 1 base at x1: 491 RP (resources: 1400 mass only).",
        value_help = "Price of \"ACU: Rate of fire\" is multiplied by x%s",
    },
    RSR_PW_acu_rng = {
        label = "RM: power — ACU: Range",
        help = "Personal power multiplier of THIS upgrade only (total = global \"upgrade power\" × this value). Base at x1: +10% range per level.",
        value_help = "Effect power of \"ACU: Range\" is multiplied by x%s",
    },
    RSR_PC_acu_rng = {
        label = "RM: price — ACU: Range",
        help = "Personal level price multiplier of THIS upgrade only (multiplies with the general price multipliers). Level 1 base at x1: 421 RP (resources: 1200 mass only).",
        value_help = "Price of \"ACU: Range\" is multiplied by x%s",
    },
    RSR_PW_acu_hp = {
        label = "RM: power — ACU: Armor",
        help = "Personal power multiplier of THIS upgrade only (total = global \"upgrade power\" × this value). Base at x1: +10% health and a flat regen of 8 HP/s per level.",
        value_help = "Effect power of \"ACU: Armor\" is multiplied by x%s",
    },
    RSR_PC_acu_hp = {
        label = "RM: price — ACU: Armor",
        help = "Personal level price multiplier of THIS upgrade only (multiplies with the general price multipliers). Level 1 base at x1: 561 RP (resources: 1600 mass only).",
        value_help = "Price of \"ACU: Armor\" is multiplied by x%s",
    },
    RSR_PW_acu_spd = {
        label = "RM: power — ACU: Speed",
        help = "Personal power multiplier of THIS upgrade only (total = global \"upgrade power\" × this value). Base at x1: +5% speed per level.",
        value_help = "Effect power of \"ACU: Speed\" is multiplied by x%s",
    },
    RSR_PC_acu_spd = {
        label = "RM: price — ACU: Speed",
        help = "Personal level price multiplier of THIS upgrade only (multiplies with the general price multipliers). Level 1 base at x1: 316 RP (resources: 900 mass only).",
        value_help = "Price of \"ACU: Speed\" is multiplied by x%s",
    },
    RSR_PW_acu_bp = {
        label = "RM: power — ACU: Build power",
        help = "Personal power multiplier of THIS upgrade only (total = global \"upgrade power\" × this value). Base at x1: +10% build power per level.",
        value_help = "Effect power of \"ACU: Build power\" is multiplied by x%s",
    },
    RSR_PC_acu_bp = {
        label = "RM: price — ACU: Build power",
        help = "Personal level price multiplier of THIS upgrade only (multiplies with the general price multipliers). Level 1 base at x1: 456 RP (resources: 1300 mass only).",
        value_help = "Price of \"ACU: Build power\" is multiplied by x%s",
    },
    RSR_PC_acu_vet = {
        label = "RM: price — ACU: Veterancy",
        help = "Personal level price multiplier of THIS upgrade only (multiplies with the general price multipliers). Level 1 base at x1: 3625 RP (resources: 10000 mass only).",
        value_help = "Price of \"ACU: Veterancy\" is multiplied by x%s",
    },
    RSR_PW_econ_mass = {
        label = "RM: power — Economy: Mass extraction",
        help = "Personal power multiplier of THIS upgrade only (total = global \"upgrade power\" × this value). Base at x1: +20% mass extraction per level (percentage).",
        value_help = "Effect power of \"Economy: Mass extraction\" is multiplied by x%s",
    },
    RSR_PC_econ_mass = {
        label = "RM: price — Economy: Mass extraction",
        help = "Personal level price multiplier of THIS upgrade only (multiplies with the general price multipliers). Level 1 base at x1: 1402 RP (resources: 4000 mass only).",
        value_help = "Price of \"Economy: Mass extraction\" is multiplied by x%s",
    },
    RSR_PW_econ_energy = {
        label = "RM: power — Economy: Energy generation",
        help = "Personal power multiplier of THIS upgrade only (total = global \"upgrade power\" × this value). Base at x1: +10% energy generation per level.",
        value_help = "Effect power of \"Economy: Energy generation\" is multiplied by x%s",
    },
    RSR_PC_econ_energy = {
        label = "RM: price — Economy: Energy generation",
        help = "Personal level price multiplier of THIS upgrade only (multiplies with the general price multipliers). Level 1 base at x1: 526 RP (resources: 1500 mass only).",
        value_help = "Price of \"Economy: Energy generation\" is multiplied by x%s",
    },
    RSR_PW_econ_massrate = {
        label = "RM: power — Economy: Extractors (flat)",
        help = "Personal power multiplier of THIS upgrade only (total = global \"upgrade power\" × this value). Base at x1: +0.25 mass/s to each of your extractors per level.",
        value_help = "Effect power of \"Economy: Extractors (flat)\" is multiplied by x%s",
    },
    RSR_PC_econ_massrate = {
        label = "RM: price — Economy: Extractors (flat)",
        help = "Personal level price multiplier of THIS upgrade only (multiplies with the general price multipliers). Level 1 base at x1: 150 RP (resources: 300 mass only).",
        value_help = "Price of \"Economy: Extractors (flat)\" is multiplied by x%s",
    },
    RSR_PW_econ_bp = {
        label = "RM: power — Economy: Build power (all units)",
        help = "Personal power multiplier of THIS upgrade only (total = global \"upgrade power\" × this value). Base at x1: +10% build power of all units per level.",
        value_help = "Effect power of \"Economy: Build power (all units)\" is multiplied by x%s",
    },
    RSR_PC_econ_bp = {
        label = "RM: price — Economy: Build power (all units)",
        help = "Personal level price multiplier of THIS upgrade only (multiplies with the general price multipliers). Level 1 base at x1: 631 RP (resources: 1800 mass only).",
        value_help = "Price of \"Economy: Build power (all units)\" is multiplied by x%s",
    },
    RSR_PW_intel_optics = {
        label = "RM: power — Intel: Optics",
        help = "Personal power multiplier of THIS upgrade only (total = global \"upgrade power\" × this value). Base at x1: +8% vision radius per level.",
        value_help = "Effect power of \"Intel: Optics\" is multiplied by x%s",
    },
    RSR_PC_intel_optics = {
        label = "RM: price — Intel: Optics",
        help = "Personal level price multiplier of THIS upgrade only (multiplies with the general price multipliers). Level 1 base at x1: 561 RP (resources: 1600 mass only).",
        value_help = "Price of \"Intel: Optics\" is multiplied by x%s",
    },
    RSR_PW_intel_radar = {
        label = "RM: power — Intel: Radar network",
        help = "Personal power multiplier of THIS upgrade only (total = global \"upgrade power\" × this value). Base at x1: +10% radar radius per level.",
        value_help = "Effect power of \"Intel: Radar network\" is multiplied by x%s",
    },
    RSR_PC_intel_radar = {
        label = "RM: price — Intel: Radar network",
        help = "Personal level price multiplier of THIS upgrade only (multiplies with the general price multipliers). Level 1 base at x1: 631 RP (resources: 1800 mass only).",
        value_help = "Price of \"Intel: Radar network\" is multiplied by x%s",
    },
    RSR_PW_spec_shield = {
        label = "RM: power — Special: Shield strength",
        help = "Personal power multiplier of THIS upgrade only (total = global \"upgrade power\" × this value). Base at x1: +10% shield strength per level.",
        value_help = "Effect power of \"Special: Shield strength\" is multiplied by x%s",
    },
    RSR_PC_spec_shield = {
        label = "RM: price — Special: Shield strength",
        help = "Personal level price multiplier of THIS upgrade only (multiplies with the general price multipliers). Level 1 base at x1: 631 RP (resources: 1800 mass only).",
        value_help = "Price of \"Special: Shield strength\" is multiplied by x%s",
    },
    RSR_PW_spec_shield_regen = {
        label = "RM: power — Special: Shield regen",
        help = "Personal power multiplier of THIS upgrade only (total = global \"upgrade power\" × this value). Base at x1: +10% shield regeneration per level.",
        value_help = "Effect power of \"Special: Shield regen\" is multiplied by x%s",
    },
    RSR_PC_spec_shield_regen = {
        label = "RM: price — Special: Shield regen",
        help = "Personal level price multiplier of THIS upgrade only (multiplies with the general price multipliers). Level 1 base at x1: 526 RP (resources: 1500 mass only).",
        value_help = "Price of \"Special: Shield regen\" is multiplied by x%s",
    },
    RSR_PW_spec_shield_size = {
        label = "RM: power — Special: Shield radius",
        help = "Personal power multiplier of THIS upgrade only (total = global \"upgrade power\" × this value). Base at x1: +5% shield radius per level (max 20 levels).",
        value_help = "Effect power of \"Special: Shield radius\" is multiplied by x%s",
    },
    RSR_PC_spec_shield_size = {
        label = "RM: price — Special: Shield radius",
        help = "Personal level price multiplier of THIS upgrade only (multiplies with the general price multipliers). Level 1 base at x1: 771 RP (resources: 2200 mass only).",
        value_help = "Price of \"Special: Shield radius\" is multiplied by x%s",
    },
    RSR_PW_spec_unit_cost = {
        label = "RM: power — Special: Unit discount",
        help = "Personal power multiplier of THIS upgrade only (total = global \"upgrade power\" × this value). Base at x1: -5% unit cost per level (max 20 levels).",
        value_help = "Effect power of \"Special: Unit discount\" is multiplied by x%s",
    },
    RSR_PC_spec_unit_cost = {
        label = "RM: price — Special: Unit discount",
        help = "Personal level price multiplier of THIS upgrade only (multiplies with the general price multipliers). Level 1 base at x1: 3625 RP (resources: 10000 mass only).",
        value_help = "Price of \"Special: Unit discount\" is multiplied by x%s",
    },
    RSR_PW_spec_base_cost = {
        label = "RM: power — Special: Building discount",
        help = "Personal power multiplier of THIS upgrade only (total = global \"upgrade power\" × this value). Base at x1: -5% building cost per level (max 20 levels).",
        value_help = "Effect power of \"Special: Building discount\" is multiplied by x%s",
    },
    RSR_PC_spec_base_cost = {
        label = "RM: price — Special: Building discount",
        help = "Personal level price multiplier of THIS upgrade only (multiplies with the general price multipliers). Level 1 base at x1: 3625 RP (resources: 10000 mass only).",
        value_help = "Price of \"Special: Building discount\" is multiplied by x%s",
    },
    DLAIMiniExps = {
        label = "DLAI: AI mini-exps",
        help = "Building of mini-experimental units (Total Mayhem, Wyvern, 4D, FBP mini-exps and others, built by engineers). off = the AI never builds them. moderate = normal pace for every AI (starts after 45 seconds, checks every 15 seconds, parallel builds limited by team income 8/15/30/60 mass). auto (default) = pace by AI personality: usually aggressive (starts after 20 seconds, economic requirements twice as soft, +1 parallel build), moderate for easy. Mini-exps are still unlocked by research (Research Mode). Late game (T3 era): T3+ mini-exps get priority, parallel build limits are widened, the mini-exp mass threshold is raised; a losing mini-exp retreats while regular tanks cover it.",
        value_help = "AI mini-exp building (DarkLegacyAI): %s",
    },
}
