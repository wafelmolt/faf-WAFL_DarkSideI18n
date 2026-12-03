#!/usr/bin/env python3
"""Exporte les tables de traduction du mod en TSV (une ligne par texte) :
fichier<TAB>clé<TAB>texte. Pour blueprints.lua, la clé est le texte russe d'origine
(section exact) ou le motif Lua (section patterns). Sert de document de relecture et
de source pour d'autres outils (ex. LLM Commander).
Usage : python3 tools/exporter.py [dossier de sortie]   (défaut : dist/traductions)"""
import os, sys
from lupa import lua51

ICI = os.path.dirname(os.path.abspath(__file__))
MOD = os.path.join(ICI, '..', 'mod', 'WAFL_DarkSideI18n', 'lua', 'i18n')
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ICI, '..', 'dist', 'traductions')
L = lua51.LuaRuntime(unpack_returned_tuples=True)
load_T = L.eval('''function(s, n)
  local f = assert(loadstring(s, n)); local env = {}; setfenv(f, env); f(); return env.T end''')
esc = lambda s: str(s).replace('\\', '\\\\').replace('\t', '\\t').replace('\n', '\\n')

def plat(t, pre=''):
    # patterns = liste de paires { motif russe, remplacement } : clé = le motif
    if pre == 'patterns/':
        for _, p in sorted(t.items()):
            yield f'patterns/{p[1]}', p[2]
        return
    for k, v in t.items():
        k = f'{pre}{k}'
        if lua51.lua_type(v) == 'table': yield from plat(v, k + '/')
        else: yield k, v

os.makedirs(OUT, exist_ok=True)
for lg in sorted(os.listdir(MOD)):
    d = os.path.join(MOD, lg)
    if not os.path.isdir(d): continue
    lignes = []
    for f in sorted(os.listdir(d)):
        T = load_T(open(os.path.join(d, f), encoding='utf-8').read(), f)
        lignes += [(f[:-4], k, v) for k, v in plat(T)]
    lignes.sort(key=lambda x: (x[0], x[1]))
    with open(os.path.join(OUT, f'{lg}.tsv'), 'w', encoding='utf-8') as o:
        o.write('fichier\tcle\ttexte\n')
        for l in lignes: o.write('\t'.join(esc(x) for x in l) + '\n')
    print(f'{lg}.tsv : {len(lignes)} textes')
