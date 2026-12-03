# [WAFL] DarkSide's Collection i18n

Mod d'interface pour Forged Alliance Forever qui traduit en **français** (client FR) ou en **anglais**
(toute autre langue) les textes restés en russe des mods de DarkSide : Research Mode, DarkLegacyAI,
DarkLegacy, DarkLegacy Units, GW, LegacyACU, Strategic Escalation, Supreme Unit Viewer.
Client russe : rien ne change. `ui_only = true` : aucun effet sur la simulation, pas de désynchro,
les mods d'origine ne sont pas modifiés. Auteur : **Wafèlmolt**.

## Installer
Télécharger l'artefact `WAFL_DarkSideI18n_vN-SNAPSHOT…` de la dernière CI (onglet Actions) ou la
Release d'une version validée, et placer le dossier `WAFL_DarkSideI18n` dans
`My Games/Gas Powered Games/Supreme Commander Forged Alliance/mods/`.

## Contenu du dépôt
| Chemin | Rôle |
|---|---|
| `mod/WAFL_DarkSideI18n/` | le mod tel qu'il est chargé par le jeu |
| `mod/.../lua/i18n/<langue>/*.lua` | **tables de traduction de référence** (une table `T` par fichier) |
| `traductions/*.tsv` | documents de travail d'origine (Research Mode, Supreme Unit Viewer) |
| `tools/verifier.py` | vérification hors jeu : syntaxe Lua, tables, aucun cyrillique restant |
| `tools/exporter.py` | export de toutes les tables en TSV (`fichier`, `cle`, `texte`) |
| `tools/generation/` | scripts d'extraction et de génération de la v1 (chemins `/tmp/work` en dur) |
| `ETAT.md` | notes de suivi et tests à faire en jeu |

### Fichiers de traduction
- `researchmode.lua`, `suv.lua`, `misc.lua` : clé du `loc.lua` du mod d'origine → texte.
- `lobby.lua` : clé d'option du lobby → `label`, `help`, aide de chaque valeur.
- `moddesc.lua` : nom du mod → description dans le gestionnaire de mods.
- `blueprints.lua` : `exact` = texte russe exact → traduction ; `patterns` = paires
  `{ motif Lua, remplacement }` pour les textes générés (« Щит: N HP… », « Mk1-3 »).

Ajouter une langue : copier `lua/i18n/en/` en `lua/i18n/<code>/`, traduire, ajouter le code à
`SUPPORTED` dans `lua/i18n/core.lua`.

## Récupérer la traduction à jour
Chaque CI publie un artefact `traductions-…` avec `fr.tsv` et `en.tsv` (toutes les tables à plat), et
chaque Release les joint. En local : `python3 -m pip install lupa && python3 tools/exporter.py`.

## Contribuer
Branches et pull requests, pas de push direct sur `main`. La CI vérifie et produit l'archive
`WAFL_DarkSideI18n_vN-SNAPSHOT.aaaammjj+SHA`. Une version validée en partie reçoit un tag `vN`
(Release). Tenir `CHANGELOG.md` à jour. Ne changer `version` et le `vN` de l'uid qu'une fois la
version précédente validée en jeu.
