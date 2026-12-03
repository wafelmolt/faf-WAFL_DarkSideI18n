-- =====================================================================
-- DarkSide's Collection i18n - plans d'unités (côté interface seulement)
--
-- Traduit les textes affichés des plans de l'état UI (__blueprints de
-- l'interface) : Description, General.UnitName, Interface.HelpText,
-- noms des améliorations et des emplacements. Les plans de la
-- simulation ne sont pas touchés (Research Mode y lit les noms
-- d'améliorations russes, p. ex. « Снять »).
-- =====================================================================

local function HasCyr(s)
    return type(s) == 'string' and string.find(s, '[\208\209]') ~= nil
end

function Tr(s, D)
    if not HasCyr(s) then return s end
    local tag, body = '', s
    local a, b = string.find(s, '^<LOC [^>]*>')
    if a then
        tag = string.sub(s, 1, b)
        body = string.sub(s, b + 1)
    end
    local t = D.exact and D.exact[body]
    if not t and D.patterns then
        for i = 1, table.getn(D.patterns) do
            local p = D.patterns[i]
            local r, n = string.gsub(body, p[1], p[2])
            if n > 0 then t = r break end
        end
    end
    if t then return tag .. t end
    return s
end

function TranslateAll(bps)
    local D = import('/mods/wafl_darksidei18n/lua/i18n/core.lua').Data('blueprints')
    if D == nil or type(bps) ~= 'table' then return 0 end
    local n = 0
    local function fix(tbl, field)
        if type(tbl) == 'table' then
            local v = tbl[field]
            if HasCyr(v) then
                local t = Tr(v, D)
                if t ~= v then tbl[field] = t n = n + 1 end
            end
        end
    end
    local units = bps.Unit or bps
    for _, bp in pairs(units) do
        if type(bp) == 'table' then
            fix(bp, 'Description')
            fix(bp.General, 'UnitName')
            fix(bp.Interface, 'HelpText')
            if type(bp.Enhancements) == 'table' then
                for k, e in pairs(bp.Enhancements) do
                    if type(e) == 'table' then
                        if k == 'Slots' then
                            for _, s in pairs(e) do fix(s, 'name') end
                        else
                            fix(e, 'Name')
                        end
                    end
                end
            end
        end
    end
    return n
end
