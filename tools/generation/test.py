import os,json,re,glob
from lupa import lua51
B='/tmp/build/WAFL_DarkSideI18n'; A='/tmp/allmods'
MAP={'/mods/wafl_darksidei18n':B,'/mods/researchmode':A+'/researchmode','/mods/supremeunitviewer':A+'/SupremeUnitViewer','/mods/darklegacyai':A+'/DarkLegacyAI','/mods/darklegacy':A+'/DarkLegacy'}
HOOK={'/mods/researchmode/modules/loc.lua':B+'/hook/mods/researchmode/modules/loc.lua','/mods/supremeunitviewer/modules/loc.lua':B+'/hook/mods/SupremeUnitViewer/modules/loc.lua'}
def real(p):
    p=p.lower()
    for k,v in MAP.items():
        if p.startswith(k+'/'):
            rest=p[len(k)+1:]
            # case-insensitive resolve
            cur=v
            for part in rest.split('/'):
                c=[x for x in os.listdir(cur) if x.lower()==part]
                if not c: return None
                cur=os.path.join(cur,c[0])
            return cur
    return None
def run(lang):
    L=lua51.LuaRuntime(unpack_returned_tuples=True)
    g=L.globals()
    g.__language=lang
    g.LOG=lambda *a: print('LOG',*a); g.WARN=lambda *a: print('WARN',*a)
    g.DiskGetFileInfo=lambda p: real(p) is not None
    g.py_read=lambda p: open(real(p),encoding='utf-8').read()
    g.py_hook=lambda p: (open(HOOK[p.lower()],encoding='utf-8').read() if p.lower() in HOOK else None)
    L.execute('''
    __mods = {}
    MODS = { {name="Research Mode", location="/mods/researchmode", description="ru"},
             {name="DarkLegacyAI", location="/mods/DarkLegacyAI", description="ru"},
             {name="[WAFL] DarkSide's Collection i18n", location="/mods/WAFL_DarkSideI18n"} }
    function import(p)
      local k = string.lower(p)
      if k == '/lua/mods.lua' then return { AllMods = function() return MODS end } end
      if __mods[k] then return __mods[k] end
      local env = setmetatable({}, {__index=_G})
      __mods[k] = env
      local f = assert(loadstring(py_read(p), p)); setfenv(f, env); f()
      local h = py_hook(p)
      if h then local g = assert(loadstring(h, 'hook:'..p)); setfenv(g, env); g() end
      return env
    end''')
    return L
for lang in ('fr','us','ru'):
    print('=====',lang)
    L=run(lang)
    L.execute('''
      local lo = import('/mods/WAFL_DarkSideI18n/lua/AI/LobbyOptions/lobbyoptions.lua')
      local rm = import('/mods/researchmode/lua/AI/LobbyOptions/lobbyoptions.lua').AIOpts
      for i=1,table.getn(rm) do local o=rm[i] if o.key=='RSR_RpIncomePct' or o.key=='RSR_Economy' or o.key=='RSR_PC_land_dmg' then print(o.key,'|',o.label,'|',string.sub(o.value_help,1,80)) end end
      local dl = import('/mods/DarkLegacyAI/lua/AI/LobbyOptions/lobbyoptions.lua').AIOpts
      for i=1,table.getn(dl) do if dl[i].key=='DLAIMiniExps' then print(dl[i].label) end end
      print('desc RM:', string.sub(MODS[1].description,1,60))
      local loc = import('/mods/researchmode/modules/loc.lua')
      print(loc.T('panel_title'), loc.TF('hk_buy',3), loc.TF2('tt_buff_level_q',4,2), loc.T('res_sup_nuke_desc'), loc.TF('ltt_r2', 60), loc.T('nonexistent_key'))
      local s = import('/mods/SupremeUnitViewer/modules/loc.lua')
      print(s.T('search_label'), s.TF2('page_of',1,9))
    ''')
    # count remaining cyr in RM T for all keys
    L.execute('''
      local loc = import('/mods/researchmode/modules/loc.lua'); RM_LOC = loc
    ''')
print('===== blueprints')
src=json.load(open('/tmp/work/bp_src.json'))
extra=['Щит: 99999 HP, реген. 7/с','Усиленный щит Mk2','Поле регенерации Mk3','Регенерация +50 HP/с (итог +100)','Макс. ХП +15% (итог +32%)','Броневой каркас Mk1','<LOC urb2316_name>Химера']
for lang in ('fr','us'):
    L=run(lang); g=L.globals()
    tr=L.eval("import('/mods/WAFL_DarkSideI18n/lua/i18n/blueprints.lua')")
    D=L.eval("import('/mods/WAFL_DarkSideI18n/lua/i18n/core.lua').Data('blueprints')")
    bad=[s for s in src+extra if re.search('[Ѐ-ӿ]',tr.Tr(s,D))]
    print(lang,'non traduits:',bad)
    for s in extra: print('  ',s,'->',tr.Tr(s,D))
    # TranslateAll on fake bps
    bps=L.eval('''{ ['uel0101']={Description='осадный тяжёлый бот', General={UnitName='<LOC x>Химера'}, Enhancements={Slots={SHD={name='Щит'}}, A={Name='Усиленный щит Mk1'}, R={Name='Remove'}}}, ['/x.bp']={} }''')
    print('  n=',tr.TranslateAll(bps), bps['uel0101'].Description, bps['uel0101'].General.UnitName, bps['uel0101'].Enhancements.Slots.SHD.name, bps['uel0101'].Enhancements.A.Name)
print('===== syntaxe')
L=lua51.LuaRuntime()
for f in glob.glob(B+'/**/*.lua',recursive=True):
    r=L.eval('function(s,n) local f,e=loadstring(s,n) return e end')(open(f,encoding='utf-8').read(),f)
    if r: print('ERR',f,r)
print('fin')
