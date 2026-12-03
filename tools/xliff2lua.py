#!/usr/bin/env python3
"""Génère les tables de traduction Lua du mod depuis xliff/<langue>.xlf (seule source).

Une unité sans <target>, ou à l'état « new » / « needs-translation », est ignorée : le
jeu affiche alors le texte d'origine. Usage : python3 tools/xliff2lua.py [dossier du mod]"""
import os, sys

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)
import xliff  # noqa: E402

RACINE = os.path.normpath(os.path.join(ICI, '..'))
MOD = sys.argv[1] if len(sys.argv) > 1 else os.path.join(RACINE, 'mod', 'WAFL_DarkSideI18n')
NON_TRADUIT = {'new', 'needs-translation'}
TITRES = {
    'researchmode': 'Research Mode, modules/loc.lua',
    'suv': 'Supreme Unit Viewer, modules/loc.lua',
    'lobby': "options du lobby (Research Mode, DarkLegacyAI), par clé d'option",
    'moddesc': 'descriptions des mods, par nom de mod',
    'misc': 'textes divers',
    'blueprints': "textes des plans d'unités (DarkLegacy, DarkLegacy Units, GW, LegacyACU, Strategic Escalation)",
}


def q(s):
    """Chaîne Lua 5.1 entre guillemets."""
    s = s.replace('\\', '\\\\').replace('"', '\\"').replace('\n', '\\n').replace('\r', '\\r').replace('\t', '\\t')
    return f'"{s}"'


MOTS_LUA = set('and break do else elseif end false for function if in local nil not or repeat return '
               'then true until while'.split())


def cle(k):
    return k if k.isidentifier() and k.isascii() and k not in MOTS_LUA else f'[{q(k)}]'


def lua(original, langue, unites):
    u = [x for x in unites if x['target'] is not None and x['state'] not in NON_TRADUIT]
    o = [f'-- DarkSide\'s Collection i18n - {TITRES.get(original, original)} ({langue})',
         f'-- GÉNÉRÉ depuis xliff/{langue}.xlf par tools/xliff2lua.py : ne pas éditer, modifier le XLIFF.',
         '-- Fichier de données : T = table de traduction.', '']
    if original == 'blueprints':
        o.append('-- exact : texte russe exact -> traduction (après un éventuel <LOC clé>)')
        o.append('T = {}')
        o.append('T.exact = {')
        o += [f'    [{q(x["source"])}] = {q(x["target"])},' for x in u if x['resname'] != 'motif']
        o.append('}')
        o.append('')
        o.append('-- patterns : { motif Lua, remplacement } pour les textes générés')
        o.append('T.patterns = {')
        o += [f'    {{ {q(x["source"])}, {q(x["target"])} }},' for x in u if x['resname'] == 'motif']
        o.append('}')
    elif original == 'lobby':
        o.append('T = {')
        groupes = {}
        for x in u:
            k, champ = (x['resname'] or x['id']).rsplit('/', 1)
            groupes.setdefault(k, []).append((champ, x['target']))
        for k, champs in groupes.items():
            o.append(f'    {cle(k)} = {{')
            o += [f'        {champ} = {q(t)},' for champ, t in champs]
            o.append('    },')
        o.append('}')
    else:
        o.append('T = {')
        o += [f'    {cle(x["resname"] or x["id"])} = {q(x["target"])},' for x in u]
        o.append('}')
    return '\n'.join(o) + '\n'


def generer(dossier_xliff=os.path.join(RACINE, 'xliff'), mod=MOD):
    n = 0
    for f in sorted(os.listdir(dossier_xliff)):
        if not f.endswith('.xlf'): continue
        langue, fichiers = xliff.lire(os.path.join(dossier_xliff, f))
        d = os.path.join(mod, 'lua', 'i18n', langue)
        os.makedirs(d, exist_ok=True)
        for fi in fichiers:
            with open(os.path.join(d, fi['original'] + '.lua'), 'w', encoding='utf-8', newline='\n') as out:
                out.write(lua(fi['original'], langue, fi['unites']))
            n += 1
        print(f'{f} -> lua/i18n/{langue}/ ({len(fichiers)} tables)')
    return n


if __name__ == '__main__':
    generer()
