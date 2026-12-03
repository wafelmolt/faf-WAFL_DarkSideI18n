-- DarkSide's Collection i18n : aucune option propre. Le lobby importe ce
-- fichier comme celui de chaque mod installé ; on en profite pour traduire
-- les options des autres mods de DarkSide (Research Mode, DarkLegacyAI).
AIOpts = {}

pcall(function()
    import('/mods/wafl_darksidei18n/lua/i18n/core.lua').TranslateLobby()
end)
