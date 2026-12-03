#!/usr/bin/env python3
"""Migration unique (03/12/2026) : tables Lua de traduction de la v5 -> XLIFF 1.2.

Lit les tables mod/WAFL_DarkSideI18n/lua/i18n/<langue>/*.lua (ancienne source) et les
textes d'origine des mods de DarkSide (russe + anglais d'origine en note) dans un dossier
de mods installés, puis écrit xliff/<langue>.xlf.

Usage : python3 tools/generation/lua2xliff.py <dossier des mods> [dossier i18n Lua]
"""
import hashlib, json, os, re, sys
from lupa import lua51

ICI = os.path.dirname(os.path.abspath(__file__))
RACINE = os.path.normpath(os.path.join(ICI, '..', '..'))
sys.path.insert(0, os.path.join(RACINE, 'tools'))
import xliff  # noqa: E402

MODS = sys.argv[1]
I18N = sys.argv[2] if len(sys.argv) > 2 else os.path.join(RACINE, 'mod', 'WAFL_DarkSideI18n', 'lua', 'i18n')
L = lua51.LuaRuntime(unpack_returned_tuples=True)
load_T = L.eval('''function(s, n)
  local f = assert(loadstring(s, n)); local env = {}; setfenv(f, env); f(); return env.T end''')
lire = lambda p: open(p, encoding='utf-8', errors='replace').read()


def loc_S(path):
    """Table S d'un loc.lua (Research Mode, Supreme Unit Viewer) : clé -> (en, ru), dans l'ordre."""
    src = lire(path)
    i = src.index('local S = {'); j = src.index('\n}\n', i) + 3
    S = L.execute(src[i:j] + '\nreturn S')
    ordre = re.findall(r'^\s{4}([A-Za-z0-9_]+)\s*=\s*\{', src[i:j], re.M)
    out = {}
    for k in ordre:
        e = S[k]
        if e is not None and k not in out:
            out[k] = (e['en'], e['ru'])
    return out


def options(path):
    """AIOpts d'un lobbyoptions.lua : clé -> {label, help, value_help} d'origine, dans l'ordre."""
    L.execute('AIOpts = nil'); L.execute(lire(path))
    A = L.globals().AIOpts
    out = {}
    for i in range(1, len(A) + 1):
        o = A[i]
        out[o.key] = {c: o[c] for c in ('label', 'help', 'value_help') if o[c] is not None}
    return out


def descriptions():
    out = {}
    for d in sorted(os.listdir(MODS)):
        p = os.path.join(MODS, d, 'mod_info.lua')
        if os.path.isfile(p):
            env = L.eval('function(s) local f = loadstring(s); local e = {}; if f then setfenv(f, e); pcall(f) end; return e end')(lire(p))
            if env.name and env.description:
                out[env.name] = env.description
    return out


RM = loc_S(os.path.join(MODS, 'researchmode', 'modules', 'loc.lua'))
SUV = loc_S(os.path.join(MODS, 'SupremeUnitViewer', 'modules', 'loc.lua'))
OPTS = options(os.path.join(MODS, 'researchmode', 'lua', 'AI', 'LobbyOptions', 'lobbyoptions.lua'))
OPTS.update(options(os.path.join(MODS, 'DarkLegacyAI', 'lua', 'AI', 'LobbyOptions', 'lobbyoptions.lua')))
DESC = descriptions()
MISC = {'hotkey_areareclaim': ('DarkLegacy, lua/ui/AreaReclaim.lua', 'DL: рамка масс-реклейма / mass reclaim')}

FICHIERS = [
    ('researchmode', 'Research Mode, modules/loc.lua : clé -> texte du panneau'),
    ('suv', 'Supreme Unit Viewer, modules/loc.lua : clé -> texte'),
    ('lobby', "Options du lobby de Research Mode et DarkLegacyAI : <clé d'option>/<champ>"),
    ('moddesc', 'Descriptions du gestionnaire de mods : nom du mod -> description'),
    ('misc', 'Textes divers'),
    ('blueprints', "Plans d'unités (DarkLegacy, DarkLegacy Units, GW, LegacyACU, Strategic Escalation) : "
                   "texte russe exact, ou motif Lua (resname « motif ») pour les textes générés"),
]


def h(s):
    return hashlib.sha1(s.encode('utf-8')).hexdigest()[:12]


def unites(nom, T):
    """Liste de dict(id, resname, source, target, notes) dans un ordre stable."""
    u = []
    if nom in ('researchmode', 'suv'):
        S = RM if nom == 'researchmode' else SUV
        cles = [k for k in S if T[k] is not None] + sorted(k for k in T.keys() if k not in S)
        for k in cles:
            en, ru = S.get(k, (None, None))
            notes = [('en', f'Anglais d\'origine : {en}')] if en else []
            if ru is None: notes.append(('wafl', "Clé absente du mod d'origine analysé."))
            u.append(dict(id=k, resname=k, source=ru if ru is not None else (en or k), target=T[k], notes=notes))
    elif nom == 'lobby':
        cles = [k for k in OPTS if T[k] is not None] + sorted(k for k in T.keys() if k not in OPTS)
        for k in cles:
            o = T[k]
            for champ in ('label', 'help', 'value_help'):
                if o[champ] is None: continue
                src = OPTS.get(k, {}).get(champ)
                notes = [] if src is not None else [('wafl', "Texte d'origine introuvable.")]
                u.append(dict(id=f'{k}/{champ}', resname=f'{k}/{champ}', source=src if src is not None else k,
                              target=o[champ], notes=notes))
    elif nom == 'moddesc':
        for k in sorted(T.keys()):
            src = DESC.get(k)
            notes = [] if src is not None else [('wafl', "Description d'origine introuvable.")]
            u.append(dict(id=k, resname=k, source=src if src is not None else k, target=T[k], notes=notes))
    elif nom == 'misc':
        for k in sorted(T.keys()):
            ou, src = MISC[k]
            u.append(dict(id=k, resname=k, source=src, target=T[k], notes=[('wafl', ou)]))
    elif nom == 'blueprints':
        ex = T.exact or {}
        for k in sorted(ex.keys()):
            u.append(dict(id='x' + h(k), resname=None, source=k, target=ex[k], notes=[]))
        pats = T.patterns or {}
        for i in range(1, len(pats) + 1):
            p = pats[i]
            u.append(dict(id='p' + h(p[1]), resname='motif', source=p[1], target=p[2],
                          notes=[('wafl', 'Motif Lua (string.gsub) : %d = nombre capturé, %% = caractère %, '
                                          '%1, %2 = captures dans la traduction.')]))
    return u


for lg in sorted(os.listdir(I18N)):
    d = os.path.join(I18N, lg)
    if not os.path.isdir(d): continue
    fichiers = []
    for nom, desc in FICHIERS:
        p = os.path.join(d, nom + '.lua')
        if not os.path.isfile(p): continue
        fichiers.append(dict(original=nom, note=desc, unites=unites(nom, load_T(lire(p), p))))
    sortie = os.path.join(RACINE, 'xliff', f'{lg}.xlf')
    xliff.ecrire(sortie, lg, fichiers)
    print(sortie, sum(len(f['unites']) for f in fichiers), 'unités')
