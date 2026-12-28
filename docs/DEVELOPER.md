# OXEdit developer guide

This document gives a developer or an AI coding agent the context to change OXEdit safely. It covers the architecture, the rules to follow, the test save and the known problems.

Read these for details that are not repeated here:

- [TECHNICAL_NOTES.md](TECHNICAL_NOTES.md): save format, game formulas and limits. Read it before you change any game logic.
- [README.md](../README.md#project-structure): the purpose of each file.

## Summary

| Item | Value |
|---|---|
| Type | Desktop program that edits OpenXcom saves. It is not a game mod and has no `.rul` files. |
| Language and libraries | Python, PySide6 (UI), ruamel.yaml (saves and rules), Pillow (graphics) |
| Entry point | `python -m oxedit [save]` with `PYTHONPATH=src`; `main()` in `app.py` |
| Origin | Fork of [trnnick/OXEdit](https://github.com/trnnick/OXEdit) by tyran_nick, GPL-3.0 |
| Target engine | Written for OpenXcom. The owner of this fork plays OpenXcom Extended (OXCE) 8.7.1. |

## Architecture

There are two layers. Keep them separate.

| Layer | Modules | Rule |
|---|---|---|
| Logic | `savefile`, `rules`, `ops`, `baseops`, `battle`, `missions`, `growth`, `geo`, `graphics`, `battlemap` | No Qt imports. Functions change the save tree directly. |
| UI | `app`, `app_*`, `widgets` | Reads widgets, calls the logic layer, refreshes the tabs |

`MainWindow` in `app.py` combines one mixin per tab file (`WorldTabMixin`, `BattleTabMixin` and so on). The Soldiers, Base, Crafts and Research tabs are in `app.py` itself. All mixins share `self`, so attribute names must be unique across files. Each tab uses a prefix, for example `bt_` (Battle), `w_` (World), `m_` (Missions), `st_` (Stores) and `f_` (Funding).

### Data flow

1. `open_save()` calls `SaveGame.load()`. The result has `header` and `state`, both ruamel round-trip trees.
2. `load_ruleset()` merges the base rules and the active mods into a `Ruleset`.
3. `Graphics(rs)` decodes sprites on demand from the game files.
4. `populate_all()` fills every tab.
5. An edit handler changes `self.save.state` and calls `self.touch()`, which sets the unsaved mark.
6. `do_save()` copies the old file to `.bak` and writes the tree.

### Main objects

| Object | Use |
|---|---|
| `self.save` (`SaveGame`) | `.state`, `.header`, `.bases`, `.funds`, `.game`, `.mod_ids` |
| `self.rs` (`Ruleset`) | `.get(section, key)` returns a rule or `{}`; `.tr(key)` returns the English name; `.stat_limits()`; `.missing` |
| `self.gfx` (`Graphics`) | `.bigob()`, `.basebits()`, `.paperdoll()`, `.base_view()` return Pillow images; `widgets.pixmap()` converts them for Qt |

## Rules for changes

1. **Never rebuild the save tree.** Edit nodes in place, so that unknown keys stay in the file. OXCE writes many keys that OXEdit does not know.
2. **Treat every save key as optional.** The game leaves out empty or default keys, and a list can be null. Use `x.get("key") or []`.
3. **Follow the game when you write a key.** For example, remove `buildTime` for a finished facility; do not write 0. `recovery` and `retaliationTarget` work the same way.
4. **Compare save entries by identity** (`is` or `id()`), not by equality. Two entries can have the same content.
5. **Guard UI handlers with `self._loading`.** Setting a widget value fires its signal. Without the guard, displaying a save changes it.
6. **Call `self.touch()` after each edit**, then refresh each tab that shows the data.
7. **Use `selected_keys()` and `row_key()` for tables.** Tables can be sorted, so a row number is not a list index.
8. **Get new ids from the `ids` counters** with `next_id()` in `baseops.py` or `missions.py`.
9. **Do not add game data to the repository.** Graphics, rules, texts and saves are copyrighted or private. `.gitignore` excludes `Game/`, `Mods/` and `*.sav`.
10. **Check game behaviour in the source code.** For OXCE, use [MeridianOXC/OpenXcom](https://github.com/MeridianOXC/OpenXcom), branch `oxce-plus`. Name the C++ function in a comment, as the current code does.

### Add an edit feature

1. Write the operation as a function in the matching logic module.
2. Add a test for it in `src/oxedit/tests/test_core.py`.
3. Add the widget and its handler in the matching tab.
4. Describe the feature in the **Features** section of `README.md`.
5. Copy that section to `src/oxedit/resources/features.md`, without the heading and the screenshots. The Help tab shows this file, and `test_help_matches_readme` fails if the two differ.
6. Update [USER_GUIDE.md](USER_GUIDE.md) if the feature adds or changes a user task.

To read a new rule section, add it with its key field to `SECTIONS` in `rules.py`.

### How mod rules are merged

`rules.py` follows `Mod::loadRule` and `loadHelper` in the OXCE file `Mod.cpp`:

| In the mod | Result |
|---|---|
| Key field (`type`, `name` or `id`) | Creates the rule, or changes the existing one |
| `new:` | Creates the rule only if the name is not in use |
| `update:`, `override:` | Changes the rule only if it exists |
| `delete:`, `ignore:` | Removes the rule, or skips the entry |
| `refNode:` | Loads the values of the parent first |
| `!add`, `!remove` | Adds to or removes from a list or map. A value without a tag replaces the old one. |
| `minStats`, `maxStats`, `statCaps`, `stats` | Merged per stat. A 0 means "not set". |

## Set up and run

```powershell
py -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
.\run_editor.bat
```

The README asks for Python 3.12 or 3.13. The checks below also ran on Python 3.14.6 with PySide6 6.12.1, ruamel.yaml 0.19.1 and Pillow 13.0.0.

OXEdit keeps its settings in the registry (`HKCU\Software\OXEdit\OXEdit`): `game_dir`, `user_dir`, `game` and `font_size`. If either folder is not set, `MainWindow()` opens a dialog and blocks. In an automated UI test, replace `oxedit.app.QSettings` with an ini-based one that has both folders set, and set `QT_QPA_PLATFORM=offscreen`. Text shows as boxes in offscreen screenshots.

### Build the exe

`build_exe.bat` builds `dist\OXEdit.exe` with the settings in `OXEdit.spec`. The file is about 34 MB with Python 3.14. The spec leaves out Qt and Pillow parts that the editor does not use. If you import a new Qt module, check that the `UNUSED` pattern in the spec does not remove it.

## The test save

The owner made a save to test the editor:

| Item | Value |
|---|---|
| File | `S:\OpenXcom Extended\user\xcom1\OXEdit Test.sav` |
| Game folder | `S:\OpenXcom Extended` |
| User folder | `S:\OpenXcom Extended\user` |

**Caution: never write to this file.** Copy it to a temporary folder and edit the copy. The repeatable baseline is lost if the original changes.

### Content

| Data | Value |
|---|---|
| Engine | Extended 8.7.1, game `xcom1` |
| Date and funds | 1 January 1999, $4,140,000 |
| Mods | Aliens_Pick_Up_Weapons, Smarter_Equip, XcomUtil_Starting_Defensive_Base |
| Base | 1 ("Europe"), 9 facilities, 3 of 3 hangars used |
| People | 8 soldiers, 10 scientists, 10 engineers; 28 of 50 living quarters used |
| Crafts | 1 Skyranger, 2 Interceptors |
| Alien missions | 2 (research in Europe, terror in Australasia), no wave sent yet |

The save has **no** UFOs, mission sites, alien bases, research projects, researched topics, loadouts, dead soldiers or battle. It cannot test the Battle tab, TFTD, transfers or production without more data. The installation has no TFTD game files either.

### Smoke check

Run this from the repository folder after a change to the logic layer. It only reads the original save.

```python
# smoke.py - run with: .venv\Scripts\python smoke.py
import sys, tempfile
from pathlib import Path
sys.path.insert(0, "src")
from ruamel.yaml import YAML
from oxedit import baseops, ops
from oxedit.rules import load_ruleset
from oxedit.savefile import SaveGame

GAME = Path(r"S:\OpenXcom Extended")
SAVE = GAME / "user" / "xcom1" / "OXEdit Test.sav"

s = SaveGame.load(SAVE)
rs = load_ruleset(s.game, s.mod_ids, GAME, GAME / "user")
base = s.bases[0]
assert s.game == "xcom1" and not rs.missing
assert baseops.quarters(rs, base) == (28, 50) and baseops.hangars(rs, base) == (3, 3)

y = YAML(typ="safe", pure=True)
assert list(y.load_all(SAVE.read_text(encoding="utf-8"))) == list(y.load_all(s.dumps()))

s.funds = 9_999_999
baseops.new_soldier(s, rs, base)
ops.ready_craft(rs, base["crafts"][0])
with tempfile.TemporaryDirectory() as tmp:
    t = SaveGame.load(s.save(Path(tmp) / "out.sav"))
assert t.funds == 9_999_999 and len(t.bases[0]["soldiers"]) == 9
print("ok")
```

### Result on 28 December 2026

These checks ran on copies of the save:

- Loading, saving and reloading keeps all data. The text differs only in spacing and in how null values are written.
- The logic for recruiting, building, research, craft weapons, spawning, mission deletion and craft deletion works.
- All tabs open. Battle is disabled, as expected.

**Not tested:** loading an edited save in the game, battle saves and TFTD saves.

## Test suite

`run_tests.bat` runs `test_core.py`. The suite needs `Test.sav`, `Text2.sav`, `TestBattle.sav`, `26N1.sav` and `26N1terror.sav`, plus `Game/` and `Mods/`. None of these are in the repository, and the first missing file stops the run.

The test save cannot replace `Test.sav`, because the suite expects active research, UFOs and other mods. These tests pass without the missing saves:

- `test_growth_respects_caps` (with the test save as `Test.sav`)
- `test_oxce_rules`
- `test_help_matches_readme`
- `test_wounds`
- `test_battle_wounds_and_psi`

## Known problems

| # | Problem | Effect | Location |
|---|---|---|---|
| 1 | `!add` and `!remove` inside a plain map (for example `compatibleAmmo` in the `ammo` map of an item) replace the old value | Only the new values of that inner list are known. The editor does not use such inner lists now. | `_edited()` in `rules.py` |
| 2 | Mods are found only as folders with `metadata.yml` | Zipped OXCE mods are reported as missing | `discover_mods()` in `rules.py` |
| 3 | Only `xcom1` and `xcom2` are known | A save of another OXCE master mod is treated as `xcom1` and is not in the save list | `SaveGame.game`, `GAMES`, `saves_folder()` |
| 4 | Only one `.bak` file is kept | The second save overwrites the original backup | `SaveGame.save()` |
| 5 | Topics that need an item are listed as available | 109 topics are listed for the test save; 106 of them need an item that the base does not have. Starting one gives a warning, marking one as researched does not. | `available_topics()` in `ops.py`, `_unlock_research()` in `app.py` |
| 6 | A recruit has no OXCE fields (`nationality`, `lookVariant`, `stuns`, `mana`) | Effect in the game not tested | `new_soldier()` in `baseops.py` |
| 7 | Displaying a craft without a `weapons` key adds `weapons: []` | Opening and saving adds this key, although no unsaved mark appears | `_show_weapons()` in `app.py` |
| 8 | Script tags of OXCE mods (`tags:` on a soldier or other object in the save) are not shown | They stay in the save. Tags on a rule, such as `RuleSoldier`, are mod settings and are never in a save. | no code yet |

## License

OXEdit is GPL-3.0, and so is each version based on it. If you share a changed version:

- Keep the `LICENSE` file and the credit to tyran_nick.
- State that the version is modified, with the date of the changes.
- Give everyone who receives the exe access to the full source code.
