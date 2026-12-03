-- DarkSide's Collection i18n : libellé F1 du raccourci de récupération de zone.
do
    local _InitHotkey = InitHotkey
    if _InitHotkey then
        function InitHotkey()
            _InitHotkey()
            pcall(function()
                local txt = import('/mods/wafl_darksidei18n/lua/i18n/core.lua').Text('misc', 'hotkey_areareclaim')
                if txt then
                    import('/lua/keymap/keydescriptions.lua').keyDescriptions['dl_areareclaim'] = txt
                end
            end)
        end
    end
end
