#!/usr/bin/env python3
"""Vérifie le mod hors jeu (Lua 5.1 via lupa) : syntaxe de chaque fichier .lua,
tables de traduction chargeables, mêmes clés en fr et en, aucun cyrillique restant
dans les traductions. À lancer après tools/xliff2lua.py.
Usage : python3 tools/verifier.py [dossier du mod]"""
import os, re, sys
from lupa import lua51

MOD = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(__file__), '..', 'mod', 'WAFL_DarkSideI18n')
CYR = re.compile('[\u0400-\u04FF]')
L = lua51.LuaRuntime(unpack_returned_tuples=True)
compile_ = L.eval('function(s, n) local f, e = loadstring(s, n) return e end')
load_T = L.eval('''function(s, n)
  local f = assert(loadstring(s, n)); local env = {}; setfenv(f, env); f(); return env.T end''')

erreurs = []
for dp, _, fs in os.walk(MOD):
    for f in sorted(fs):
        if f.endswith('.lua'):
            p = os.path.join(dp, f)
            e = compile_(open(p, encoding='utf-8').read(), p)
            if e: erreurs.append(f'syntaxe : {e}')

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

base = os.path.join(MOD, 'lua', 'i18n')
langs = sorted(d for d in os.listdir(base) if os.path.isdir(os.path.join(base, d)))
tables = {}
for lg in langs:
    for f in sorted(os.listdir(os.path.join(base, lg))):
        p = os.path.join(base, lg, f)
        T = load_T(open(p, encoding='utf-8').read(), p)
        if T is None: erreurs.append(f'{lg}/{f} : pas de table T'); continue
        d = dict(plat(T)); tables[(lg, f)] = d
        for k, v in d.items():
            if isinstance(v, str) and CYR.search(v): erreurs.append(f'{lg}/{f} : cyrillique dans {k!r}')
for (lg, f), d in tables.items():
    if lg == 'fr' and ('en', f) in tables:
        manque = set(d) - set(tables[('en', f)])
        if manque: print(f'note : {len(manque)} clés de fr/{f} absentes de en/{f} (texte d\'origine conservé)')
for e in erreurs: print('ERREUR', e)
print(f'{sum(len(d) for d in tables.values())} textes dans {len(tables)} tables ({", ".join(langs)}), {len(erreurs)} erreur(s)')
sys.exit(1 if erreurs else 0)
