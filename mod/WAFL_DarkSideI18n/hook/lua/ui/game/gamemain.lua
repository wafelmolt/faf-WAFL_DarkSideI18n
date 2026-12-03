-- DarkSide's Collection i18n : traduit les plans d'unités de l'interface
-- avant la création de l'UI (aucun effet sur la simulation).
do
    local _CreateUI = CreateUI
    function CreateUI(a, b, c, d)
        local ok, res = pcall(function()
            return import('/mods/wafl_darksidei18n/lua/i18n/blueprints.lua').TranslateAll(__blueprints)
        end)
        if ok then
            LOG("DarkSide i18n: " .. tostring(res) .. " textes de plans traduits")
        else
            WARN("DarkSide i18n: traduction des plans impossible : " .. tostring(res))
        end
        return _CreateUI(a, b, c, d)
    end
end
