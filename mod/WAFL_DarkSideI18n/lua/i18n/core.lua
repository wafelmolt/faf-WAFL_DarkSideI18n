-- =====================================================================
-- DarkSide's Collection i18n - noyau
--
-- Langue : celle du client (__language). 'fr' -> fichiers fr/, 'ru' ->
-- rien n'est changé (les mods d'origine sont déjà en russe), toute
-- autre langue -> fichiers en/. Pour ajouter une langue : créer le
-- dossier lua/i18n/<code>/ avec les mêmes fichiers et l'ajouter à
-- SUPPORTED. Un fichier absent = textes d'origine.
-- =====================================================================

local ROOT = '/mods/wafl_darksidei18n/lua/i18n/'
local SUPPORTED = { fr = true, en = true }

function GetLang()
    local l = 'en'
    pcall(function()
        if type(__language) == 'string' and __language ~= '' then
            l = string.lower(string.sub(__language, 1, 2))
        end
    end)
    if l == 'ru' then return nil end
    if l == 'us' then return 'en' end
    if SUPPORTED[l] then return l end
    return 'en'
end

local cache = {}

-- Data(name) -> table T de lua/i18n/<langue>/<name>.lua, ou nil
function Data(name)
    local lang = GetLang()
    if lang == nil then return nil end
    local k = lang .. '/' .. name
    if cache[k] == nil then
        cache[k] = false
        local path = ROOT .. k .. '.lua'
        local ok, res = pcall(function()
            if not DiskGetFileInfo(path) then return nil end
            return import(path).T
        end)
        if ok and type(res) == 'table' then
            cache[k] = res
        elseif not ok then
            WARN("DarkSide i18n: lecture de " .. path .. " impossible : " .. tostring(res))
        end
    end
    return cache[k] or nil
end

function Text(name, key)
    local d = Data(name)
    if d then return d[key] end
    return nil
end

-- ---------------------------------------------------------------------
-- Remplace %s dans l'ordre, exactement comme TF..TF4 des mods d'origine
-- (une seule valeur renvoyée).
-- ---------------------------------------------------------------------
function Fill(v, a, b, c, d, n)
    if n >= 1 then v = string.gsub(v, '%%s', tostring(a), 1) end
    if n >= 2 then v = string.gsub(v, '%%s', tostring(b), 1) end
    if n >= 3 then v = string.gsub(v, '%%s', tostring(c), 1) end
    if n >= 4 then v = string.gsub(v, '%%s', tostring(d), 1) end
    return v
end

-- ---------------------------------------------------------------------
-- Lobby : traduit sur place les options des autres mods (mêmes tables
-- que celles que le lobby affiche, grâce au cache d'import) et les
-- descriptions des mods.
-- ---------------------------------------------------------------------
function TranslateLobby()
    local opts = Data('lobby')
    local descs = Data('moddesc')
    if opts == nil and descs == nil then return end
    local mods = import('/lua/mods.lua').AllMods()
    local nOpt, nDesc = 0, 0
    for _, m in pairs(mods) do
        if type(m) == 'table' and type(m.location) == 'string'
           and string.lower(m.location) ~= '/mods/wafl_darksidei18n' then
            if descs and m.name and descs[m.name] then
                m.description = descs[m.name]
                nDesc = nDesc + 1
            end
            if opts then
                local f = m.location .. '/lua/AI/LobbyOptions/lobbyoptions.lua'
                pcall(function()
                    if not DiskGetFileInfo(f) then return end
                    local list = import(f).AIOpts
                    if type(list) ~= 'table' then return end
                    for _, o in pairs(list) do
                        local t = type(o) == 'table' and o.key and opts[o.key]
                        if t then
                            if t.label then o.label = t.label end
                            if t.help then o.help = t.help end
                            if t.value_help then o.value_help = t.value_help end
                            nOpt = nOpt + 1
                        end
                    end
                end)
            end
        end
    end
    LOG("DarkSide i18n v1 (" .. tostring(GetLang()) .. ") : " .. nOpt
        .. " options de lobby et " .. nDesc .. " descriptions de mods traduites")
end
