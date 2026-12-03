-- DarkSide's Collection i18n : hook de /mods/SupremeUnitViewer/modules/loc.lua.
-- Remplace T, TF..TF4 : la traduction est cherchée d'abord, sinon le
-- texte d'origine (fonctions d'origine conservées).
do
    local okI, I = pcall(import, '/mods/wafl_darksidei18n/lua/i18n/core.lua')
    local D = nil
    if okI then D = I.Data('suv') end
    if D then
        local Fill = I.Fill
        local _T, _TF, _TF2, _TF3, _TF4 = T, TF, TF2, TF3, TF4
        function T(key)
            local v = D[key]
            if v then return v end
            return _T(key)
        end
        function TF(key, a)
            local v = D[key]
            if v then return Fill(v, a, nil, nil, nil, 1) end
            return _TF(key, a)
        end
        function TF2(key, a, b)
            local v = D[key]
            if v then return Fill(v, a, b, nil, nil, 2) end
            return _TF2(key, a, b)
        end
        if _TF3 then
            function TF3(key, a, b, c)
                local v = D[key]
                if v then return Fill(v, a, b, c, nil, 3) end
                return _TF3(key, a, b, c)
            end
        end
        if _TF4 then
            function TF4(key, a, b, c, d)
                local v = D[key]
                if v then return Fill(v, a, b, c, d, 4) end
                return _TF4(key, a, b, c, d)
            end
        end
        LOG("DarkSide i18n: SupremeUnitViewer traduit (" .. tostring(I.GetLang()) .. ")")
    end
end
