# OXEdit user guide

OXEdit changes saved games of OpenXcom and OpenXcom Extended (OXCE). You can edit money, soldiers, bases, stores, crafts, research, funding, alien missions and running battles. It is a separate program, not an in-game mod: you edit the save, then load it in the game.

This guide explains what you can do and how. For installation and screenshots, see the [README](../README.md).

## Before you edit

**Keep your own copy of the save.** OXEdit writes a backup named `<save>.sav.bak` next to the save, but it keeps only one. Each time you save, the backup is replaced by the previous version, so after two saves your original is gone.

**Do not have the save in use in the game.** Return to the main menu before you edit. Otherwise the game can overwrite your changes when it saves.

## Edit a save

1. Start OXEdit.
2. If OXEdit asks for folders, select the two folders in the table below.
3. Double-click a save in the list on the left.
4. Make your changes on the tabs.
5. Click **Save** (Ctrl+S), or **Save as…** to keep the original and write a new save.
6. Load the save in the game.

| Folder | What it must contain | Example for a portable OXCE installation |
|---|---|---|
| Game folder | `standard`, `common`, and the data of your game (`UFO` or `TFTD`, or both) | `S:\OpenXcom Extended` |
| User folder | `xcom1` or `xcom2`, or both (saves), and `mods` | `S:\OpenXcom Extended\user` |

A `*` in the window title means that you have unsaved changes. There is no undo. **Reload** opens the save again from disk and **discards unsaved changes without asking**.

## What each tab does

| Tab | Use it to |
|---|---|
| **World** | Change funds, move bases, show or move alien activity, add mission sites and crashed UFOs |
| **Soldiers** | Change stats, rank, armor and equipment, heal, recruit, bring back the dead |
| **Base** | Build, finish or remove facilities, set staff, complete production |
| **Stores** | Change items and live aliens, make transfers arrive |
| **Crafts** | Refuel, repair, rearm, change weapons, add or delete crafts |
| **Research** | Complete, start, switch or cancel projects, mark topics as researched |
| **Funding** | Change country funding, activity scores and alien pacts |
| **Battle** | Heal, stun, kill, resurrect or move units (only for a save made during a battle) |
| **Missions** | See, delay or delete the hidden alien missions |
| **Help** | Read the full feature list inside the editor |

## Common tasks

### Get more money
On **World**, change **Funds ($)**. To raise your monthly income instead, change the funding per country on **Funding**.

### Improve soldiers
1. On **Soldiers**, select one or more soldiers (Ctrl-click or Shift-click for several).
2. Click **Set stats to game max**, or edit the stats of the shown soldier one at a time.

*Capped* mode keeps stats within the limits of the game. *Free* mode removes the limits and marks unusual values in red.

If you want believable results, open **Natural growth** instead. It simulates missions or months of psi training with the formulas of the game. It changes only the soldier that is shown.

### Change the type of a soldier
Some mods add soldier types, for example a Super Soldier. On **Soldiers**, select the soldier and choose the **Type**. The type sets the stat limits. Stats, rank and armor stay the same, so check the values if the new type has lower limits.

### Copy stats or equipment between soldiers
1. Select the soldier to copy from.
2. Click **Copy stats** or **Copy loadout**.
3. Select the soldiers who must receive the copy.
4. Click **Paste stats** or **Paste loadout to selected soldiers**.

The game hands out loadout items only if they are on the soldier's craft. Therefore, keep the option to put items on the craft selected. OXEdit takes the items from the base stores and creates the ones that are missing.

### Heal soldiers
On **Soldiers**, click **Heal all wounded soldiers**. This heals the soldiers of the base selected above the list, or of every base if you select *All bases*. In a battle save, it also closes fatal wounds.

### Bring back a dead soldier
Select the soldier under **Memorial**, then click **Bring back to the selected base**. The base needs free living quarters. If the soldier died in the battle that is still running, use **Resurrect** on the **Battle** tab.

### Build a facility
1. On **Base**, choose the facility.
2. Select **Finished at once**, or clear it to use the normal construction time.
3. Click **Place: click the base picture**.
4. Click the top-left square for the facility. Green means allowed, red means not allowed.

To finish everything that is under construction, click **Finish all in this base** or **Finish all in every base**. To remove a facility, select it and click **Dismantle selected**. OXEdit refuses if the facility is in use, and tells you why.

### Get a new craft
On **Crafts**, choose a type under **New craft** and click **Add craft**. You need a free hangar, so build one first if they are all full. The new craft has full fuel and no weapons. Choose its weapons in the weapon table.

### Complete research
- **A project in progress:** select it on **Research**, then click **Complete selected**.
- **A topic you have not started:** select it on the right, then click **Mark selected as researched**.

The list on the right also shows topics that the game does not offer yet, because you do not have the item or live alien. **Mark selected as researched** warns you about missing prerequisites, but not about missing items. If you mark many topics early, you skip a large part of the game.

### Finish production or transfers now
- **Production:** on **Base**, select the orders, then click **Complete selected orders**. The game delivers them at the next game hour.
- **Transfers:** on **Stores**, click **Make everything in transit arrive now**.

### Create a mission to play
1. On **World**, go to **Spawn on the globe**.
2. Choose a mission site or a crashed UFO, the alien race and the number of hours.
3. Click **Place: click the map**.
4. Click the map. A crashed UFO needs land (sea floor in TFTD).

### Slow down the aliens
- **Delay a UFO wave:** on **Missions**, double-click **Next wave in (hours)** and type a higher value.
- **Stop a mission:** select it and click **Delete selected missions (with their UFOs)**. Its existing sites and alien bases stay.
- **Hide your base:** on **Base**, clear **Known to the aliens**. They can find it again later.

### Rescue a battle
Save during the battle, then open that save. It opens on the **Battle** tab. Select the units and use the buttons to heal, resurrect or stun them, or click **Kill all aliens**. Aliens that are unconscious stay alive, so you can still capture them.

## OpenXcom Extended (OXCE)

OXEdit was written for standard OpenXcom. In a test with an OXCE 8.7.1 UFO save, opening, editing and saving worked, and the editor read the result back correctly. The edited save has not been loaded in the game yet, so keep a copy.

There are limits with OXCE mods:

- **Zipped mods are reported as missing.** Unzip the mod into its own folder in `mods`.
- **Large mods with their own save folder** do not appear in the save list. Use **Open…** to find the save. This case is not tested.

Your save data is safe in these cases: OXEdit keeps everything that it does not know.

## Problems and solutions

| Problem | Solution |
|---|---|
| The save list is empty | Check the game selected in the toolbar, and check the user folder with **Folders…** |
| Names look like `STR_SOMETHING` | The mod is missing or could not be read. Check the mod folder. |
| The **Battle** tab is grey | The save was not made during a battle |
| "No room" when you recruit or add a craft | Build living quarters or a hangar first |
| An item disappears from a loadout | The item was not on the soldier's craft when the mission started |
| The edited save does not work | Close OXEdit, delete the save, and rename `<save>.sav.bak` to `<save>.sav` |
