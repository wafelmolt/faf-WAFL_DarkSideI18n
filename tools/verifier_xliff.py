#!/usr/bin/env python3
"""Vérifie xliff/*.xlf : schéma XLIFF 1.2 d'OASIS (schemas/, sans réseau), identifiants
uniques par <file>, une seule langue cible par fichier, aucun cyrillique dans les
traductions, mêmes marqueurs (%s, %1, %d…) dans la source et la traduction.

Usage : python3 tools/verifier_xliff.py [schéma .xsd]   (défaut : schéma transitional
d'OASIS du dépôt ; la CI passe aussi le schéma strict téléchargé chez OASIS)."""
import os, re, sys
from collections import Counter
from lxml import etree

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)
import xliff  # noqa: E402

RACINE = os.path.normpath(os.path.join(ICI, '..'))
SCHEMAS = os.path.join(RACINE, 'schemas')
XSD = sys.argv[1] if len(sys.argv) > 1 else os.path.join(SCHEMAS, 'xliff-core-1.2-transitional.xsd')
CYR = re.compile('[Ѐ-ӿ]')
MARQUEURS = re.compile(r'%[sd%]|%\d')


class Local(etree.Resolver):
    """xml.xsd du W3C servi depuis schemas/ (pas d'accès réseau pendant la validation)."""
    def resolve(self, url, pubid, context):
        if url.endswith('/xml.xsd'):
            return self.resolve_filename(os.path.join(SCHEMAS, 'xml.xsd'), context)


parser = etree.XMLParser()
parser.resolvers.add(Local())
schema = etree.XMLSchema(etree.parse(XSD, parser))
print(f'schéma : {os.path.basename(XSD)}')

erreurs, total = [], 0
dossier = os.path.join(RACINE, 'xliff')
for nom in sorted(os.listdir(dossier)):
    if not nom.endswith('.xlf'): continue
    p = os.path.join(dossier, nom)
    doc = etree.parse(p)
    if not schema.validate(doc):
        erreurs += [f'{nom}:{e.line} schéma : {e.message}' for e in schema.error_log]
        continue
    langue, fichiers = xliff.lire(p)
    if nom != f'{langue}.xlf':
        erreurs.append(f'{nom} : la langue cible est « {langue} », le fichier doit s\'appeler {langue}.xlf')
    for f in fichiers:
        ids = Counter(u['id'] for u in f['unites'])
        erreurs += [f'{nom} [{f["original"]}] : identifiant en double {i!r}' for i, n in ids.items() if n > 1]
        for u in f['unites']:
            total += 1
            t = u['target']
            if t is None or u['state'] in ('new', 'needs-translation'): continue
            ou = f'{nom} [{f["original"]}] {u["resname"] or u["id"]}'
            if CYR.search(t):
                erreurs.append(f'{ou} : cyrillique dans la traduction')
            if u['resname'] == 'motif':
                # motif Lua : la traduction utilise %1, %2… pour les captures
                ncap = len(re.findall(r'(?<!%)\((?!\?)', u['source']))
                if sorted(set(re.findall(r'%(\d)', t))) != [str(i) for i in range(1, ncap + 1)]:
                    erreurs.append(f'{ou} : captures %1..%{ncap} attendues dans la traduction')
            elif Counter(MARQUEURS.findall(u['source'])) != Counter(MARQUEURS.findall(t)):
                erreurs.append(f'{ou} : marqueurs différents ({MARQUEURS.findall(u["source"])} -> {MARQUEURS.findall(t)})')

for e in erreurs: print('ERREUR', e)
print(f'{total} unités de traduction, {len(erreurs)} erreur(s)')
sys.exit(1 if erreurs else 0)
