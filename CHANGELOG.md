# Changelog — [WAFL] DarkSide's Collection i18n

Évolutions du mod `WAFL_DarkSideI18n`. Format inspiré de [Keep a Changelog](https://keepachangelog.com/fr/1.1.0/).
Le numéro de version est celui du mod (`version` dans `mod_info.lua`, suffixe `vN` de l'uid).
Les archives non validées en partie s'appellent `-SNAPSHOT.aaaammjj+SHA`.

## [À venir]
- Descriptions d'unités générées en russe par Dark Legacy (~118 descriptions, ~100 mots, relevées dans
  la partie game_28212625) : pas encore couvertes par `blueprints.lua`.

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
