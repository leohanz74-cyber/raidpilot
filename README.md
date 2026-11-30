# RaidPilot

Windows app that farms the Home Village in Clash of Clans through the MuMu Player emulator: it starts
the emulator, opens the game, zooms out, searches for loot, deploys your army, returns home and repeats.
It **only reads screenshots and sends touch input through ADB**. It does not modify the game, does not
read game memory and never moves your mouse. The emulator window may be hidden behind other windows.

> **Important:** Supercell's Terms of Service forbid bots, including ones that only tap. Your account can
> be banned. Do not use an account you are not prepared to lose. RaidPilot deliberately contains nothing
> to evade detection.

## Setup (once)

1. Install [Python 3.12](https://www.python.org/downloads/).
2. MuMu Player: instance **#0**, resolution **1600×900**, **240 DPI**, with Clash of Clans installed.
3. Clash of Clans language: **English**.
4. In the game, set up the army you want to attack with (it is used as it is).

## Run

1. Double-click `START.bat` (the first start downloads the packages).
2. Pick army, spells and loot threshold on the **Home** tab.
3. Press **START**. The rest happens on its own.

## Installer (no Python needed)

`RaidPilot-…-Setup.exe` from the latest **Release** installs the app once, with a desktop icon and
without administrator rights; later versions arrive on their own. MuMu Player and the game are needed as
above. The file is not signed, so Windows may show "Windows protected your PC": **More info**, then
**Run anyway**. Everyone who uses it should know the warning at the top of this page.

## What the settings do

| Setting | Effect |
|---|---|
| Select Mode | Home Village. Builder Base is not available yet. |
| Select Army | Chooses the deployment pattern for your trained army (line, compact group or all around). |
| Spells | None, Rage Spells (purple spell cards) or Totem Spells (the other spell cards). Cast in two halves: near the edge first, deeper a few seconds later. |
| Minimum Loot | The opponent needs at least this much gold **and** this much elixir. Otherwise it presses "Next" (every "Next" costs gold). |
| Auto Lower Loot | Each time this passes without a match (default 2 minutes), the Minimum Loot drops by 15% of your value, at most to half. After an attack the search starts from your value again. |
| Max Storage Capacity | Your storage size (up to 31M); used for "stop when full" and wall upgrades. |
| Deployment Style | Random (one of the two upper sides, which are fully visible), **Most Loot** (see below), a fixed side or all sides. |
| Deploy Heroes Automatically | **Off by default.** Hero cards are never touched while off. |
| Use Siege Machines | Deploys the siege machine card. |
| Use Event Troops | Deploys cards with the event badge, plus icons saved with "Capture Event Troop". |
| Auto Upgrade Walls (Beta) | Once gold or elixir reaches 80% of Max Storage Capacity: opens the builder list, picks a wall, upgrades it with gold or elixir and repeats until no wall in the list can be paid or both resources are below 1M (at most 15 per visit). Then it closes the list, zooms out and goes on attacking; if the camera does not move, it restarts the game first. It can use up most of both storages. Needs a free builder. Never uses wall rings and never confirms gem dialogs. |
| Stop When Storage Is Full | Stops once gold and elixir are full. |
| Donate Troops Before Attack (Beta) | Answers donation requests in the clan chat. Never spends gems. |

**Beta** features have not been verified on the real game yet.

## Discord

**Account** tab → **Connect Discord Account** takes a webhook address of your own channel. While the bot
runs it then sends a farm report every 1, 5, 15, 30 or 60 minutes (or never): gold, elixir and dark elixir
with what is new and the amount per hour, attacks, searched villages, upgraded walls, your storage and
what the bot is doing. A last report follows when the bot stops.

## Running in the background

While the bot runs, Windows does not go to sleep on its own; the screen may turn off. If you put the PC to
sleep yourself (power button, menu, closing the lid), everything stops, the bot included. The app takes a
lower processor priority than the emulator and works at a calm, fixed pace to keep the game smooth.

## Your army

Nothing about the army is fixed: every battle the troop bar is read again, so any number of troops and
heroes works (it depends on the Town Hall). A hero whose card is grey or missing, for example one that is
not available, is left out.

Troops are spread evenly along one edge of the village diamond, just outside it, and each hero gets its
own place along the same edge. If ground there is red, the app tries other places on the line, lines
farther out or closer and finally the other edges, until the card is empty. The lower edges are partly
hidden behind the troop bar and the buttons, so troops stand closer together there.

## When a battle ends

At the latest 90 seconds after the first troop; earlier when no new loot arrived for 22 seconds (not before
second 50) or when almost nothing is left. The loot gained so far is kept; ending early can cost stars.

## Most Loot

Before deploying, the app looks for gold and elixir storages on the zoomed out opponent base and deploys on
the one edge (top left, top right, bottom left or bottom right) closest to them. The log names the side
and how many storages were recognised;
`captures/last_loot.png` shows them marked. The recognition (`raidpilot/storages.onnx`) learned from a small
number of high Town Hall bases: unusual building skins or sceneries can be missed or mistaken. With fewer
than two recognised storages a random upper side is used.

## Hero abilities

With "Deploy Heroes Automatically" on, all heroes use their ability about 12 seconds after being placed;
the Grand Warden follows 5 seconds later.

## Rewards

Star bonus windows, snack packs and reward chests are handled when they appear: "Claim" and "Continue" are
pressed and chests are tapped open. This also happens when such a screen pops up right after "Battle". A
screen that offers to buy something is never claimed. The last reward screen is saved as
`captures/last_reward.png`.

## When something is not recognised

The **Log** tab says which step failed. Log file, settings and the latest pictures of an attack (folder
`captures`) are in `%APPDATA%\RaidPilot`.

## Updates

The app looks for a new version at the start and then every minute, fetches it in the background and
installs and starts it on its own as soon as the bot is not running: at once, or right after it stops.
A running bot is never interrupted; "Install version …" at the top installs earlier with a click.
**Check for Updates** on the **Settings** tab looks at once.

To publish one: push a new number in `raidpilot/version.py` to `main`. GitHub builds the installer and
the source package.

## Development

```
pip install -r requirements.txt pytest
python -m pytest                      # with pytest-xdist: python -m pytest -n 4
python tools/devserver.py --fake     # window in a browser: http://127.0.0.1:8765/?dev
```

Tests run against a simulated game (`tests/fakegame.py`), not against the real one.
