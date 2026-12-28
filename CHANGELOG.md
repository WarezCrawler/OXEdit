# Changelog

Changes in this fork compared with the base editor, [trnnick/OXEdit](https://github.com/trnnick/OXEdit) 1.0 by tyran_nick (commit `5074ba2`). The newest changes are first.

## 2026-12-28: Soldier type

### Added
- The **Soldiers** tab has a **Type** field with the soldier types of the game and its mods, for example a Super Soldier.

### Fixed
- The soldier list checks each soldier against the stat limits of their own type. Before, it used the limits of a normal soldier for everyone, so a Super Soldier with valid stats was marked red.

## 2026-12-28: OXCE mod rules, build and guides ([#1](https://github.com/WarezCrawler/OXEdit/pull/1))

### Added
- `OXEdit.spec`, the settings file that `build_exe.bat` needs. It was missing from the base repository.
- A [user guide](docs/USER_GUIDE.md), a [developer guide](docs/DEVELOPER.md) and `CLAUDE.md` for AI coding agents.

### Fixed
- Mod rules load as in OpenXcom Extended: `new`, `update`, `override`, `delete`, `ignore`, `refNode`, `!add` and `!remove`.
- Stat limits in mod rules are merged per stat. A mod that sets one limit no longer removes the others.
