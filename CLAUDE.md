# OXEdit

Savegame editor for OpenXcom and OpenXcom Extended (Python, PySide6). The developer guide below has the architecture, the rules for changes, the test save and the known problems.

@docs/DEVELOPER.md

- Before you change game logic, read `docs/TECHNICAL_NOTES.md`.
- After a change to the logic layer, run the smoke check from the developer guide.
- Never write to the original test save. Work on a copy.
- When you fix a known problem, remove it from the developer guide, and from `docs/USER_GUIDE.md` if it is listed there.
