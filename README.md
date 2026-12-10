[Français](README.fr.md)

# [WAFL] DarkSide's Collection i18n

Interface mod for Forged Alliance Forever that translates the texts left in Russian in DarkSide's mods
into **French** (FR client) or **English** (any other language): Research Mode, DarkLegacyAI, DarkLegacy,
DarkLegacy Units, GW, LegacyACU, Strategic Escalation. Russian client: nothing changes.
`ui_only = true`: no effect on the simulation, no desync, the original mods are not modified.
Author: **Wafèlmolt**.

## Install
Download the `WAFL_DarkSideI18n_vN-SNAPSHOT…` artifact from the latest CI run (Actions tab), or the
Release of a validated version, and put the `WAFL_DarkSideI18n` folder in
`My Games/Gas Powered Games/Supreme Commander Forged Alliance/mods/`.

## Translations: XLIFF 1.2 (OASIS)
The only source of the translations is `xliff/<language>.xlf`, in the standard
[XLIFF 1.2](https://docs.oasis-open.org/xliff/v1.2/os/xliff-core.html) format: it opens in Weblate, Crowdin,
Phrase, memoQ, Trados, Poedit, Virtaal… The mod's Lua tables (`lua/i18n/<language>/*.lua`) are
**generated** from it by `tools/xliff2lua.py` and are not versioned.

- One file per target language; source language = the **Russian** of DarkSide's mods.
- One `<file>` element per mod table (`original`): `researchmode`, `lobby`, `moddesc`, `misc`, `blueprints`.
- `<trans-unit>`: `resname` = key in the original mod (`lobby`: `<option key>/<field>`); `<source>` = original
  Russian text; `<target>` = translation; `<note from="en">` = original English when there is one.
- `blueprints`: `<source>` = exact Russian text of the blueprint; `resname="motif"` = Lua pattern
  (`string.gsub`) for generated texts ("Щит: N HP…", "Mk1-3"), with `%1`, `%2`… in the translation.
- A unit with no `<target>`, or in state `new` / `needs-translation`, is not generated: the game keeps the
  original text.

Adding a language: copy `xliff/en.xlf` to `xliff/<code>.xlf`, change `target-language`, translate, then add
the code to `SUPPORTED` in `mod/WAFL_DarkSideI18n/lua/i18n/core.lua`.

## Repository contents
| Path | Role |
|---|---|
| `xliff/*.xlf` | **reference translations** (XLIFF 1.2) |
| `mod/WAFL_DarkSideI18n/` | the mod (code), without the generated tables |
| `schemas/` | OASIS XLIFF 1.2 transitional schema and W3C `xml.xsd`, for offline validation |
| `tools/xliff2lua.py` | generates the mod's Lua tables from XLIFF |
| `tools/verifier_xliff.py` | schema, unique ids, markers (`%s`, `%1`…), no untranslated Cyrillic |
| `tools/verifier.py` | offline check of the generated mod: Lua syntax, tables |
| `tools/generation/` | v1 extraction scripts and Lua → XLIFF migration (`lua2xliff.py`) |

## Build locally
```bash
python3 -m pip install lupa lxml
python3 tools/verifier_xliff.py && python3 tools/xliff2lua.py && python3 tools/verifier.py
```
The `mod/WAFL_DarkSideI18n` folder is then complete and can be copied into `mods/`.

## Get the up-to-date translation
In the installed mod: `WAFL_DarkSideI18n/xliff/<language>.xlf` (shipped in the archive). Otherwise, the
`xliff/*.xlf` files on `main`, or the `traductions-…` artifact of each CI run (also attached to each
Release).

## Contributing
Branches and pull requests, no direct push to `main`. CI checks everything and builds the
`WAFL_DarkSideI18n_vN-SNAPSHOT.yyyymmdd+SHA` archive. A version validated in a game gets a `vN` tag
(Release). Keep `CHANGELOG.md` (English) and `CHANGELOG.fr.md` up to date. Only change `version` and the `vN` of the
uid once the previous version has been validated in game.

## License and credits
Repository code: MIT, see `LICENSE` (© 2026 Wafèlmolt). The original Russian texts of Dark Legacy and
Research Mode (keys, XLIFF sources) belong to **lllDarkSidelll**, their author, who allows their use with
credit to the author; the translations are credited accordingly. DarkSide's other mods (DarkLegacyAI,
DarkLegacy Units) are forks of third-party mods: their upstream licenses apply to their texts.
