"""Lecture et écriture des fichiers XLIFF 1.2 (OASIS) du dépôt, sans dépendance.

Un fichier par langue cible (xliff/<langue>.xlf), un élément <file> par table Lua du mod
(attribut original = nom de la table). Langue source : le russe des mods de DarkSide.
L'écriture est déterministe (ordre et indentation fixes) pour des diffs lisibles."""
import xml.etree.ElementTree as ET

NS = 'urn:oasis:names:tc:xliff:document:1.2'
XML_NS = 'http://www.w3.org/XML/1998/namespace'


def _t(s):
    return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')


def _a(s):
    return _t(s).replace('"', '&quot;').replace('\n', '&#10;').replace('\t', '&#9;')


def ecrire(path, langue, fichiers, source='ru'):
    """fichiers = [dict(original, note, unites=[dict(id, resname, source, target, notes=[(from, texte)], state?)])]"""
    o = ['<?xml version="1.0" encoding="UTF-8"?>',
         f'<xliff version="1.2" xmlns="{NS}">']
    for f in fichiers:
        o.append(f'  <file original="{_a(f["original"])}" source-language="{source}" '
                 f'target-language="{langue}" datatype="plaintext">')
        if f.get('note'):
            o.append(f'    <header><note>{_t(f["note"])}</note></header>')
        o.append('    <body>')
        for u in f['unites']:
            rn = f' resname="{_a(u["resname"])}"' if u.get('resname') else ''
            o.append(f'      <trans-unit id="{_a(u["id"])}"{rn} xml:space="preserve">')
            o.append(f'        <source>{_t(u["source"])}</source>')
            if u.get('target') is not None:
                o.append(f'        <target state="{u.get("state", "translated")}">{_t(u["target"])}</target>')
            for de, texte in u.get('notes', []):
                o.append(f'        <note from="{_a(de)}">{_t(texte)}</note>')
            o.append('      </trans-unit>')
        o.append('    </body>')
        o.append('  </file>')
    o.append('</xliff>')
    with open(path, 'w', encoding='utf-8', newline='\n') as out:
        out.write('\n'.join(o) + '\n')


def lire(path):
    """-> (langue cible, [dict(original, unites=[dict(id, resname, source, target, state)])])"""
    racine = ET.parse(path).getroot()
    if racine.tag != f'{{{NS}}}xliff' or racine.get('version') != '1.2':
        raise ValueError(f'{path} : pas un document XLIFF 1.2')
    langue, fichiers = None, []
    for f in racine.findall(f'{{{NS}}}file'):
        lg = f.get('target-language')
        if langue and lg != langue:
            raise ValueError(f'{path} : plusieurs langues cibles ({langue}, {lg})')
        langue = lg
        unites = []
        for u in f.iter(f'{{{NS}}}trans-unit'):
            s, t = u.find(f'{{{NS}}}source'), u.find(f'{{{NS}}}target')
            unites.append(dict(id=u.get('id'), resname=u.get('resname'),
                               source=''.join(s.itertext()) if s is not None else '',
                               target=''.join(t.itertext()) if t is not None else None,
                               state=t.get('state') if t is not None else None))
        fichiers.append(dict(original=f.get('original'), unites=unites))
    return langue, fichiers
