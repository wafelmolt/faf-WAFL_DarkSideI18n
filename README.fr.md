[English](README.md)

# [WAFL] DarkSide's Collection i18n

Mod d'interface pour Forged Alliance Forever qui traduit en **français** (client FR) ou en **anglais**
(toute autre langue) les textes restés en russe des mods de DarkSide : Research Mode, DarkLegacyAI,
DarkLegacy, DarkLegacy Units, GW, LegacyACU, Strategic Escalation.
Client russe : rien ne change. `ui_only = true` : aucun effet sur la simulation, pas de désynchro,
les mods d'origine ne sont pas modifiés. Auteur : **Wafèlmolt**.

## Installer
Télécharger l'artefact `WAFL_DarkSideI18n_vN-SNAPSHOT…` de la dernière CI (onglet Actions) ou la
Release d'une version validée, et placer le dossier `WAFL_DarkSideI18n` dans
`My Games/Gas Powered Games/Supreme Commander Forged Alliance/mods/`.

## Traductions : XLIFF 1.2 (OASIS)
La seule source des traductions est `xliff/<langue>.xlf`, au format standard
[XLIFF 1.2](https://docs.oasis-open.org/xliff/v1.2/os/xliff-core.html) : il s'ouvre dans Weblate, Crowdin,
Phrase, memoQ, Trados, Poedit, Virtaal… Les tables Lua du mod (`lua/i18n/<langue>/*.lua`) en sont
**générées** par `tools/xliff2lua.py` et ne sont pas versionnées.

- Un fichier par langue cible ; langue source = le **russe** des mods de DarkSide.
- Un élément `<file>` par table du mod (`original`) : `researchmode`, `lobby`, `moddesc`, `misc`,
  `blueprints`.
- `<trans-unit>` : `resname` = clé du mod d'origine (`lobby` : `<clé d'option>/<champ>`) ; `<source>` = texte
  russe d'origine ; `<target>` = traduction ; `<note from="en">` = anglais d'origine quand il existe.
- `blueprints` : `<source>` = texte russe exact du plan ; `resname="motif"` = motif Lua (`string.gsub`) pour
  les textes générés (« Щит: N HP… », « Mk1-3 »), avec `%1`, `%2`… dans la traduction.
- Une unité sans `<target>`, ou à l'état `new` / `needs-translation`, n'est pas générée : le jeu garde le
  texte d'origine.

Ajouter une langue : copier `xliff/en.xlf` en `xliff/<code>.xlf`, changer `target-language`, traduire, puis
ajouter le code à `SUPPORTED` dans `mod/WAFL_DarkSideI18n/lua/i18n/core.lua`.

## Contenu du dépôt
| Chemin | Rôle |
|---|---|
| `xliff/*.xlf` | **traductions de référence** (XLIFF 1.2) |
| `mod/WAFL_DarkSideI18n/` | le mod (code), sans les tables générées |
| `schemas/` | schéma XLIFF 1.2 transitional d'OASIS et `xml.xsd` du W3C, pour valider hors ligne |
| `tools/xliff2lua.py` | génère les tables Lua du mod depuis XLIFF |
| `tools/verifier_xliff.py` | schéma, identifiants uniques, marqueurs (`%s`, `%1`…), aucun cyrillique traduit |
| `tools/verifier.py` | vérification hors jeu du mod généré : syntaxe Lua, tables |
| `tools/generation/` | scripts d'extraction de la v1 et migration Lua → XLIFF (`lua2xliff.py`) |

## Construire en local
```bash
python3 -m pip install lupa lxml
python3 tools/verifier_xliff.py && python3 tools/xliff2lua.py && python3 tools/verifier.py
```
Le dossier `mod/WAFL_DarkSideI18n` est alors complet et peut être copié dans `mods/`.

## Récupérer la traduction à jour
Dans le mod installé : `WAFL_DarkSideI18n/xliff/<langue>.xlf` (joint à l'archive). Sinon, les fichiers
`xliff/*.xlf` de `main`, ou l'artefact `traductions-…` de chaque CI (joint aussi à chaque
Release).

## Contribuer
Branches et pull requests, pas de push direct sur `main`. La CI vérifie et produit l'archive
`WAFL_DarkSideI18n_vN-SNAPSHOT.aaaammjj+SHA`. Une version validée en partie reçoit un tag `vN`
(Release). Tenir `CHANGELOG.md` (anglais) et `CHANGELOG.fr.md` à jour. Ne changer `version` et le `vN` de l'uid qu'une fois la
version précédente validée en jeu.

## Licence et crédits
Code du dépôt : MIT, voir `LICENSE` (© 2026 Wafèlmolt). Les textes russes d'origine de Dark Legacy et de
Research Mode (clés, sources des fichiers XLIFF) appartiennent à **lllDarkSidelll**, leur auteur, qui en
autorise l'usage avec mention de l'auteur ; les traductions sont créditées à ce titre. Les autres mods
de DarkSide (DarkLegacyAI, DarkLegacy Units) sont des forks de mods tiers : leurs licences amont
s'appliquent à leurs textes.
