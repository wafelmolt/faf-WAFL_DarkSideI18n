import json,sys,os,re
sys.path.insert(0,'/tmp/work'); import misc
OUT='/tmp/build/WAFL_DarkSideI18n/lua/i18n'
def q(s):
    return '"'+s.replace('\\','\\\\').replace('"','\\"').replace('\n','\\n')+'"'
def key(k):
    return k if re.match(r'^[A-Za-z_][A-Za-z0-9_]*$',k) else '['+q(k)+']'
def write(lang,name,body,comment):
    os.makedirs(f'{OUT}/{lang}',exist_ok=True)
    with open(f'{OUT}/{lang}/{name}.lua','w',encoding='utf-8') as f:
        f.write(f'-- DarkSide\'s Collection i18n - {comment} ({lang})\n-- Fichier de données : T = table de traduction.\n\n'+body)
def flat(d):
    return 'T = {\n'+''.join(f'    {key(k)} = {q(v)},\n' for k,v in d.items())+'}\n'
def tsv(*fs):
    d={}
    for f in fs:
        for l in open(f,encoding='utf-8'):
            l=l.rstrip('\n')
            if l: k,v=l.split('\t',1); d[k]=v
    return d
import glob
write('fr','researchmode',flat(tsv(*sorted(glob.glob('/tmp/work/rm_fr_*.tsv')))),'Research Mode, modules/loc.lua')
write('en','researchmode',flat(tsv('/tmp/work/rm_en.tsv')),'Research Mode, modules/loc.lua (entrées restées en russe)')
write('fr','suv',flat(tsv('/tmp/work/suv_fr.tsv')),'Supreme Unit Viewer, modules/loc.lua')
for lang in ('fr','en'):
    opts=json.load(open(f'/tmp/work/rmopts_{lang}.json')); opts.update(misc.DLAI[lang])
    body='T = {\n'
    for k,e in opts.items():
        body+=f'    {key(k)} = {{\n'+''.join(f'        {f} = {q(e[f])},\n' for f in ('label','help','value_help') if f in e)+'    },\n'
    body+='}\n'
    write(lang,'lobby',body,'options du lobby (Research Mode, DarkLegacyAI), par clé d\'option')
    write(lang,'moddesc',flat(misc.MODDESC[lang]),'descriptions des mods, par nom de mod')
    write(lang,'misc',flat({'hotkey_areareclaim':misc.HOTKEY[lang]}),'textes divers')
bp=json.load(open('/tmp/work/bp_tr.json'))
PAT={'fr':[('^Щит: (%d+) HP, реген%. (%d+)/с$','Bouclier : %1 PV, régén. %2/s'),
 ('^Усиленный щит Mk(%d+)$','Bouclier renforcé Mk%1'),('^Поле регенерации Mk(%d+)$','Champ de régénération Mk%1'),
 ('^Броневой каркас Mk(%d+)$','Châssis blindé Mk%1'),('^Регенерация %+(%d+) HP/с %(итог %+(%d+)%)$','Régénération +%1 PV/s (total +%2)'),
 ('^Макс%. ХП %+(%d+)%% %(итог %+(%d+)%%%)$','PV max +%1 %% (total +%2 %%)')],
 'en':[('^Щит: (%d+) HP, реген%. (%d+)/с$','Shield: %1 HP, regen %2/s'),
 ('^Усиленный щит Mk(%d+)$','Reinforced shield Mk%1'),('^Поле регенерации Mk(%d+)$','Regeneration field Mk%1'),
 ('^Броневой каркас Mk(%d+)$','Armored frame Mk%1'),('^Регенерация %+(%d+) HP/с %(итог %+(%d+)%)$','Regeneration +%1 HP/s (total +%2)'),
 ('^Макс%. ХП %+(%d+)%% %(итог %+(%d+)%%%)$','Max HP +%1%% (total +%2%%)')]}
for lang in ('fr','en'):
    body='-- exact : texte russe exact -> traduction (après un éventuel <LOC clé>)\n'+flat(bp[lang]).replace('T = {','T = {}\nT.exact = {',1)
    body+='\n-- patterns : familles générées (numéros variables), motifs Lua appliqués dans l\'ordre\nT.patterns = {\n'+''.join(f'    {{ {q(a)}, {q(b)} }},\n' for a,b in PAT[lang])+'}\n'
    write(lang,'blueprints',body,'textes des plans d\'unités (DarkLegacy, DarkLegacy Units, GW, LegacyACU, Strategic Escalation)')
print('ok')
