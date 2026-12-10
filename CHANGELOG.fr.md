[English](CHANGELOG.md)

# Changelog — [WAFL] DarkSide's Collection i18n

Évolutions du mod `WAFL_DarkSideI18n`. Format inspiré de [Keep a Changelog](https://keepachangelog.com/fr/1.1.0/).
Le numéro de version est celui du mod (`version` dans `mod_info.lua`, suffixe `vN` de l'uid).
Les archives non validées en partie s'appellent `-SNAPSHOT.aaaammjj+SHA`.

## [Non publié] — v5 (même version : tables générées identiques)
### Modifié
- CI : vérifie que tous les `.lua` du mod se chargent sous Lua 5.0 (version du moteur de FA, compilée depuis lua/lua tag v5.0) avec `tools/check_lua50.sh`.
- Traductions au format standard **XLIFF 1.2** (OASIS), seule source : `xliff/fr.xlf`, `xliff/en.xlf`, avec
  le texte russe d'origine en source et l'anglais d'origine en note. Les tables Lua du mod sont générées
  par `tools/xliff2lua.py` (identiques à celles de la v5, vérifié table par table).
- CI : validation par le schéma XLIFF 1.2 d'OASIS (transitional dans le dépôt, strict téléchargé),
  contrôle des marqueurs `%s` / `%1` ; artefact `traductions-…` en XLIFF au lieu de TSV.
- Archive du mod : le dossier `xliff/` est joint dans `WAFL_DarkSideI18n/xliff/`, pour les outils qui lisent la
  traduction de la version installée (pont de LLM Commander).
### Retiré
- Supreme Unit Viewer (hook, table `suv`, 62 clés, description du mod) : mod tiers hors pack DarkSide, auteur et licence inconnus, plus utilisé.
- `traductions/*.tsv` et `tools/exporter.py` (remplacés par les fichiers XLIFF).

## [v5] — 01/12/2026
### Modifié
- Ordre de chargement WAFL généré par `wafl_order.py` : boucle sur toutes les versions de chaque mod
  (`uid = préfixe fixe .. 'v' .. N`), plus besoin de republier ce mod quand un autre change de version.

## [v4] — 01/12/2026
### Corrigé
- Ordre de chargement fixe (`after`) identique sur tous les PC : FAF l'ordonnait selon les mods
  installés, d'où une désynchronisation au beat 0.

## [v2] — 30/11/2026
### Modifié
- Rebrand WAFL : dossier `WAFL_DarkSideI18n`, nom « [WAFL] DarkSide's Collection i18n », uid
  `225ee512-1e6a-wafl-4aae-bc5559adv2`. Code inchangé.

## [v1] — 30/11/2026
### Ajouté
- Traduction français (client FR) / anglais (autres langues) des textes russes des mods de DarkSide :
  panneau et 94 options du lobby de Research Mode, option DLAI, 246 textes de plans (DarkLegacy,
  DarkLegacy Units, GW, LegacyACU, Strategic Escalation) et familles générées, Supreme Unit Viewer,
  descriptions des mods, raccourci de récupération de zone. Mod d'interface (`ui_only`).
