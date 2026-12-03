# DarkSide's Collection i18n (DarkSideI18n) — suivi

## Rebrand WAFL (30/11/2026) — À LIRE EN PREMIER
- **[WAFL] DarkSide's Collection i18n** : dossier `WAFL_DarkSideI18n/`, **v2** (= v1 renommée, code inchangé), uid `225ee512-1e6a-wafl-4aae-bc5559adv2`, zip `WAFL_DarkSideI18n_v2.zip`
- Sources de travail : dossier `WAFL_*` ci-contre (l'ancien dossier sans préfixe est supprimé ; il reste dans les anciens zips). Imports : `/mods/WAFL_<Nom>/...`. Les `hook/mods/<ModTiers>/` ne changent pas.
- Les uid/versions plus bas dans ce fichier sont l'historique d'avant le rebrand.

uid `d5c0i18n-7f3a-4b2e-9c61-wafelmolt0v1` (changer à chaque version) — version actuelle : **v1 (à tester en jeu)**
Mod **d'interface** (`ui_only = true`), dossier `DarkSideI18n`, signé `author = "Wafèlmolt"`.
Aucun mod d'origine modifié, rien côté simulation : pas de risque de désynchro, chaque joueur l'active ou non.

## Langues
- Client `fr` → français ; client `ru` → rien ne change ; toute autre langue → anglais.
- Ajouter une langue : copier `lua/i18n/en/` en `lua/i18n/<code>/`, traduire, ajouter le code à `SUPPORTED`
  dans `lua/i18n/core.lua`. Un fichier absent = texte d'origine.

## Ce qui est traduit (v1)
| Mod | Quoi | Comment |
|---|---|---|
| Research Mode v100 | panneau (602 clés de `modules/loc.lua`) | hook `hook/mods/researchmode/modules/loc.lua` : T, TF..TF4 cherchent la traduction d'abord |
| Research Mode v100 | 94 options du lobby (libellé, aide, aide des valeurs) | `lua/AI/LobbyOptions/lobbyoptions.lua` du patch : importe le fichier d'options de RM (même table grâce au cache d'import) et la modifie sur place |
| DarkLegacyAI | option `DLAIMiniExps` | idem |
| DarkLegacy, DarkLegacy Units, GW, LegacyACU, Strategic Escalation | 246 textes de plans (descriptions, noms, améliorations, emplacements Щит/Регенерация/Броня) + familles générées par `Blueprints.lua` (« Щит: N HP… », « Mk1-3 ») | hook `gamemain.lua` : `__blueprints` de l'interface seulement, avant `CreateUI` |
| Supreme Unit Viewer | 62 clés (français seulement, l'anglais existe déjà) | hook `hook/mods/SupremeUnitViewer/modules/loc.lua` |
| 10 mods | descriptions dans le gestionnaire de mods | dans le lobby, par nom de mod (meilleur effort) |
| DarkLegacy | libellé F1 du raccourci de récupération de zone | hook `hook/mods/DarkLegacy/lua/ui/AreaReclaim.lua` |

Non traduit : logs, commentaires, bases LOC russes (`hook/loc/RU`, utiles seulement aux clients russes), mods Claret (pas de DarkSide).
Les plans de la **simulation** restent en russe exprès : RM y repère les améliorations par leur nom (`^Снять`, `Инженер`).

## Tests hors jeu (Lua 5.1 via lupa, fichiers réels du pack)
- Syntaxe de tous les fichiers ; options du lobby RM + DLAI traduites (95) en fr et en, intactes en ru.
- Panneau RM et SUV : T/TF/TF2 avec substitution des `%s` ; clé inconnue → comportement d'origine.
- 246 textes de plans + familles générées : 0 reste en cyrillique en fr et en ; balise `<LOC clé>` conservée.

## À vérifier en jeu
- Log : `DarkSide i18n v1 (fr) : 95 options de lobby ...`, `researchmode traduit (fr)`, `N textes de plans traduits`.
- Lobby, AI Options : les options « RM : … » et « DLAI : … » en français. **Point incertain** : si la liste de
  mods du lobby n'inclut pas les mods d'interface, la ligne de log n'apparaît pas et les options restent en russe ;
  solution v2 : passer le patch en mod de simulation (`ui_only = false`).
- Panneau Research Mode, fiches d'unités (DarkLegacy Units, GW), améliorations d'ACU LegacyACU, Supreme Unit Viewer.

## Sources
`sources/` : extraction (`extract.py`, `dump_*.py`), traductions (`*.tsv`, `misc.py`, `gen_opts*.py`, `gen_bp.py`),
génération des fichiers Lua (`gen_lua.py`) et tests (`test.py`). Après une mise à jour d'un mod de DarkSide :
relancer l'extraction pour repérer les nouvelles clés.

## Journal
- 30/11/2026 : analyse du pack (34 mods, 13 de DarkSide) ; v1 livrée (fr + en), nom choisi par Thibaud.
