name = "[WAFL] DarkSide's Collection i18n"
version = 5
uid = "225ee512-1e6a-wafl-4aae-bc5559adv5"
copyright = ""
description = [[Traduit en français (client FR) ou en anglais (autres langues) les textes restés en russe des mods de DarkSide : Research Mode (panneau et options du lobby), DarkLegacyAI (option du lobby), descriptions d'unités et d'améliorations de DarkLegacy, DarkLegacy Units, GW, LegacyACU et Strategic Escalation, Supreme Unit Viewer, descriptions des mods. Mod d'interface : ne touche pas à la simulation, les mods d'origine ne sont pas modifiés.
Translates the Russian-only texts of DarkSide's mods into French (FR client) or English (any other language). UI-only: no simulation change, original mods untouched.]]
author = "Wafèlmolt"
url = ""
selectable = true
enabled = true
exclusive = false
ui_only = true
requires = { }
requiresNames = { }
conflicts = { }

-- ORDRE DE CHARGEMENT WAFL (genere par WAFL_Pack/tools/wafl_order.py, ne pas editer a la main).
-- FAF 3841 ordonne les mods sans contrainte selon ce qui est installe sur chaque PC
-- (desync au beat 0). Chaque mod WAFL se place apres tous les precedents de la
-- chaine, toutes versions confondues : uid = prefixe fixe .. 'v' .. version.
-- Publier une nouvelle version d'un mod n'oblige donc pas a republier les autres.
-- Seules des boucles et des concatenations sont possibles ici (pas de bibliotheque).
before = {}
after = { "75F56086-6E69-4F21-9E66-1F17E0AAE001" } -- Infinite Mass Extractors
do
    local nb, na = 0, 1
    local function After(prefix, maxv) for v = 1, maxv do na = na + 1; after[na] = prefix .. "v" .. v end end
    local function Before(prefix, maxv) for v = 1, maxv do nb = nb + 1; before[nb] = prefix .. "v" .. v end end
    After("6f2b7c31-9d4e-5a8f-b3c2-7e1d0f9a4", 300) -- DarkLegacyAI
    After("a5fc2685-f77a-wafl-47ef-a3540d9c", 300) -- Lobby Limits Patch
    After("1b651941-43a8-wafl-ba28-8fd05fa86", 300) -- Evolving Unit Cap
    After("b5f55c03-b3d0-wafl-a98d-b93d386d4", 300) -- EvolvingCap DLAI Compat
    After("5b7d42a6-5719-wafl-40f7-9ec1e5de", 300) -- Supply Network
    After("df5e623b-21be-wafl-4795-8a343f79", 300) -- SupplyNetwork DLAI Compat
    After("ea3632b8-ebab-wafl-42a1-a288ac51", 300) -- Station de recherche
    After("3116d451-dba1-wafl-4a5e-9d7c2b41rpp", 300) -- ResearchMode Pacing Patch
    After("3ccdfdfd-7dba-wafl-4c11-b3b1f822", 300) -- DarkLegacyAI Coop Patch
    After("7c3e9a15-62f0-wafl-b4d8-2e61c9f0a7", 300) -- Perf
    After("L4c1AcU-fG8T6jW-m8DBe9b-LegacyACU0", 300) -- LegacyACU
    After("v54uFUp-fG8T6jW-m8DBe9b-TH1boFU11", 600) -- DarkLegacy
end
