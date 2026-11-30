"""Where things are on the screen. All values are relative (0..1) to a 16:9 landscape picture and were
measured on a 1600x900 / 240 DPI MuMu Player instance with the English game."""

# name: (region x0, y0, x1, y1, accepted labels)
BUTTONS = {
    "home_battle": ((0.00, 0.88, 0.14, 1.00), ("Battle", "Attack!")),
    "home_build": ((0.86, 0.88, 1.00, 1.00), ("Build",)),
    "find_match": ((0.00, 0.35, 0.65, 0.98), ("Find a Match", "Find Match")),
    "army_attack": ((0.70, 0.80, 1.00, 0.98), ("Attack!", "Attack")),
    "next": ((0.76, 0.60, 1.00, 0.86), ("Next",)),
    "end_battle": ((0.00, 0.66, 0.20, 0.82), ("End Battle", "Surrender")),
    # multiplayer shows it at the bottom, practice battles a bit higher
    "return_home": ((0.36, 0.66, 0.66, 0.95), ("Return Home", "Return")),
    "okay": ((0.15, 0.40, 0.85, 0.95), ("Okay", "OK")),
    "cancel": ((0.15, 0.40, 0.85, 0.95), ("Cancel",)),
    "reload": ((0.10, 0.35, 0.90, 0.95), ("Reload Game", "Reload", "Try Again", "Retry")),
    # rewards: star bonus, snack packs and chests that cover the village after some attacks
    "claim": ((0.15, 0.40, 0.85, 0.95), ("Claim", "Claim Reward", "Claim All")),
    "continue": ((0.25, 0.72, 0.75, 0.98), ("Continue",)),
    "donate": ((0.00, 0.08, 0.45, 0.92), ("Donate",)),
}
# Buttons that never move: only their text line is read, which is many times faster than searching
SPOTS = {
    "home_battle": (0.025, 0.924, 0.110, 0.985),
    "home_build": (0.899, 0.924, 0.970, 0.983),
    "next": (0.890, 0.655, 0.975, 0.720),
    "end_battle": (0.019, 0.718, 0.128, 0.769),
    "find_match": (0.076, 0.684, 0.233, 0.747),
    "army_attack": (0.847, 0.858, 0.953, 0.918),
}
# Gold, elixir and dark elixir of the opponent
# Starts inside the coin icons: some layouts begin the digits further left, and a leading "1" is thin.
LOOT_ROWS = (  # narrow enough to leave out the "2x" decorations to the right
    (0.0385, 0.1175, 0.147, 0.1635),
    (0.0385, 0.1730, 0.147, 0.2190),
    (0.0385, 0.2310, 0.147, 0.2780),
)
# Orange area of the Battle button: darker when a window lies on top of the village
BATTLE_PATCH = (0.0125, 0.939, 0.031, 0.967)
# Hero cards: art is colourful while the hero waits and grey once the hero is on the field
HERO_ART = (0.860, 0.950)
HERO_BAR = (0.783, 0.826)     # the green health bar is somewhere in here (the selected card is raised)
WARDEN_SWITCH = (0.940, 0.975)  # only the Grand Warden has the ground/air switch at the bottom right
# Your own storages at the top right: gold, elixir (one line each)
STORAGE_ROWS = (
    (0.850, 0.027, 0.954, 0.078),
    (0.850, 0.096, 0.954, 0.147),
)
# These labels must match completely ("End Battle" is not "Battle")
EXACT = ("home_battle", "home_build", "claim")  # "Claimed" must not count either

REGIONS = {
    "loot": (0.00, 0.02, 0.30, 0.45),
    "result": (0.34, 0.36, 0.64, 0.68),
    "bonus": (0.66, 0.38, 0.86, 0.66),
    "home_storage": (0.76, 0.00, 1.00, 0.22),
    "player_name": (0.08, 0.05, 0.30, 0.10),
    "builders": (0.86, 0.72, 1.00, 0.82),
    "troop_bar": (0.00, 0.81, 1.00, 1.00),
    "popup": (0.10, 0.10, 0.90, 0.95),
    # walls: the list "Buildings & Heroes" at the right, the buttons of the selected wall, the confirm window
    "panel_title": (0.40, 0.00, 1.00, 0.09),
    "builder_list": (0.25, 0.07, 1.00, 0.89),
    "wall_buttons": (0.02, 0.86, 0.70, 1.00),
    "dialog_title": (0.15, 0.00, 0.85, 0.14),
    "confirm": (0.45, 0.74, 0.90, 0.96),
    "donate_popup": (0.20, 0.05, 0.98, 0.95),
}

POINTS = {
    "builder_menu": (0.922, 0.765),
    "chat_open": (0.036, 0.500),
    "chat_close": (0.385, 0.455),
    "close_window": (0.966, 0.090),
    "list_close": (0.983, 0.030),   # the X of the builder list
    "chest": (0.470, 0.560),
}

# Close buttons (red with a white cross) are only looked for in this upper part of the screen
CLOSE_BELOW = 0.45

# The village diamond when the map is zoomed out completely. The camera then always stands the same
# way: measured on many opponents, to the pixel.
CENTER = (873 / 1600, 460 / 900)
_LEFT, _TOP = (269 / 1600, CENTER[1]), (CENTER[0], 4 / 900)
_RIGHT, _BOTTOM = (1477 / 1600, CENTER[1]), (CENTER[0], 916 / 900)
# The four edges of the diamond: the border of the buildable ground
SIDES = {"tl": (_LEFT, _TOP), "tr": (_TOP, _RIGHT), "bl": (_LEFT, _BOTTOM), "br": (_RIGHT, _BOTTOM)}

# Areas with buttons or panels: troops are never tapped there
BLOCKED = (
    (0.00, 0.00, 0.17, 0.28),   # enemy name and loot
    (0.76, 0.00, 1.00, 0.22),   # own resources
    (0.435, 0.00, 0.565, 0.10), # battle timer
    (0.00, 0.69, 0.14, 0.81),   # End Battle
    (0.135, 0.70, 0.47, 0.81),  # Boost Army / Boost Heroes, later the hero equipment
    (0.81, 0.62, 1.00, 0.81),   # Next / damage
    (0.00, 0.80, 1.00, 1.00),   # troop bar
)

# Words that point to a purchase: such dialogs are never confirmed
PURCHASE_WORDS = ("gem", "gems", "buy", "purchase", "missing", "notenough", "needmore", "insufficient")
# A reward screen with one of these words is left alone: it could cost money
BUY_WORDS = ("buy", "purchase", "spend", "missing", "notenough", "needmore", "insufficient")
# The only texts a reward chest may show while it waits to be tapped
CHEST_WORDS = ("tap", "snackpack", "starbonus")
# Brightness of a reward scene: darker is a loading screen, brighter the clouds or the flash in between
CHEST_LIGHT = (35, 215)
OTHER_DEVICE_WORDS = ("anotherdevice", "otherdevice")
BREAK_WORDS = ("personalbreak", "takeabreak", "timeforabreak")


def blocked(x: float, y: float) -> bool:
    return any(x0 <= x <= x1 and y0 <= y <= y1 for x0, y0, x1, y1 in BLOCKED)


def along(side: str, t: float, depth: float) -> tuple:
    """The point at share t (0..1) of an edge, depth pixels (at 1600x900) outside the village."""
    (x1, y1), (x2, y2) = SIDES[side]
    ex, ey = (x2 - x1) * 1600, (y2 - y1) * 900
    nx, ny = ey, -ex  # at right angles to the edge ...
    if nx * ((x1 + x2) / 2 - CENTER[0]) * 1600 + ny * ((y1 + y2) / 2 - CENTER[1]) * 900 < 0:
        nx, ny = -nx, -ny  # ... pointing away from the middle
    length = (nx * nx + ny * ny) ** 0.5
    return (x1 + (x2 - x1) * t + nx / length * depth / 1600,
            y1 + (y2 - y1) * t + ny / length * depth / 900)


def path(side: str, depth: float) -> list:
    """The line depth pixels outside an edge, as far as troops can be tapped there: on the screen
    and not under a button."""
    points = (along(side, step / 240, depth) for step in range(241))
    return [(x, y) for x, y in points if 0.015 <= x <= 0.985 and 0.04 <= y <= 0.79 and not blocked(x, y)]

