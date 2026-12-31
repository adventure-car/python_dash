#!/usr/bin/env python3
"""
PYTHON DASH - a Geometry Dash style auto-runner with a level editor, in pygame
===============================================================================
Home screen:  PLAY   BUILD LEVELS (editor)   SKINS   SONGS (opens the songs folder)
              SETTINGS   QUIT      - and SIGN IN / SIGN UP in the top-left corner

Accounts
--------
  Accounts only work when python_dash.py is run from a shared online folder (a folder
  that Google Drive, Dropbox, OneDrive or iCloud syncs and that everyone who plays
  shares).  The game uses the folder it is in - there's nothing to set up.  Accounts
  (passwords only as salted hashes) and their progress live there, so names are unique
  for everyone and progress follows you to any computer.  Run from anywhere else, you
  can still play as Guest.  Bonus: put a new version in the folder and everyone has it.

The Python Dash server (optional)
--------------------------------
  Set SERVER_URL (below, or the PYTHON_DASH_SERVER environment variable) to the address
  of python_dash_server.py running on the owner's computer.  Then accounts live on the
  server and progress syncs to its SQLite database automatically every time the game
  saves, and U (upload) sends levels there for a mod to review; the ones
  they approve are put in the GitHub repo (levels/, or main_levels/ for main levels).

Main levels (mods only: the AugmentedMagic and AXO accounts)
-------------------------------------------------------------
  Signed in as a mod, a MAIN LEVELS button appears on the home screen.  It lists
  every main level - all the built-in ones (Neon Gauntlet, ...) plus any added through
  the main levels folder.  Rename them, change their difficulty, or hide built-ins.  To
  add a level, drop its .json into the folder (or onto that screen) and set it up.  The
  changes live in the shared online folder, so every player sees them.
  Main levels in the repo's main_levels/ folder (which only AXO and AugmentedMagic can
  change) are downloaded automatically and listed too.

Level select has four tabs (LEFT/RIGHT or click):
  Levels        the built-in levels
  Your Levels   levels you built in the editor        (~/.python_dash/levels/)
  Other Levels  level .json files from someone else   (~/.python_dash/other_levels/)
                - drag a .json onto the window to import it, or press O to open the folder
                - shown as "[Level Name] by [Author]" (the author's account name)
  All Levels    everything above
  Ranks         the official hardest-levels list (the Top 1 earns the Crown).  It is read
                from hardest_levels.json in the repo ("first" ... "twentieth": an
                "ingame:" or "online:" level each, blank spots skipped), so admins can
                re-rank without a new release; offline it falls back to the ranks built
                into this file.  Ranked online levels you don't have: ENTER downloads them.
  Online        levels in the repo, in three sections: BROWSE (all of them), NEWEST 20
                (the most recent uploads) and SEARCH (name, maker or description).
                B / N / F switch sections; DIFFICULTY (or T) opens a checklist: tick
                the ratings to show (none ticked = all) and sort easiest / hardest first.  Leaving a level you played from here brings
                you back to the same section, search and level.

Uploading your levels
---------------------
  MY ONLINE LEVELS (on the BUILD LEVELS screen, with a server) lists your levels that are
  online.  Change one's name or description, replace the level with a newer version of
  it, pick a song from the repo's music folder, or ask for a difficulty - a mod
  checks every change first.
  MY MAIN LEVELS is the same, for your levels that became main levels (their
  difficulty is set by a mod).
  Versions: an approved level is v1.0; a new version of the level itself adds 0.1 (or,
  marked as a major update, goes to the next whole number: v1.4 -> v2.0).  Name,
  description and song changes keep the version.  When a level you downloaded has a
  newer version online, the Online and Downloaded tabs say so and ask to download it.
  On the BUILD LEVELS (Your Levels) screen, press U to upload the selected level.  With a
  server (SERVER_URL) it goes there for a mod to review.  Otherwise it is
  sent into the shared online folder (PythonDashSubmissions/) as a request - an admin reviews
  it from the MAIN LEVELS screen and adds the good ones.  Needs sign-in.

Requirements:  pip install pygame-ce     (plain pygame works too if it installs)
Run:           python python_dash.py

Playing
-------
  SPACE / UP / W / left mouse   the one-button action (jump, thrust, flip...)
  P  practice mode (respawn at last portal) / normal      H  hitboxes
  R  restart      TAB  settings      ESC  back
  1-9  warp to a checkpoint - 1 is the second one, R restarts  (only if "Level warping"
       is enabled in Settings).  Checkpoints: the start and each mode portal
  Practice mode respawns you at the last mode portal you passed.  A CHECKPOINT placed in
  a portal's column (editor, PORTALS tab - invisible in play) sets where you appear
  there instead of the portal's usual spot
  Every game mode has a floor AND a ceiling.  The ceiling is 1 block above the highest
  object in the level (never lower than 9 blocks); tall levels scroll up and down.
  Coins: grab them and FINISH the level in normal mode to keep them.

Fullscreen:  click the button in the top-right corner of any menu or the editor, or use
F11, Alt/Option+Enter or Ctrl/Cmd+F from any screen (also in Settings).  The game is drawn
at 960x540 and scaled to fit, so you can also resize the window freely.

Settings (home screen, or TAB while playing)
--------------------------------------------
  Account             shows who's signed in (ENTER signs in / out)
  Default game mode   NORMAL or PRACTICE when a level starts
  Wave controls       CLICK = each click switches direction, HOLD = hold to go up
  Music               play the songs attached to levels
  Noclip, level warping, hitboxes, FPS counter and fullscreen.
  An attempt that uses noclip or warping is "assisted": it never counts toward
  your best %, coins or completion.  Practice mode and editor playtests never count.

Game modes
----------
  Cube    hold/tap to jump (auto-rejumps while held, like GD)
  Ship    hold to rise, release to fall
  Ball    tap to flip gravity (only while touching a surface)
  UFO     tap for a small mid-air hop
  Wave    tap to switch direction (or hold to rise - see Settings).  Dies on ramps too.
  Robot   tap to jump, HOLD to jump higher (variable height)
  Spider  tap to teleport to the opposite surface
  Swing   tap to flip gravity at any time (swing copter)
Extras (all trigger just by touching them - no button needed, in EVERY mode):
  yellow pad / yellow orb   bounce you up        blue pad / blue orb  slam you down
  pink pad / pink orb       a weaker bounce      red pad / red orb    a stronger bounce
  green dash orb            fly straight ahead while you hold (magenta: flips gravity first)
  orange pad / orange orb   flip gravity         purple pad / purple orb  teleport to the
                                                 opposite surface, like a spider click
  click pads / click orbs   the same pads and orbs, but they only work if you click on them
  upside-down pads          the same pads, on the ceiling side - for flipped gravity
  gravity portals  flip gravity      speed portals  0.8x 1x 1.25x 1.5x 1.8x
  symmetry portal  a second you on the other side (same mode, inverse gravity) - the
                   unsymmetry portal ends it; if either of you crashes, you crash
  slopes           45-degree (1x1), gentle 1:2 (2 wide) and steep 2:1 (2 tall), facing any
                   way - run up / down them (deadly to the wave)
  spikes           pointing up, down, left or right
  mini wave portal the wave, but smaller and twice as steep

Level editor
------------
  LAYER BG > THEME sets the level's background; select an area first to give just that
  part (any columns and rows) its own background, like WATER SURFACE.
  The palette has tabs:  OBJECTS  SLOPES  PADS  ORBS  CLICK PADS  UPSIDE PADS  CLICK ORBS
                         PORTALS  SPEED  TRIGGERS (move, reveal, lights, particle,
                         pulse, rotate, count, camera: zoom 0.1-2 / shift the view,
                         grow: make a group bigger / smaller - hitboxes too,
                         lock: a group moves along with you, shake: the camera, the
                         whole screen or a group; camera triggers can also rotate)
  SETUP (OBJECTS tab): click a pad or orb - or select some and press O - to set it up:
  an infinite orb (works every time you touch it), no / custom particles, and its
  rotation.  , and . turn the pad / orb under the mouse (or the selected ones) 15 degrees
  - a dash orb dashes the way it points (up to 75 degrees up or down).
  D BLOCK (OBJECTS tab): click a block or slope to put a D block on it - the wave
  slides along it like the floor / ceiling instead of dying (it still dies flying into
  its side, and spikes still kill).  Invisible in play; a "D" badge in the editor.
  Right click with the D BLOCK tool takes it off again.
  Text boxes: UP/DOWN sets the size (0.5-4x), TAB puts it in front of the player
  (the foreground layer has a TEXT tool too).
  (every pad and orb has an invisible "I-" version)
  (TAB / Shift+TAB)
  Left click / drag   place            Right click / drag  erase
  1-8  tool in the tab's first row     Shift+1-8  second row
  V  select tool: drag an area, then
       Ctrl/Cmd+C copy   Ctrl/Cmd+X cut   Ctrl/Cmd+V paste (click where it goes)
       Ctrl/Cmd+D duplicate   DELETE remove   G put it in the current group
  DELETE / BACKSPACE with nothing selected deletes the object under the mouse.
  E  eraser       B / "LAYER"  switch layer: main -> background -> foreground (the
                  decoration layers never collide; foreground is drawn over the player)
  I / "INVIS"  what you place is invisible while playing (blocks, spikes, slopes, pads,
       orbs) - with a selection, hides / shows the selected objects instead
  [ ]  change the current group (new objects go in it)  - or click GROUP
  SONGS  pick the level's song from your songs folder (SPACE previews it).  The
         SONGS button on the home screen opens that folder - drop .mp3 / .ogg / .wav
         files in it.  You can also drag a song onto the editor window.
         M previews the level's song from the screen position.
  Triggers fire when the player passes their column; click one to edit it:
    MOVE     moves a group (blocks, time, easing)
    REVEAL   makes a group appear (it starts hidden) - or hide it
    LIGHT    flicker on, flicker off, close circle, open circle
    PARTICLE a burst (or stream) of particles at the trigger or the player
    PULSE    flashes the whole screen, or one group, a palette colour
    ROTATE   spins a group around its own middle (or around another group)
    COUNT    adds to a counter when you pass it, when you click as you pass it (inside
             its box, if it has one), or for every click after it (up to a click
             limit); when the counter reaches the target a group appears / disappears,
             or it runs every trigger whose "Run by count ID" is that number
  Any trigger can have a BOX (width x height): then it only fires if you go through the
  box instead of when you pass its column - good for hidden coin paths.
  TEXT  click a cell and type - text boxes can be in groups too.
  Mouse wheel, A/D or LEFT/RIGHT scroll       Ctrl/Cmd+Z undo, Ctrl/Cmd+Y redo
  Levels can be built up to 108 blocks high: W/S, UP/DOWN, PAGE UP/DOWN or Shift+wheel
  scroll up and down (HOME goes back to the start).
  Ctrl/Cmd+S save    P playtest from the start    Shift+P / "PLAY HERE" from the screen
  The first 6 columns are a safe start zone.  Mode portals split the level into
  sections; the "START" button picks the first section's mode.
Levels are saved as JSON in ~/.python_dash/levels/ and show up in PLAY.  EXPORT puts a
copy on your Desktop that carries your account name; a song that isn't in the repo's
music folder is saved next to it (drag the .json in and the song comes with it).

Adding built-in levels
----------------------
Write a builder function (see build_warm_up) and add a LevelDef to LEVELS.
Run  python verify_levels.py  to have a solver check every level is beatable
(it also accepts a path to a custom level .json file).
"""
import base64
import bisect
import copy
import hashlib
import hmac
import json
import math
import os
import random
import subprocess
import sys
import threading
import time
import urllib.error
import urllib.parse
import urllib.request
from collections import defaultdict, deque
import datetime

import pygame

def run_bg(target, *args):
    """Do some slow work (downloads...) on a background thread, so the game never
    freezes while it waits."""
    threading.Thread(target=target, args=args, daemon=True).start()


def net_request(method, url, data=None, headers=None, timeout=15):
    """One web request: (status, body bytes).  An error status comes back as a status,
    not an exception; no connection at all raises OSError."""
    headers = dict(headers or {})
    req = urllib.request.Request(url, data=data, headers=headers, method=method)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status, r.read()
    except urllib.error.HTTPError as ex:
        try:
            return ex.code, ex.read()
        except Exception:
            return ex.code, b""

# --------------------------------------------------------------------------
# Constants
# --------------------------------------------------------------------------
GAME_VERSION = "1.0.0"      # shown on the home screen, the pause menu and the launcher
MAX_COINS = 5               # coins one level can have (more are left out when it loads)
W, H = 960, 540
FPS = 60
B = 40                      # block size in pixels
FLOOR = 440                 # y of the ground surface
CEIL = 40                   # y of the ceiling surface (corridor modes)
ROWS = (FLOOR - CEIL) // B  # 10 rows in a corridor
SPEED = 7.0                 # horizontal px per frame (all modes, 1x speed)
CAM_OFFSET = 260            # player's x position on screen
STEP_TOL = 7                # px of forgiveness when clipping block corners
WAVE_ANIM_FRAMES = 30        # the wave animation setting: a turn lasts 0.5 s
BUFFER_FRAMES = 6           # input buffer for click-style modes
ORB_RADIUS = 36             # how close you must be to an orb to use it
DESC_MAX = 80                # longest level description
NAME_MAX = 28
SAFE_COLS = 6               # editor: columns at the start where nothing can be placed
MAX_COLS = 1500             # editor: maximum level length in blocks
EDIT_ROWS = 108             # editor: how high a level can be built (rows above the floor)
MIN_CEIL_ROWS = 9           # playing: the ceiling is never lower than this many blocks

# physics tuning ------------------------------------------------------------
CUBE_G, CUBE_JUMP, CUBE_MAXFALL = 1.1, 13.3, 20
ROBOT_G, ROBOT_V, ROBOT_HOLD, ROBOT_MAXFALL = 1.1, 8.0, 16, 18
BALL_G, BALL_MAXFALL = 1.4, 18
UFO_G, UFO_HOP, UFO_MAXFALL = 0.75, 9.5, 10
SHIP_UP, SHIP_DOWN, SHIP_MAX = 0.85, 0.55, 8
SPIDER_G, SPIDER_MAXFALL = 1.5, 18
SWING_A, SWING_MAX = 0.75, 8.5
PAD_V, ORB_V, DORB_V = 16.0, 12.5, 14.0
DPAD_V = 16.0                 # a down pad slams you toward the floor
GRAV_KICK = 7.0               # gravity pads / orbs: the push toward the new gravity
# What each pad / orb does: (effect, power).  Effects:
#   up      bounce away from gravity (yellow normal, pink weaker, red stronger)
#   down    slam toward gravity (blue)
#   grav    flip gravity and push you toward the new floor (orange)
#   spider  teleport to the opposite surface, like a spider click (purple)
#   dash / gdash   fly straight ahead while you hold (green; magenta flips gravity)
PAD_FX = {"pad": ("up", PAD_V), "ppad": ("up", 11.5), "rpad": ("up", 20.5),
          "dpad": ("down", DPAD_V), "gpad": ("grav", GRAV_KICK), "spad": ("spider", 0)}
ORB_FX = {"orb": ("up", ORB_V), "porb": ("up", 9.0), "rorb": ("up", 16.0),
          "dorb": ("down", DORB_V), "gorb": ("grav", GRAV_KICK), "sorb": ("spider", 0),
          "dashorb": ("dash", 0), "gdashorb": ("gdash", 0),
          "grorb": ("flip", 0)}         # green orb: flips gravity only (momentum kept)
# Click pads / orbs: the same pads and orbs, but they only work if you click while
# touching them.  Upside-down pads ("..._u") work just like the normal ones but sit on
# the other side of their cell, drawn flipped - for when gravity is upside down.
CLICK_PADS = {"c" + k: k for k in PAD_FX}           # "cpad" -> "pad", ...
CLICK_ORBS = {"c" + k: k for k in ORB_FX}           # "corb" -> "orb", ...
_PLAIN_PADS = list(PAD_FX) + list(CLICK_PADS)
UPSIDE_PADS = {k + "_u": k for k in _PLAIN_PADS}     # "pad_u" -> "pad", "cpad_u" -> "cpad"
UP_PADS = ("pad", "ppad", "rpad")
PADS = tuple(_PLAIN_PADS) + tuple(UPSIDE_PADS)
CLICK_KINDS = (set(CLICK_PADS) | set(CLICK_ORBS)
               | {k for k, b in UPSIDE_PADS.items() if b in CLICK_PADS})
UP_ORBS = ("orb", "porb", "rorb")
DASH_ORBS = ("dashorb", "gdashorb")       # green dash orb / magenta (gravity-flipping) one
ORBS = tuple(ORB_FX) + tuple(CLICK_ORBS)
PAD_ORB_COLOR = {"pad": (255, 230, 40), "orb": (255, 230, 40),
                 "ppad": (255, 120, 220), "porb": (255, 120, 220),
                 "rpad": (255, 70, 70), "rorb": (255, 70, 70),
                 "dpad": (80, 140, 255), "dorb": (80, 140, 255),
                 "gpad": (255, 150, 40), "gorb": (255, 150, 40),
                 "spad": (175, 95, 255), "sorb": (175, 95, 255),
                 "dashorb": (80, 255, 130), "gdashorb": (255, 80, 255),
                 "grorb": (40, 200, 70)}
for _c, _b in list(CLICK_PADS.items()) + list(CLICK_ORBS.items()):
    PAD_ORB_COLOR[_c] = PAD_ORB_COLOR[_b]
for _u, _b in UPSIDE_PADS.items():
    PAD_ORB_COLOR[_u] = PAD_ORB_COLOR[_b]


def pad_base(kind):
    """The plain pad a pad works like ("cgpad_u" -> "gpad")."""
    kind = UPSIDE_PADS.get(kind, kind)
    return CLICK_PADS.get(kind, kind)


def orb_base(kind):
    """The plain orb an orb works like ("cgorb" -> "gorb")."""
    return CLICK_ORBS.get(kind, kind)


def pad_on_top(kind):
    """True for pads that sit on the top of their cell: the blue pad, and the upside-down
    versions of all the others."""
    return (pad_base(kind) == "dpad") != (kind in UPSIDE_PADS)


# Invisible blocks, spikes and slopes: their colour slot + INVISIBLE (so they keep
# their colour).  Pads and orbs use their "flip" flag for invisible instead.
INVISIBLE = 100
DASH_MIN, DASH_MAX = 18, 120  # frames a dash lasts: at least DASH_MIN, longer while held
SPEED_VALUES = (0.8, 1.0, 1.25, 1.5, 1.8)      # speed portal multipliers
SPEED_COLOR = {0.8: (255, 170, 60), 1.0: (80, 170, 255), 1.25: (90, 230, 120),
               1.5: (255, 90, 200), 1.8: (255, 80, 80)}

MODE_ORDER = ["cube", "ship", "ball", "ufo", "wave", "robot", "spider", "swing"]
# hitbox sizes (all even numbers so landing positions stay on whole pixels)
SIZE = {
    "cube": (36, 36), "ship": (40, 26), "ball": (36, 36), "ufo": (38, 28),
    "wave": (14, 14), "robot": (32, 40), "spider": (36, 32), "swing": (38, 28),
}
CEIL_MODES = set(MODE_ORDER)        # every mode has a ceiling now
FLIPPABLE = {"ship", "ufo", "robot", "spider", "swing"}   # sprite flips with gravity

BG = {
    "cube": (18, 36, 92), "ship": (70, 24, 90), "ball": (92, 34, 30),
    "ufo": (22, 70, 72), "wave": (20, 30, 110), "robot": (80, 62, 22),
    "spider": (62, 18, 52), "swing": (24, 82, 40), "miniwave": (26, 22, 96),
}
ACCENT = {
    "cube": (70, 200, 255), "ship": (230, 110, 255), "ball": (255, 130, 80),
    "ufo": (90, 255, 220), "wave": (110, 150, 255), "robot": (255, 210, 80),
    "spider": (255, 90, 190), "swing": (120, 255, 120), "miniwave": (170, 130, 255),
}
PORTAL_MODES = MODE_ORDER + ["miniwave"]     # "miniwave" = the wave, small and twice as steep
MINI_WAVE_SIZE = (10, 10)
DIFF_COLOR = {
    "TEST": (120, 200, 255), "EASY": (90, 230, 120), "NORMAL": (255, 220, 70),
    "HARD": (255, 140, 60), "INSANE": (255, 70, 90), "CUSTOM": (200, 160, 255),
    "OTHER": (120, 230, 200), "DEMON": (255, 40, 40),
    "AUTO": (255, 190, 110), "UNRATED": (150, 155, 185),
}
PRIMARY = (90, 245, 120)
SECONDARY = (60, 200, 255)
INK = (10, 10, 20)

DATA_DIR = os.path.join(os.path.expanduser("~"), ".python_dash")
LEVEL_DIR = os.path.join(DATA_DIR, "levels")
SAVE_PATH = os.path.join(DATA_DIR, "save.json")              # guest progress + settings
ACCOUNTS_PATH = os.path.join(DATA_DIR, "accounts.json")   # names + password hashes
ACCOUNT_DIR = os.path.join(DATA_DIR, "accounts")          # one progress file per account
ACCOUNT_NAME_MIN, ACCOUNT_NAME_MAX, PASSWORD_MIN = 3, 16, 4
# --------------------------------------------------------------------------
# The shared online folder.  Accounts (and the main levels) only work when this game
# file is run from a folder that Google Drive, Dropbox, OneDrive or iCloud syncs: the
# game uses the folder it is sitting in, so nobody ever has to type a path.
# --------------------------------------------------------------------------
GAME_DIR = os.path.dirname(os.path.abspath(__file__))
ONLINE_MARKERS = ("google drive", "googledrive", "my drive", "shared drives", "dropbox",
                  "onedrive", "cloudstorage", "icloud", "mobile documents", "box sync", "pcloud")


def in_online_folder(path):
    p = path.replace("\\", "/").lower()
    return any(m in p for m in ONLINE_MARKERS)


SHARED_DIR = (os.environ.get("PYTHON_DASH_SHARED")          # (for testing)
              or (GAME_DIR if in_online_folder(GAME_DIR) else None))
MAIN_DIR = (os.path.join(SHARED_DIR, "PythonDashMainLevels") if SHARED_DIR
            else os.path.join(DATA_DIR, "main_levels"))     # levels promoted to main levels
MAIN_META = os.path.join(MAIN_DIR, "_main_levels.json")   # names, difficulties, hidden
SUBMIT_DIR = (os.path.join(SHARED_DIR, "PythonDashSubmissions") if SHARED_DIR
              else None)                                  # in-game level upload requests
ADMIN_ACCOUNTS = {"augmentedmagic", "axo"}                # the mods: who can manage main levels
MAIN_DIFFICULTIES = ["AUTO", "TEST", "EASY", "NORMAL", "HARD", "INSANE", "DEMON"]
DEMON_KINDS = ["EASY", "NORMAL", "HARD", "INSANE"]   # "hard-demon" = a DEMON, kind HARD


def parse_difficulty(text):
    """"hard-demon" -> ("DEMON", "HARD");  "demon" -> ("DEMON", "");  "insane" ->
    ("INSANE", "").  (Capitals, "_" or a space instead of "-" don't matter.)"""
    t = str(text or "").strip().upper().replace("_", "-").replace(" ", "-")
    head, sep, tail = t.rpartition("-")
    head = "NORMAL" if head == "MEDIUM" else head        # ("medium-demon" works too)
    if sep and tail == "DEMON" and head in DEMON_KINDS:
        return "DEMON", head
    return t, ""


def difficulty_text(base, kind=""):
    """How a rating is written in a level file: ("DEMON", "HARD") -> "HARD-DEMON"."""
    return "%s-DEMON" % kind if base == "DEMON" and kind in DEMON_KINDS else base


def difficulty_label(base, kind=""):
    """How a rating is shown: ("DEMON", "HARD") -> "HARD DEMON"."""
    return "%s DEMON" % kind if base == "DEMON" and kind in DEMON_KINDS else base
DIFF_ORDER = ["AUTO", "TEST", "EASY", "NORMAL", "HARD", "INSANE", "DEMON"]
# AUTO = the level plays itself: it can be finished without pressing anything.  The game
# works that out by itself (see plays_itself) - and an admin can also rate a level AUTO.
OTHER_DIR = os.path.join(DATA_DIR, "downloaded_levels")  # levels made by someone else
OLD_OTHER_DIR = os.path.join(DATA_DIR, "other_levels")    # (its name before)
REPO = "adventure-car/python_dash"                         # online levels + music live here
REPO_BRANCH = "main"
# --------------------------------------------------------------------------
# The Python Dash server (python_dash_server.py, run on the owner's computer).
# Put its  here, e.g. "http://203.0.113.7:8765" - or set the PYTHON_DASH_SERVER
# environment variable.  When it is set:
#   * accounts (sign in / sign up) live on the server, and progress syncs to it
#     automatically (its SQLite database), so it follows you to any computer
#   * U (upload) on the BUILD LEVELS screen sends the level to the server, where
#     AXO or AugmentedMagic review it; approved levels go into the GitHub repo
# Left empty, the game works as before (shared online folder, or Guest only).
#
# BACKUP_SERVER_URLS: where the game goes instead when SERVER_URL is off or switched OFF
# on its review page (e.g. a future
# AWS server: ["http://AWS-ADDRESS:8765"]).  It tries them in order and comes back to
# SERVER_URL once that is on again.  The PYTHON_DASH_BACKUP_SERVERS environment variable
# (comma separated) works too.  Moving to AWS for good = put its address in SERVER_URL.
# --------------------------------------------------------------------------
SERVER_URL = (os.environ.get("PYTHON_DASH_SERVER")
              or "http://publicip:8765").strip().rstrip("/")  # the host's computer
# The host's computer on its own network (for players on the same Wi-Fi, whose router
# may not loop the public address back).  Add the AWS server here when there is one.
BACKUP_SERVER_URLS = ["http://ip:8765"]
BACKUP_SERVER_URLS += [u for u in (os.environ.get("PYTHON_DASH_BACKUP_SERVERS") or "")
                       .split(",") if u.strip()]
# The server on THIS computer (the host's) is always tried last, so the host's game
# connects even without SERVER_URL.  On anyone else's computer nothing answers there and
# it's skipped straight away.
LOCAL_SERVER_URL = "http://127.0.0.1:8765"
SERVER_URLS = [u.strip().rstrip("/") for u in [SERVER_URL] + BACKUP_SERVER_URLS
               + [LOCAL_SERVER_URL] if u and u.strip()]
SERVER_URLS = list(dict.fromkeys(SERVER_URLS))       # (no repeats, order kept)


def _local_server_up():
    try:
        with urllib.request.urlopen(LOCAL_SERVER_URL + "/api/status", timeout=0.5) as r:
            return bool(json.loads(r.read().decode("utf-8")).get("ok"))
    except Exception:
        return False


# Server accounts are used when a server is set up above, or one runs on this computer.
SERVER_ON = bool(SERVER_URL or BACKUP_SERVER_URLS) or _local_server_up()
# A touch screen without a keyboard (a phone or tablet): the web version sets this.  The
# game also notices touches by itself (Game.touch_seen).
TOUCH_SCREEN = False
OLD_SAVE_PATH = os.path.join(os.path.expanduser("~"), ".dash_test_course.json")
MUSIC_DIR = os.path.join(DATA_DIR, "music")          # songs attached to levels
MUSIC_EXTS = (".mp3", ".ogg", ".wav", ".flac", ".opus")

# object kinds -------------------------------------------------------------
# slopes: "ramp" = 1x1 (45 degrees), "gramp" = gentle 2 wide x 1 tall (slope 1/2),
# "sramp" = steep 1 wide x 2 tall (slope 2).  _tl/_tr = ceiling slopes, _bl/_br = floor.
RAMP_SIZES = {"ramp": (1, 1), "gramp": (2, 1), "sramp": (1, 2)}
RAMPS = tuple(p + "_" + d for p in RAMP_SIZES for d in ("tl", "tr", "bl", "br"))
FLOOR_RAMPS = {k for k in RAMPS if k.endswith(("_bl", "_br"))}   # solid BELOW the slope
SIDE_SPIKES = ("spike_l", "spike_r")                    # spikes pointing left / right
SOLID = {"block"} | set(RAMPS)
# Symmetry / unsymmetry portals start / end dual mode: a second player on the other side,
# in the same game mode with inverse gravity.  Checkpoints are where practice mode
# respawns you and where warping (1-9) takes you.  These are placed like other objects
# but never touch anything.
DUAL_PORTALS = ("dual_on", "dual_off")
MARKERS = {"grav", "speed", "checkpoint"} | set(DUAL_PORTALS)   # (no part in the ceiling)
CELL_KINDS = ({"block", "spike", "coin", "checkpoint"} | set(PADS) | set(ORBS) | set(RAMPS)
              | set(SIDE_SPIKES) | set(DUAL_PORTALS))
BG_KINDS = {"block", "spike"} | set(RAMPS) | set(SIDE_SPIKES)  # background (decoration)
SPIKES = {"spike"} | set(SIDE_SPIKES)
LIGHT_EFFECTS = ("flicker_on", "flicker_off", "close_circle", "open_circle")
LIGHT_NAMES = {"flicker_on": "Flicker on", "flicker_off": "Flicker off",
               "close_circle": "Close circle", "open_circle": "Open circle"}
COUNTER_MAX = 99             # count triggers: item ids 1-99
PASS_CLICK_FRAMES = 6        # "click as you pass it": how early / late the click can be
TEXT_MAX = 60
# colour slots for objects (main and background layer).  An object stores a slot
# number: 0 = automatic (the game mode's colour), 1-10 = the level's own palette,
# which can be edited in the editor (EDIT COLOUR) and is saved with the level.
DEFAULT_PALETTE = [(240, 240, 250), (255, 90, 90), (255, 160, 60), (255, 225, 80),
                   (100, 230, 120), (70, 220, 230), (80, 130, 255), (170, 100, 255),
                   (255, 120, 200), (60, 60, 80)]
COLOR_SLOTS = len(DEFAULT_PALETTE) + 1           # "auto" + 10 colours
BG_COLORS = [None] + DEFAULT_PALETTE             # (kept for older code paths)
COLORABLE = {"block", "spike"} | set(RAMPS) | set(SIDE_SPIKES)  # kinds that take a colour
THEMES = [("", "NORMAL"), ("underwater", "UNDERWATER"), ("ocean", "OCEAN"), ("city", "CITY"),
          ("crystal", "CRYSTAL"), ("backyard", "BACKYARD"), ("surface", "WATER SURFACE"),
          ("vault", "GOLD VAULT"), ("winter", "WINTER"), ("spring", "SPRING"),
          ("summer", "SUMMER"), ("fall", "FALL")]
# The GOLD VAULT theme also turns a level's colours gold (when it is the whole level's
# theme): background, floor and ceiling lines, and every object left on "auto" colour.
VAULT_BG = (44, 30, 10)
VAULT_GOLD = (255, 200, 60)
# Background areas: part of a level (columns c0-c1, rows r0-r1) can have its own theme.
ZONES_MAX = 200
GROUP_MAX = 999




# --------------------------------------------------------------------------
# Level objects
# --------------------------------------------------------------------------
class Obj:
    """A level object living in one grid cell.  For pads and orbs the `flip` flag
    means "invisible" (it still works, you just can't see it while playing).
    `group` (0 = none) lets move / reveal triggers act on it; ox/oy is how far a
    move trigger has pushed it (pixels) and `hidden` is set by reveal triggers."""
    __slots__ = ("kind", "col", "row", "flip", "up", "val", "rect", "base", "group",
                 "ox", "oy", "hidden", "color", "ang", "base_kind", "scale", "dmark",
                 "opts")

    def __init__(self, kind, col, row=0, flip=False, up=False, val=1.0, group=0, color=0):
        self.kind, self.col, self.row, self.flip, self.up = kind, col, row, flip, up
        self.val = val
        self.group = group
        self.color = color          # colour slot: 0 = auto, 1-10 = the level's palette
        self.scale = 1.0            # grow / shrink triggers (its picture and hitbox)
        self.dmark = False          # a D block is on it: the wave slides along it
        self.opts = None            # pads / orbs: its setup (infinite, particles) or None
        self.ox = self.oy = 0.0
        self.ang = 0.0              # degrees, set by rotate triggers (counter-clockwise)
        self.base_kind = kind
        self.hidden = False
        x = col * B
        y = FLOOR - (row + 1) * B
        if kind == "block":
            self.rect = pygame.Rect(x, y, B, B)
        elif kind in RAMPS:        # slopes can cover 2x1 or 1x2 cells (anchored bottom-left)
            w, h = ramp_size(kind)
            self.rect = pygame.Rect(x, y - (h - 1) * B, w * B, h * B)
        elif kind == "spike":      # forgiving, GD-style small hitbox
            self.rect = pygame.Rect(x + 13, y + (0 if flip else 14), 14, 26)
        elif kind == "spike_r":    # base on the left, point to the right
            self.rect = pygame.Rect(x, y + 13, 26, 14)
        elif kind == "spike_l":    # base on the right, point to the left
            self.rect = pygame.Rect(x + 14, y + 13, 26, 14)
        elif kind in PADS and kind in CLICK_KINDS:   # click pads: anywhere in the cell
            self.rect = pygame.Rect(x + 2, y, B - 4, B)
        elif kind in PADS and not pad_on_top(kind):   # sits on the bottom of its cell
            self.rect = pygame.Rect(x + 2, y + B - 10, B - 4, 10)
        elif kind in PADS:         # sits on the top of its cell
            self.rect = pygame.Rect(x + 2, y, B - 4, 10)
        elif kind in ORBS:
            self.rect = pygame.Rect(x + 6, y + 6, 28, 28)
        elif kind == "coin":
            self.rect = pygame.Rect(x + 6, y + 6, 28, 28)
        elif kind in ("grav", "speed") or kind in DUAL_PORTALS:      # full-height portals
            self.rect = pygame.Rect(x + 14, CEIL, 12, FLOOR - CEIL)
        elif kind == "checkpoint":
            self.rect = pygame.Rect(x + 10, y, 20, B)
        else:
            raise ValueError(kind)
        self.base = self.rect

    def shift(self, ox, oy):
        self.ox, self.oy = ox, oy
        if not self.ang:
            self.kind = self.base_kind
            self.rect = self.base.move(int(round(ox)), int(round(oy)))
        else:
            # rotated by a rotate trigger: the hitbox follows the nearest quarter turn
            q = int(round(self.ang / 90.0)) % 4
            b = self.base
            w, h = (b.h, b.w) if q % 2 else (b.w, b.h)
            self.kind = rotated_kind(self.base_kind, q)
            r = pygame.Rect(0, 0, w, h)
            r.center = (b.centerx + int(round(ox)), b.centery + int(round(oy)))
            self.rect = r
        if self.scale != 1.0:          # grow / shrink trigger: the hitbox grows / shrinks
            k = self.scale             # with the picture, around the middle of its cell
            cx = self.col * B + B / 2 + ox
            cy = FLOOR - (self.row + 1) * B + B / 2 + oy
            r = self.rect
            self.rect = pygame.Rect(int(round(cx + (r.x - cx) * k)),
                                    int(round(cy + (r.y - cy) * k)),
                                    max(1, int(round(r.w * k))), max(1, int(round(r.h * k))))

    def turn(self, dang, px, py):
        """Rotate this object by dang degrees (counter-clockwise) around (px, py)."""
        cx = self.base.centerx + self.ox - px
        cy = self.base.centery + self.oy - py
        a = math.radians(dang)
        ca, sa = math.cos(a), math.sin(a)
        nx, ny = cx * ca + cy * sa, -cx * sa + cy * ca     # (screen y points down)
        self.ang = (self.ang + dang) % 360.0
        if abs(self.ang) < 1e-6 or abs(self.ang - 360.0) < 1e-6:
            self.ang = 0.0
        self.shift(self.ox + nx - cx, self.oy + ny - cy)


_CCW = {"br": "tr", "tr": "tl", "tl": "bl", "bl": "br"}


def rotated_kind(kind, quarter_turns):
    """The slope kind you get turning `kind` by a number of 90-degree steps (counter-
    clockwise).  A 2-wide gentle slope turned sideways becomes a 2-tall steep one."""
    if kind not in RAMPS or not quarter_turns % 4:
        return kind
    size, d = kind.split("_")
    for _ in range(quarter_turns % 4):
        d = _CCW[d]
        if size != "ramp":
            size = "sramp" if size == "gramp" else "gramp"
    return size + "_" + d


TEXT_SIZES = (0.5, 4.0)     # smallest / biggest text size (1 = normal)


def text_parts(v):
    """A level file's text entry (text, group[, size[, front]]) -> all four."""
    size = float(v[2]) if len(v) > 2 else 1.0
    return v[0], v[1], max(TEXT_SIZES[0], min(TEXT_SIZES[1], size)), \
        bool(v[3]) if len(v) > 3 else False


class TextObj:
    """A text box.  Never collides; can be moved / revealed through its group."""
    __slots__ = ("col", "row", "text", "group", "ox", "oy", "hidden", "size", "front",
                 "scale")

    def __init__(self, col, row, text, group=0, size=1.0, front=False):
        self.col, self.row, self.text, self.group = col, row, text, group
        self.ox = self.oy = 0.0
        self.hidden = False
        self.size = size            # its size (1 = normal) - set in the editor
        self.front = front          # drawn in front of the player (foreground)
        self.scale = 1.0            # grow / shrink triggers (on top of size)

    def shift(self, ox, oy):
        self.ox, self.oy = ox, oy

    def turn(self, dang, px, py):
        cx = self.col * B + B / 2 + self.ox - px
        cy = FLOOR - (self.row + 1) * B + B / 2 + self.oy - py
        a = math.radians(dang)
        nx = cx * math.cos(a) + cy * math.sin(a)
        ny = -cx * math.sin(a) + cy * math.cos(a)
        self.shift(self.ox + nx - cx, self.oy + ny - cy)


def ramp_size(kind):
    """(width, height) in cells of a slope kind like "gramp_br"."""
    return RAMP_SIZES[kind.split("_")[0]]


def ramp_span(o, left, right):
    """Surface of a slope under/over the horizontal span [left, right]:
    returns (is_floor_ramp, y).  For floor slopes y is the HIGHEST point of the slope
    inside the span, for ceiling slopes the LOWEST.  Works for any width/height."""
    r = o.rect
    a = max(left, r.left)
    b = min(right, r.right)
    k = o.kind[-2:]
    s = r.h / r.w                        # rise per pixel
    if k == "br":                        # uphill  /
        return True, r.bottom - (b - r.left) * s
    if k == "bl":                        # downhill \
        return True, r.top + (a - r.left) * s
    if k == "tl":                        # ceiling, low on the left
        return False, r.bottom - (a - r.left) * s
    return False, r.top + (b - r.left) * s   # tr: ceiling, low on the right


def ramp_steepness(kind):
    w, h = ramp_size(kind)
    return h / w


def ramp_points(kind, x, y, w=B, h=None):
    """Polygon of a slope whose bounding box has its top-left corner at (x, y)."""
    h = w if h is None else h
    tl, tr, bl, br = (x, y), (x + w, y), (x, y + h), (x + w, y + h)
    return {"tl": [tl, tr, bl], "tr": [tl, tr, br],
            "bl": [tl, bl, br], "br": [tr, br, bl]}[kind[-2:]]


def spike_points(kind, x, y, flip=False):
    """Polygon of a spike in the cell whose top-left corner is (x, y)."""
    if kind == "spike_r":
        return [(x, y), (x + B, y + B / 2), (x, y + B)]
    if kind == "spike_l":
        return [(x + B, y), (x, y + B / 2), (x + B, y + B)]
    if flip:
        return [(x, y), (x + B / 2, y + B), (x + B, y)]
    return [(x, y + B), (x + B / 2, y), (x + B, y + B)]


def solid_hit(o, r):
    """(top_pen, bot_pen) if solid object o overlaps rect r, else None.
    top_pen = how far r must move up to clear it, bot_pen = how far down."""
    orc = o.rect
    if o.kind == "block":
        if not r.colliderect(orc):
            return None
        return r.bottom - orc.top, orc.bottom - r.top
    if r.right <= orc.left or r.left >= orc.right:
        return None
    floor, y = ramp_span(o, r.left, r.right)
    if floor:
        if r.bottom <= y or r.top >= orc.bottom:
            return None
        return r.bottom - y, orc.bottom - r.top
    if r.top >= y or r.bottom <= orc.top:
        return None
    return r.bottom - orc.top, y - r.top


PORTAL_BLOCKERS = {"block", "spike"} | set(RAMPS) | set(SIDE_SPIKES)


def auto_portal_row(blocked, col, ceil_rows):
    """Where a portal in column col goes when its maker didn't choose: the middle of the
    biggest open space there (blocked(c) = rows taken in column c), looking at the
    columns either side too.  Returns a (fractional) row - the portal's centre."""
    for cols in ((col - 1, col, col + 1), (col,)):
        taken = set()
        for c in cols:
            taken |= blocked(c)
        runs, start = [], None
        for r in range(ceil_rows + 1):
            free = r < ceil_rows and r not in taken
            if free and start is None:
                start = r
            elif not free and start is not None:
                runs.append((start, r - 1))
                start = None
        if runs:
            mid = (ceil_rows - 1) / 2
            a, b = max(runs, key=lambda ab: (ab[1] - ab[0], -abs((ab[0] + ab[1]) / 2 - mid)))
            return (a + b) / 2
    return (ceil_rows - 1) / 2


def portal_row_y(row):
    """World y of the centre of a (fractional) row."""
    return FLOOR - (row + 0.5) * B


def obj_burst(game, o, color, n):
    """A pad / orb's particles when it's used - or none, or custom ones (its setup)."""
    op = o.opts
    size = 0
    if op:
        if op.get("particles") == "none":
            return
        if op.get("particles") == "custom":
            if op.get("pcolor"):
                color = tuple(game.level.palette[op["pcolor"] - 1])
            n = op.get("pcount", n)
            size = op.get("psize", 0)
    game.burst(o.rect.centerx, o.rect.centery, color, n, size)


def mix(a, b, u):
    """Colour a blended u (0..1) of the way toward colour b."""
    return tuple(int(x + (y - x) * u) for x, y in zip(a, b))


def draw_dashed_rect(surface, rect, color, dash=5, gap=4, width=2):
    """Dashed outline - how the editor marks invisible objects."""
    x0, y0, x1, y1 = rect.left, rect.top, rect.right - 1, rect.bottom - 1
    for x in range(x0, x1, dash + gap):
        e = min(x + dash, x1)
        pygame.draw.line(surface, color, (x, y0), (e, y0), width)
        pygame.draw.line(surface, color, (x, y1), (e, y1), width)
    for y in range(y0, y1, dash + gap):
        e = min(y + dash, y1)
        pygame.draw.line(surface, color, (x0, y), (x0, e), width)
        pygame.draw.line(surface, color, (x1, y), (x1, e), width)


def _interp(pts, x):
    if x <= pts[0][0]:
        return pts[0][1]
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        if x <= x1:
            return y0 + (y1 - y0) * (x - x0) / (x1 - x0)
    return pts[-1][1]


def clean_trigger(j):
    """Validate a trigger's settings (from a file or the editor).  None = invalid.
    Every trigger can also have a box (box_w x box_h blocks, its bottom-left corner on
    the trigger): then it only fires if you go through the box.  box_w 0 = the whole
    column, like before."""
    c = _clean_trigger(j)
    if c is None:
        return None
    try:
        w = int(float(j.get("box_w", 0)))
        h = int(float(j.get("box_h", 1)))
    except (TypeError, ValueError):
        w, h = 0, 1
    c["box_w"] = max(0, min(60, w))
    c["box_h"] = max(1, min(EDIT_ROWS, h))
    # fire_id: 0 = fires when you pass it (or go through its box).  Otherwise it never
    # fires by itself: a count trigger set to "Run triggers with this ID" runs it.
    try:
        fid = int(float(j.get("fire_id", 0)))
    except (TypeError, ValueError):
        fid = 0
    c["fire_id"] = max(0, min(GROUP_MAX, fid))
    return c


def _clean_trigger(j):
    if not isinstance(j, dict):
        return None

    def num(k, d, lo, hi):
        try:
            v = float(j.get(k, d))
        except (TypeError, ValueError):
            v = d
        if v != v:            # NaN
            v = d
        return max(lo, min(hi, v))

    t = j.get("type")
    if t == "move":
        return {"type": "move", "group": int(num("group", 1, 1, GROUP_MAX)),
                "dx": round(num("dx", 0, -200, 200), 2), "dy": round(num("dy", 2, -20, 20), 2),
                "time": round(num("time", 0.5, 0, 10), 2), "ease": bool(j.get("ease", True))}
    if t == "reveal":
        return {"type": "reveal", "group": int(num("group", 1, 1, GROUP_MAX)),
                "show": bool(j.get("show", True))}
    if t == "light":
        e = j.get("effect")
        if e not in LIGHT_EFFECTS:
            return None
        return {"type": "light", "effect": e, "radius": round(num("radius", 3, 1, 12), 2),
                "time": round(num("time", 0.5, 0, 10), 2)}
    if t == "particle":
        return {"type": "particle", "color": int(num("color", 0, 0, COLOR_SLOTS - 1)),
                "count": int(num("count", 30, 1, 200)),
                "spread": round(num("spread", 2, 0.5, 10), 2),
                "time": round(num("time", 0, 0, 10), 2),
                "size": int(num("size", 5, 2, 14)),
                "gravity": round(num("gravity", 0.2, -1, 1), 2),
                "at": "player" if j.get("at") == "player" else "trigger"}
    if t == "pulse":
        return {"type": "pulse", "target": "group" if j.get("target") == "group" else "screen",
                "group": int(num("group", 1, 1, GROUP_MAX)),
                "color": int(num("color", 1, 1, COLOR_SLOTS - 1)),
                "fade_in": round(num("fade_in", 0.1, 0, 10), 2),
                "hold": round(num("hold", 0.2, 0, 10), 2),
                "fade_out": round(num("fade_out", 0.5, 0, 10), 2),
                "strength": round(num("strength", 0.6, 0.05, 1), 2)}
    if t == "rotate":
        return {"type": "rotate", "group": int(num("group", 1, 1, GROUP_MAX)),
                "degrees": round(num("degrees", 90, -3600, 3600), 2),
                "center": int(num("center", 0, 0, GROUP_MAX)),
                "time": round(num("time", 0.5, 0, 10), 2), "ease": bool(j.get("ease", True))}
    if t == "scale":
        return {"type": "scale", "group": int(num("group", 1, 1, GROUP_MAX)),
                "size": round(num("size", 2.0, 0.1, 5.0), 2),
                "time": round(num("time", 0.5, 0, 10), 2), "ease": bool(j.get("ease", True))}
    if t == "camera":
        return {"type": "camera", "zoom": round(num("zoom", 1.0, 0.1, 2.0), 2),
                "dx": round(num("dx", 0, -40, 40), 2), "dy": round(num("dy", 0, -40, 40), 2),
                "rotate": round(num("rotate", 0, -180, 180), 2),
                "time": round(num("time", 0.5, 0, 10), 2), "ease": bool(j.get("ease", True))}
    if t == "follow":            # locks a group to the player (it moves as you move)
        return {"type": "follow", "group": int(num("group", 1, 1, GROUP_MAX)),
                "axis": j.get("axis") if j.get("axis") in ("x", "y") else "both",
                "time": round(num("time", 0, 0, 60), 2)}
    if t == "shake":
        return {"type": "shake",
                "target": j.get("target") if j.get("target") in ("screen", "group")
                else "camera",
                "group": int(num("group", 1, 1, GROUP_MAX)),
                "strength": round(num("strength", 8, 1, 40), 1),
                "time": round(num("time", 0.5, 0.05, 10), 2)}
    if t == "count":
        return {"type": "count", "item": int(num("item", 1, 1, COUNTER_MAX)),
                "add": int(num("add", 1, -100, 100)),
                "target": int(num("target", 3, -999, 999)),
                "group": int(num("group", 1, 1, GROUP_MAX)),
                # then: reveal / hide the group, or "run" the triggers whose
                # fire_id is this group number (move, pulse, particle, rotate, light...)
                "then": j.get("then") if j.get("then") in ("reveal", "hide", "run") else
                ("reveal" if j.get("show", True) else "hide"),
                "show": (j.get("then") or ("reveal" if j.get("show", True) else "hide"))
                != "hide",
                # clicks counted at most (for "Every click after it"; 0 = no limit)
                "limit": int(num("limit", 0, 0, 999)),
                # "passing": adds once when you pass it; "pass_click": every click as
                # you pass it (inside its box, if it has one) adds; "clicks": from then
                # on, every click adds to the counter
                "counts": j.get("counts") if j.get("counts") in ("clicks", "pass_click")
                else "passing"}
    return None


def default_trigger(tool, group):
    """Fresh trigger settings for an editor tool like 'trig:move' or 'light:flicker_off'."""
    g = group or 1
    if tool == "trig:move":
        return clean_trigger({"type": "move", "group": g, "dx": 0, "dy": 2, "time": 0.5})
    if tool == "trig:reveal":
        return clean_trigger({"type": "reveal", "group": g, "show": True})
    if tool in ("trig:particle", "trig:pulse", "trig:rotate", "trig:count", "trig:camera",
                "trig:scale", "trig:follow", "trig:shake"):
        return clean_trigger({"type": tool[5:], "group": g})
    return clean_trigger({"type": "light", "effect": tool.split(":")[1], "radius": 3,
                          "time": 0.5})


def ceil_rows_for(top, top_anchor=None):
    """How many blocks high the ceiling is when the highest object reaches row `top`
    (0 = the bottom row): one block above it, never lower than MIN_CEIL_ROWS.  Levels
    made for the classic 10-block corridor (an object placed in its top row, or a tall
    slope poking out of it) keep that ceiling."""
    anchor = top if top_anchor is None else top_anchor
    if anchor <= ROWS - 1 <= top:
        return ROWS
    return max(MIN_CEIL_ROWS, top + 2)


def ease(t):
    return t * t * (3 - 2 * t)


class LevelDef:
    def __init__(self, name, difficulty, blurb, builder):
        difficulty, kind = parse_difficulty(difficulty) if difficulty else (difficulty, "")
        self.name, self.difficulty, self.blurb, self.builder = name, difficulty, blurb, builder
        self.description = blurb  # the real description (custom levels: what the author wrote)
        self.key = name          # key used in the save file
        self.path = None         # file path for custom levels
        self.title = name        # what the level list shows ("Name by Author" for imports)
        self.author = ""
        self.demon = kind        # a DEMON's kind ("EASY" ... "INSANE"), if it has one


class Light:
    """Lighting state for light triggers: darkness (flicker on / off) and a circle of
    light around the player (close circle / open circle)."""
    BIG = 760.0                  # a circle this big covers the whole screen

    def __init__(self):
        self.dark = 0.0          # 0 = lights on, 1 = lights off
        self.flick = 0           # frames of flickering left
        self.flick_to = 0.0
        self.radius = None       # None = no circle
        self.r_from = self.r_to = 0.0
        self.r_n = self.r_t = 0  # animation length / progress (frames)
        self.frame = 0

    def trigger(self, cfg, instant):
        e = cfg["effect"]
        n = int(round(cfg["time"] * FPS))
        if e in ("flicker_on", "flicker_off"):
            target = 1.0 if e == "flicker_off" else 0.0
            if instant or n <= 0:
                self.dark, self.flick = target, 0
            else:
                self.flick, self.flick_to = n, target
        else:
            start = self.radius if self.radius is not None else self.BIG
            target = cfg["radius"] * B if e == "close_circle" else self.BIG
            if instant or n <= 0:
                self.radius = target if e == "close_circle" else None
                self.r_n = 0
            else:
                self.radius = start
                self.r_from, self.r_to, self.r_n, self.r_t = start, target, n, 0

    def update(self):
        self.frame += 1
        if self.flick > 0:
            self.flick -= 1
            if self.flick == 0:
                self.dark = self.flick_to
        if self.r_n:
            self.r_t += 1
            u = ease(min(1.0, self.r_t / self.r_n))
            self.radius = self.r_from + (self.r_to - self.r_from) * u
            if self.r_t >= self.r_n:
                self.r_n = 0
                if self.r_to >= self.BIG:
                    self.radius = None

    def darkness(self):
        """Current darkness 0..1 (flickers randomly while a flicker trigger runs)."""
        if self.flick > 0:
            h = (self.frame // 3) * 2654435761 % 7
            return self.flick_to if h < 3 else 1.0 - self.flick_to
        return self.dark

    def active(self):
        return self.darkness() > 0.01 or self.radius is not None


class Level:
    def __init__(self, defn):
        self.defn = defn
        self.name = defn.name
        self.objs = []           # main layer objects (everything you can touch)
        self.bg_objs = []        # background layer (decoration only)
        self.fg_objs = []        # foreground layer (decoration, drawn over the player)
        self.cam_zoom, self.cam_dx, self.cam_dy = 1.0, 0.0, 0.0   # (see reset_runtime)
        self.cam_rot = 0.0
        self.cam_anim = None
        self.follows, self.follow_at, self.shakes = [], None, []
        self.texts = []          # TextObj
        self.triggers = []       # (col, row, settings)
        self.sections = []       # (mode, column of the portal that starts it)
        self.end_col = 0
        self.music = None        # full path of the level's song, if any
        self.music_name = ""     # its file name (even when you don't have the song)
        self.theme = ""          # background theme ("" or "underwater")
        self.theme_zones = []    # background areas: (c0, r0, c1, r1, theme)
        self.start_pos = None    # (col, row) where the player starts (None = the usual spot)
        self.palette = list(DEFAULT_PALETTE)   # the level's 10 editable colours
        self.portal_rows = {}    # "grav:57" -> row its maker put it at (others: automatic)
        self.portal_look = {}    # "mode:230" -> "grav_down": drawn as another kind of portal
        defn.builder(self)
        if not self.portal_rows:             # built-in levels: their portals' main-path rows
            self.portal_rows = dict(BUILTIN_PORTAL_ROWS.get(
                getattr(defn.builder, "__name__", ""), {}))
        if not self.portal_look:             # (a level file can set its own)
            self.portal_look = dict(BUILTIN_PORTAL_LOOKS.get(
                getattr(defn.builder, "__name__", ""), {}))
        self.finalize()

    # ---- building helpers ------------------------------------------------
    def _add(self, o):
        self.objs.append(o)
        return o

    def block(self, col, row=0, w=1, h=1, group=0):
        for c in range(col, col + w):
            for r in range(row, row + h):
                self._add(Obj("block", c, r, group=group))

    def floor_pillar(self, col, h, w=2):
        self.block(col, 0, w, h)

    def ceil_pillar(self, col, h, w=2):
        self.block(col, ROWS - h, w, h)

    def spike(self, col, row=0, flip=False, w=1, group=0):
        for c in range(col, col + w):
            self._add(Obj("spike", c, row, flip=flip, group=group))

    def ceil_spike(self, col, w=1):
        self.spike(col, ROWS - 1, flip=True, w=w)

    def ramp(self, col, row, kind, group=0):
        self._add(Obj(kind, col, row, group=group))

    def coin(self, col, row, group=0):
        self._add(Obj("coin", col, row, group=group))

    def pad(self, col, row=0, hidden=False, group=0):
        self._add(Obj("pad", col, row, flip=hidden, group=group))

    def dpad(self, col, row=0, hidden=False, group=0):
        self._add(Obj("dpad", col, row, flip=hidden, group=group))

    def orb(self, col, row, hidden=False, group=0):
        self._add(Obj("orb", col, row, flip=hidden, group=group))

    def dorb(self, col, row, hidden=False, group=0):
        self._add(Obj("dorb", col, row, flip=hidden, group=group))

    def grav(self, col, up):
        self._add(Obj("grav", col, 0, up=up))

    def speed(self, col, val):
        self._add(Obj("speed", col, 0, val=val))

    def text(self, col, row, text, group=0, size=1.0, front=False):
        self.texts.append(TextObj(col, row, text, group, size, front))

    def trigger(self, col, row=ROWS - 1, **cfg):
        c = clean_trigger(cfg)
        if c:
            self.triggers.append((col, row, c))

    def deco(self, col, row, kind="block", flip=False, w=1, h=1, group=0, color=0):
        for c in range(col, col + w):
            for r in range(row, row + h):
                self.bg_objs.append(Obj(kind, c, r, flip=flip, group=group, color=color))

    # ---- indexing + runtime state (move / reveal / light / ... triggers) -------
    def top_row(self, anchor=False):
        """Highest row any main-layer object reaches (-1 for an empty level).  With
        anchor=True: the highest row an object is placed in (tall slopes not counted)."""
        top = -1
        for o in self.objs:
            if o.kind in MARKERS:
                continue
            h = ramp_size(o.kind)[1] if (o.kind in RAMPS and not anchor) else 1
            top = max(top, o.row + h - 1)
        for t in self.texts:
            top = max(top, t.row)
        return top

    def finalize(self):
        coins = sorted((o for o in self.objs if o.kind == "coin"), key=lambda o: (o.col, o.row))
        if len(coins) > MAX_COINS:               # (only the first MAX_COINS coins count)
            extra = {id(o) for o in coins[MAX_COINS:]}
            self.objs = [o for o in self.objs if id(o) not in extra]
        # The ceiling sits one block above the highest object (never lower than
        # MIN_CEIL_ROWS).  A level built for the classic 10-block corridor - something
        # touching row 10 - keeps its ceiling right on top of it, as before.
        self.ceil_rows = ceil_rows_for(self.top_row(), self.top_row(anchor=True))
        self.ceil_y = FLOOR - self.ceil_rows * B
        for o in self.objs:                      # portals reach all the way up
            if o.kind in ("grav", "speed") or o.kind in DUAL_PORTALS:
                o.base = o.rect = pygame.Rect(o.col * B + 14, self.ceil_y, 12,
                                              FLOOR - self.ceil_y)

        trig = sorted(self.triggers, key=lambda t: (t[0], t[1]))
        self.move_groups = {c["group"] for _, _, c in trig
                            if c["type"] in ("move", "rotate", "scale", "follow")}
        first = {}
        for _, _, c in trig:
            if c["type"] == "reveal" or (c["type"] == "count" and c.get("then") != "run"):
                first.setdefault(c["group"], c["show"])
        self.start_hidden = {g for g, show in first.items() if show}
        # column triggers fire when you pass their column; box triggers only when you
        # go through their box
        # (triggers with a fire_id only run when a count trigger runs them)
        self.trig_list = [(col * B, c, col, row) for col, row, c in trig
                          if not c.get("box_w") and not c.get("fire_id")]
        self.box_trigs = [(pygame.Rect(col * B, FLOOR - (row + c["box_h"]) * B,
                                       c["box_w"] * B, c["box_h"] * B), c, col, row)
                          for col, row, c in trig if c.get("box_w") and not c.get("fire_id")]
        self.id_trigs = defaultdict(list)          # fire_id -> [(settings, col, row)]
        for col, row, c in trig:
            if c.get("fire_id"):
                self.id_trigs[c["fire_id"]].append((c, col, row))

        self.groups = defaultdict(list)
        self.cols = defaultdict(list)
        self.dyn = []
        self.bg_cols = defaultdict(list)
        self.bg_dyn = []
        self.fg_cols = defaultdict(list)
        self.fg_dyn = []
        self.deco_ids = {id(o) for o in self.bg_objs + self.fg_objs}   # (grow / shrink)
        for o in self.objs:
            if o.group:
                self.groups[o.group].append(o)
            if o.group in self.move_groups:
                self.dyn.append(o)
            else:
                self.cols[o.col].append(o)
        for o in self.bg_objs:
            if o.group:
                self.groups[o.group].append(o)
            if o.group in self.move_groups:
                self.bg_dyn.append(o)
            else:
                self.bg_cols[o.col].append(o)
        for o in self.fg_objs:
            if o.group:
                self.groups[o.group].append(o)
            if o.group in self.move_groups:
                self.fg_dyn.append(o)
            else:
                self.fg_cols[o.col].append(o)
        for t in self.texts:
            if t.group:
                self.groups[t.group].append(t)
        self.coins = sorted((o for o in self.objs if o.kind == "coin"),
                            key=lambda o: (o.col, o.row))
        self.starts_px = [c * B + B // 2 for _, c in self.sections]
        # where each portal is drawn (world y of its centre): the row its maker chose, or
        # the middle of the open space in its column
        taken = defaultdict(set)
        for o in self.objs:
            if o.kind in PORTAL_BLOCKERS:
                w, h = ramp_size(o.kind) if o.kind in RAMPS else (1, 1)
                for dc in range(w):
                    taken[o.col + dc].update(range(o.row, o.row + h))
        self.portal_cy = {}
        keys = [("mode", c) for _, c in self.sections[1:]] + [
            ("dual" if o.kind in DUAL_PORTALS else o.kind, o.col) for o in self.objs
            if o.kind in ("grav", "speed") or o.kind in DUAL_PORTALS]
        for kind, c in keys:
            row = self.portal_rows.get("%s:%d" % (kind, c))
            if row is None:
                row = auto_portal_row(lambda cc: taken.get(cc, set()), c, self.ceil_rows)
            self.portal_cy["%s:%d" % (kind, c)] = portal_row_y(row)
        # portals sharing a column (a mode portal and a speed portal, say) would cover
        # each other: the others are drawn just after the first, at the same height, so
        # they all stay on the main path
        self.portal_dx = {}
        by_col = defaultdict(list)
        order = {"mode": 0, "grav": 1, "speed": 2, "dual": 3}
        for k in self.portal_cy:
            by_col[int(k.split(":")[1])].append(k)
        for c, ks in by_col.items():
            if len(ks) > 1:
                ks.sort(key=lambda k: order[k.split(":")[0]])
                for i, k in enumerate(ks[1:], 1):
                    self.portal_cy[k] = self.portal_cy[ks[0]]
                    self.portal_dx[k] = 50 * i
        # symmetry portals (x, on) and gravity portals (x, up), in order
        self.dual_x = sorted((o.col * B + B // 2, o.kind == "dual_on") for o in self.objs
                             if o.kind in DUAL_PORTALS)
        self.grav_x = sorted((o.col * B + B // 2, o.up) for o in self.objs if o.kind == "grav")
        # checkpoints: the start (checkpoint 0) and every mode portal, in order - so
        # checkpoint i is section i.  A checkpoint object placed in a portal's column sets
        # where you appear there (practice respawns, warping) instead of the default.
        # Warping: key 1 = checkpoint 1 (the second one).
        flags = {}
        for o in sorted(self.objs, key=lambda o: o.row):
            if o.kind == "checkpoint":
                flags.setdefault(o.col, o.row)
        cps = [{"x": self.start_x, "kind": "start", "sec": 0}]
        cps += [{"x": float(c * B + B // 2), "kind": "portal", "sec": i, "row": flags.get(c)}
                for i, (_, c) in enumerate(self.sections) if i > 0]
        self.checkpoints = cps
        sp = sorted((o.col, o.val) for o in self.objs if o.kind == "speed")
        self._speed_x = [c * B + B // 2 for c, _ in sp]
        self._speed_v = [v for _, v in sp]
        self.reset_runtime(0)

    def reset_runtime(self, x):
        """Put every group back where it started, then instantly apply all triggers
        that are behind x (used whenever you (re)spawn)."""
        for g, objs in self.groups.items():
            hid = g in self.start_hidden
            for o in objs:
                if isinstance(o, Obj):
                    o.ang = 0.0
                o.scale = 1.0
                o.shift(0.0, 0.0)
                o.hidden = hid
        self.moves = []
        self.turns = []          # running rotate triggers
        self.scales = []         # running grow / shrink triggers
        self.group_scale = {}    # group -> its size now (grow / shrink triggers)
        self.light = Light()
        self.counters = defaultdict(int)     # count triggers: item id -> count
        self.emitters = []       # running particle triggers: [x, y, cfg, frames left]
        self.spawned = []        # particles waiting to be picked up by the game
        self.pulses = []         # running pulse triggers: [cfg, rgb, frame]
        self.click_counts = []   # count triggers counting clicks (after you passed them)
        self.box_fired = set()   # box triggers that have fired this attempt
        self.frame = 0           # frames since (re)spawning
        self.click_frames = deque(maxlen=32)   # frames of the latest clicks
        self.pass_waits = []     # "click as you pass" counters still taking clicks:
        #                          [cfg, last frame a click still counts]
        self.pass_n = {}         # "click as you pass" counter -> clicks it has counted
        self.px = self.py = None  # where the player is (for clicks inside a box)
        self.cam_zoom, self.cam_dx, self.cam_dy = 1.0, 0.0, 0.0   # camera triggers
        self.cam_rot = 0.0       # camera trigger rotation (degrees)
        self.cam_anim = None     # a running camera change: [from, to, frames, done, ease]
        self.follows = []        # lock-to-player triggers: [group, fx, fy, frames left]
        self.follow_at = None    # where the player was last frame
        self.shakes = []         # shake triggers: [target, group, strength, frames, done]
        self.next_trig = 0
        while self.next_trig < len(self.trig_list) and self.trig_list[self.next_trig][0] <= x:
            self.fire(*self.trig_list[self.next_trig][1:], instant=True)
            self.next_trig += 1
        self._update_hidden()

    def _update_hidden(self):
        self.has_hidden = any(o.hidden for objs in self.groups.values() for o in objs)

    def _shift_group(self, g, dx, dy):
        for o in self.groups.get(g, ()):
            o.shift(o.ox + dx, o.oy + dy)

    def group_center(self, g):
        """Middle of a group's objects where they are right now (None if it's empty)."""
        xs, ys = [], []
        for o in self.groups.get(g, ()):
            if isinstance(o, Obj):
                xs += [o.rect.left, o.rect.right]
                ys += [o.rect.top, o.rect.bottom]
            else:
                x = o.col * B + o.ox
                y = FLOOR - (o.row + 1) * B + o.oy
                xs += [x, x + B]
                ys += [y, y + B]
        if not xs:
            return None
        return (min(xs) + max(xs)) / 2.0, (min(ys) + max(ys)) / 2.0

    def follow(self, x, y):
        """Lock-to-player triggers: move their groups as far as the player just moved
        (called right after the player moves, so they stay exactly with you)."""
        if self.follows and self.follow_at:
            dx, dy = x - self.follow_at[0], y - self.follow_at[1]
            keep = []
            for f in self.follows:
                self._shift_group(f[0], dx * f[1], dy * f[2])
                if f[3] is not None:
                    f[3] -= 1
                if f[3] is None or f[3] > 0:
                    keep.append(f)
            self.follows = keep
        self.follow_at = (x, y)

    def shake_offset(self, target):
        """How far shake triggers on the camera / the whole screen move it this frame."""
        k = sum(sh[2] * (1 - sh[4] / sh[3]) for sh in self.shakes if sh[0] == target)
        if k <= 0:
            return 0, 0
        return random.uniform(-k, k), random.uniform(-k, k)

    def group_jitter(self):
        """group -> (dx, dy): shake triggers on groups (only how they're drawn)."""
        out = {}
        for sh in self.shakes:
            if sh[0] == "group":
                k = sh[2] * (1 - sh[4] / sh[3])
                out[sh[1]] = (random.uniform(-k, k), random.uniform(-k, k))
        return out

    def scalable(self, o):
        """Grow / shrink triggers change everything in the group - blocks, spikes,
        slopes, pads, orbs and coins (their hitboxes too), decoration and text - but not
        portals, which work over their whole column."""
        return isinstance(o, TextObj) or not (o.kind in ("grav", "speed", "checkpoint")
                                              or o.kind in DUAL_PORTALS)

    def _scale_group(self, g, size, center):
        """Set a group's size (1 = normal): its text and decoration grow / shrink, and
        spread out from / gather in toward `center`."""
        cur = self.group_scale.get(g, 1.0)
        ratio = size / cur if cur else 1.0
        for o in self.groups.get(g, ()):
            if not self.scalable(o):
                continue
            ox = o.col * B + B / 2 + o.ox
            oy = FLOOR - (o.row + 1) * B + B / 2 + o.oy
            o.scale = size
            o.shift(o.ox + (ox - center[0]) * (ratio - 1),
                    o.oy + (oy - center[1]) * (ratio - 1))
        self.group_scale[g] = size

    def _turn_group(self, g, dang, center):
        piv = center if isinstance(center, tuple) else self.group_center(center)
        if piv is None:
            return
        for o in self.groups.get(g, ()):
            o.turn(dang, piv[0], piv[1])

    def fire(self, cfg, col=0, row=0, instant=False):
        t = cfg["type"]
        if t == "move":
            dx, dy = cfg["dx"] * B, -cfg["dy"] * B
            n = int(round(cfg["time"] * FPS))
            if instant or n <= 0:
                self._shift_group(cfg["group"], dx, dy)
            else:
                self.moves.append([cfg["group"], dx, dy, n, 0, cfg["ease"]])
        elif t == "rotate":
            g = cfg["group"]
            # around another group's middle (it can move), or the group's own middle
            center = cfg["center"] if cfg["center"] and cfg["center"] != g else \
                self.group_center(g)
            if center is None:
                return
            n = int(round(cfg["time"] * FPS))
            if instant or n <= 0:
                self._turn_group(g, cfg["degrees"], center)
            else:
                self.turns.append([g, cfg["degrees"], center, n, 0, cfg["ease"]])
        elif t == "reveal":
            for o in self.groups.get(cfg["group"], ()):
                o.hidden = not cfg["show"]
            if not instant:
                self._update_hidden()
        elif t == "count":
            if cfg.get("counts") == "clicks":
                self.click_counts.append([cfg, 0])     # counts from now on (clicks so far)
            elif cfg.get("counts") == "pass_click":
                if not instant:                        # (not if passed before respawning)
                    for f in self.click_frames:        # clicks just before passing it
                        if self.frame - f <= PASS_CLICK_FRAMES:
                            self.pass_count(cfg)
                    # ...and clicks just after it count too
                    self.pass_waits.append([cfg, self.frame + PASS_CLICK_FRAMES])
            else:
                self.count(cfg, instant)
        elif t == "light":
            self.light.trigger(cfg, instant)
        elif t == "scale":
            g = cfg["group"]
            center = self.group_center(g)
            if center is None:
                return
            n = int(round(cfg["time"] * FPS))
            if instant or n <= 0:
                self._scale_group(g, cfg["size"], center)
            else:
                self.scales = [m for m in self.scales if m[0] != g]   # (the newest wins)
                self.scales.append([g, self.group_scale.get(g, 1.0), cfg["size"], n, 0,
                                    cfg["ease"], center])
        elif t == "camera":
            to = (cfg["zoom"], cfg["dx"], cfg["dy"], cfg.get("rotate", 0.0))
            n = int(round(cfg["time"] * FPS))
            if instant or n <= 0:
                self.cam_anim = None
                self.cam_zoom, self.cam_dx, self.cam_dy, self.cam_rot = to
            else:
                self.cam_anim = [(self.cam_zoom, self.cam_dx, self.cam_dy, self.cam_rot), to,
                                 n, 0, cfg["ease"]]
        elif t == "follow":
            n = int(round(cfg["time"] * FPS))
            fx = 0.0 if cfg["axis"] == "y" else 1.0
            fy = 0.0 if cfg["axis"] == "x" else 1.0
            self.follows = [f for f in self.follows if f[0] != cfg["group"]]   # (newest)
            self.follows.append([cfg["group"], fx, fy, n if n > 0 else None])
        elif t == "shake":
            if not instant:
                n = max(1, int(round(cfg["time"] * FPS)))
                self.shakes.append([cfg["target"], cfg["group"], cfg["strength"], n, 0])
        elif t == "particle":
            if not instant:          # (no fireworks for triggers you respawned past)
                x, y = col * B + B / 2, FLOOR - (row + 1) * B + B / 2
                self.emitters.append([x, y, cfg, max(1, int(round(cfg["time"] * FPS)))])
        elif t == "pulse":
            if not instant:
                rgb = tuple(self.palette[cfg["color"] - 1])
                self.pulses.append([cfg, rgb, 0])

    def count(self, cfg, instant=False):
        self.counters[cfg["item"]] += cfg["add"]
        if self.counters[cfg["item"]] != cfg["target"]:
            return
        if cfg.get("then") == "run":               # run the triggers with this ID
            self.depth = getattr(self, "depth", 0) + 1
            try:
                if self.depth <= 20:               # (count triggers running each other)
                    for c, col, row in self.id_trigs.get(cfg["group"], ()):
                        self.fire(c, col, row, instant=instant)
            finally:
                self.depth -= 1
        else:
            self.fire({"type": "reveal", "group": cfg["group"], "show": cfg["show"]},
                      instant=instant)

    def pass_count(self, cfg):
        """One click for a "Clicking as you pass" counter (up to its click limit)."""
        n = self.pass_n.get(id(cfg), 0)
        if cfg.get("limit") and n >= cfg["limit"]:
            return
        self.pass_n[id(cfg)] = n + 1
        self.count(cfg)

    def click(self):
        """The player clicked: count triggers that count clicks add to their counters."""
        self.click_frames.append(self.frame)
        for cc in self.click_counts:
            cfg, n = cc
            if cfg.get("limit") and n >= cfg["limit"]:
                continue                               # it has counted all it may
            cc[1] = n + 1
            self.count(cfg)
        for cfg, until in self.pass_waits:               # clicked just after passing
            if self.frame <= until:
                self.pass_count(cfg)
        if self.px is not None:                          # every click inside a box
            for box, cfg, col, row in self.box_trigs:
                if (cfg["type"] == "count" and cfg.get("counts") == "pass_click"
                        and box.inflate(16, 16).collidepoint(self.px, self.py)):
                    self.pass_count(cfg)

    def update(self, x, y=None):
        """Advance triggers by one frame for a player at world (x, y)."""
        while self.next_trig < len(self.trig_list) and self.trig_list[self.next_trig][0] <= x:
            self.fire(*self.trig_list[self.next_trig][1:])
            self.next_trig += 1
        self.frame += 1
        self.px, self.py = x, y
        self.pass_waits = [w for w in self.pass_waits if w[1] >= self.frame]
        if self.box_trigs and y is not None:
            for i, (box, cfg, col, row) in enumerate(self.box_trigs):
                if cfg["type"] == "count" and cfg.get("counts") == "pass_click":
                    continue                     # (these count a click inside the box)
                if i not in self.box_fired and box.inflate(16, 16).collidepoint(x, y):
                    self.box_fired.add(i)
                    self.fire(cfg, col, row)
        if self.shakes:
            for sh in self.shakes:
                sh[4] += 1
            self.shakes = [sh for sh in self.shakes if sh[4] < sh[3]]
        if self.cam_anim:                        # camera trigger easing to its new view
            a, b, n, done, smooth = self.cam_anim
            done += 1
            u = done / n
            u = ease(u) if smooth else u
            (self.cam_zoom, self.cam_dx, self.cam_dy,
             self.cam_rot) = (x + (y - x) * u for x, y in zip(a, b))
            self.cam_anim = None if done >= n else [a, b, n, done, smooth]
        if self.moves:
            keep = []
            for m in self.moves:
                g, dx, dy, n, done, smooth = m
                f = ease if smooth else (lambda u: u)
                a, b = f(done / n), f((done + 1) / n)
                self._shift_group(g, dx * (b - a), dy * (b - a))
                m[4] = done + 1
                if m[4] < n:
                    keep.append(m)
            self.moves = keep
        if self.scales:
            keep = []
            for m in self.scales:
                g, a, b, n, done, smooth, center = m
                u = (done + 1) / n
                self._scale_group(g, a + (b - a) * (ease(u) if smooth else u), center)
                m[4] = done + 1
                if m[4] < n:
                    keep.append(m)
            self.scales = keep
        if self.turns:
            keep = []
            for m in self.turns:
                g, deg, center, n, done, smooth = m
                f = ease if smooth else (lambda u: u)
                a, b = f(done / n), f((done + 1) / n)
                self._turn_group(g, deg * (b - a), center)
                m[4] = done + 1
                if m[4] < n:
                    keep.append(m)
            self.turns = keep
        if self.emitters:
            keep = []
            for em in self.emitters:
                ex, ey, cfg, left = em
                total = max(1, int(round(cfg["time"] * FPS)))
                n = cfg["count"] if total == 1 else (
                    cfg["count"] * (total - left + 1) // total
                    - cfg["count"] * (total - left) // total)
                if cfg["at"] == "player":
                    ex, ey = x, (y if y is not None else ey)
                for _ in range(n):
                    self.spawned.append((ex, ey, cfg))
                em[3] = left - 1
                if em[3] > 0:
                    keep.append(em)
            self.emitters = keep
        if self.pulses:
            for pu in self.pulses:
                pu[2] += 1
            self.pulses = [pu for pu in self.pulses if pu[2] <= self.pulse_len(pu[0])]
        self.light.update()

    @staticmethod
    def pulse_len(cfg):
        return int(round((cfg["fade_in"] + cfg["hold"] + cfg["fade_out"]) * FPS))

    @staticmethod
    def pulse_amount(cfg, frame):
        fi, ho, fo = (cfg["fade_in"] * FPS, cfg["hold"] * FPS, cfg["fade_out"] * FPS)
        if frame < fi:
            u = frame / fi
        elif frame < fi + ho:
            u = 1.0
        elif fo > 0:
            u = max(0.0, 1.0 - (frame - fi - ho) / fo)
        else:
            u = 0.0
        return u * cfg["strength"]

    def screen_pulse(self):
        """(rgb, 0..1) of the strongest screen pulse running now, or None."""
        best = None
        for cfg, rgb, fr in self.pulses:
            if cfg["target"] == "screen":
                a = self.pulse_amount(cfg, fr)
                if best is None or a > best[1]:
                    best = (rgb, a)
        return best

    def group_tints(self):
        """{group: (rgb, 0..1)} for the group pulses running now."""
        out = {}
        for cfg, rgb, fr in self.pulses:
            if cfg["target"] == "group":
                a = self.pulse_amount(cfg, fr)
                if a > out.get(cfg["group"], (None, 0))[1]:
                    out[cfg["group"]] = (rgb, a)
        return out

    @property
    def start_x(self):
        return self.start_pos[0] * B + B / 2 if self.start_pos else 3.0 * B

    def dual_at(self, x):
        """Is dual mode on at world x (after the last symmetry / unsymmetry portal)?"""
        on = False
        for px, v in self.dual_x:
            if px > x:
                break
            on = v
        return on

    def grav_at(self, x):
        """Gravity at world x: gravity portals since the start of that section."""
        start = self.starts_px[max(0, bisect.bisect_right(self.starts_px, x) - 1)]
        g = 1
        for px, up in self.grav_x:
            if start <= px <= x:
                g = -1 if up else 1
        return g

    def speed_at(self, x):
        """Speed multiplier in effect at world x (set by the last speed portal passed)."""
        i = bisect.bisect_right(self._speed_x, x) - 1
        return self._speed_v[i] if i >= 0 else 1.0

    def time_at(self, x):
        """Seconds it takes to run from the start to world x (for syncing music)."""
        return time_to_x(self._speed_x, self._speed_v, x)

    def near(self, x):
        c = int(x // B)
        out = []
        for cc in range(c - 2, c + 3):
            lst = self.cols.get(cc)
            if lst:
                out.extend(lst)
        if self.dyn:
            lo, hi = x - 3 * B, x + 3 * B
            out.extend(o for o in self.dyn if o.rect.right > lo and o.rect.left < hi)
        if self.has_hidden:
            out = [o for o in out if not o.hidden]
        return out


def time_to_x(speed_x, speed_v, x):
    pos, t, v = 3.0 * B, 0.0, 1.0
    for sx, sv in zip(speed_x, speed_v):
        if sx <= pos:
            v = sv
            continue
        if sx >= x:
            break
        t += (sx - pos) / (SPEED * v)
        pos, v = sx, sv
    t += max(0.0, x - pos) / (SPEED * v)
    return t / FPS


def music_path(name):
    """Full path of a song in the music folder, or None if it's missing."""
    if not name:
        return None
    p = os.path.join(MUSIC_DIR, os.path.basename(name))
    return p if os.path.isfile(p) else None


def list_songs():
    """Song files in the songs folder, sorted by name."""
    try:
        names = os.listdir(MUSIC_DIR)
    except OSError:
        return []
    return sorted((n for n in names if n.lower().endswith(MUSIC_EXTS)
                   and os.path.isfile(os.path.join(MUSIC_DIR, n))), key=str.lower)


def song_title(name):
    """'my-song-1a2b3c4d5e.mp3' -> 'my-song' (drops the tag added when a song is copied)."""
    base = os.path.splitext(name)[0]
    head, _, tail = base.rpartition("-")
    if head and len(tail) == 10 and all(ch in "0123456789abcdef" for ch in tail):
        return head
    return base


def store_music(src_path=None, raw=None, name_hint="song", ext=".mp3"):
    """Copy a song into the music folder (named by its content, so the same song is
    only stored once) and return its file name."""
    if raw is None:
        with open(src_path, "rb") as f:
            raw = f.read()
        name_hint, ext = os.path.splitext(os.path.basename(src_path))
    digest = hashlib.sha1(raw).hexdigest()[:10]
    name = "%s-%s%s" % (slugify(name_hint)[:30], digest, ext.lower())
    os.makedirs(MUSIC_DIR, exist_ok=True)
    dest = os.path.join(MUSIC_DIR, name)
    if not os.path.isfile(dest):
        with open(dest, "wb") as f:
            f.write(raw)
    return name


def git_sha(path):
    """A file's fingerprint the way GitHub works it out (its "blob" sha)."""
    with open(path, "rb") as f:
        raw = f.read()
    return hashlib.sha1(b"blob %d\0" % len(raw) + raw).hexdigest()


# --------------------------------------------------------------------------
# Editable level data (what the editor works on and saves to disk)
# --------------------------------------------------------------------------
class LevelData:
    def __init__(self, name="My Level"):
        self.name = name
        self.start_mode = "cube"
        self.cells = {}      # (col,row) -> (kind, flip, group, color)  main layer
        self.bg = {}         # (col,row) -> (kind, flip, group, color)  background layer
        self.fg = {}         # (col,row) -> (kind, flip, group, color)  foreground layer
        self.theme = ""      # background theme: "" or "underwater"
        self.zones = []      # background areas: [c0, r0, c1, r1, theme] (their own theme)
        self.start_pos = None   # (col, row) the player starts at (None = the usual spot)
        self.palette = list(DEFAULT_PALETTE)   # colour slots 1-10 (editable)
        self.texts = {}      # (col,row) -> (text, group, size, front)
        self.triggers = {}   # (col,row) -> settings dict (see clean_trigger)
        self.gravs = {}      # col -> up (True = flips gravity upward)
        self.portals = {}    # col -> mode
        self.speeds = {}     # col -> speed multiplier
        self.portal_looks = {}  # "mode:230" -> "grav_down": a portal drawn as another kind
        self.obj_opts = {}      # (col,row) -> setup of a pad / orb (see clean_objsetup)
        self.dmarks = set()     # (col,row) of objects with a D block on them (the wave
        #                         slides along them instead of dying; invisible in play)
        self.portal_rows = {}   # "mode:56" / "grav:" / "speed:" / "dual:" -> row it is
        #                         drawn at (portals not in here are placed automatically)
        self.finish = None   # column of the finish line (None = automatic)
        self.description = ""   # shown in level select; saved in the level file
        self.author = ""     # username of whoever exported it
        self.music = ""      # file name in the music folder ("" = no song)
        self.difficulty = ""  # rating given when it was approved ("" = unrated)
        self.demon = ""       # for a DEMON: what kind ("EASY" ... "INSANE"), if rated
        self.path = None

    def snapshot(self):
        return copy.deepcopy((self.cells, self.bg, self.fg, self.texts, self.triggers,
                              self.gravs, self.portals, self.speeds, self.finish, self.start_mode,
                              self.name, self.description, self.music, self.theme,
                              self.palette, self.zones, self.start_pos, self.portal_rows,
                              self.dmarks, self.obj_opts))

    def restore(self, snap):
        (self.cells, self.bg, self.fg, self.texts, self.triggers, self.gravs, self.portals,
         self.speeds, self.finish, self.start_mode, self.name, self.description,
         self.music, self.theme, self.palette, self.zones,
         self.start_pos, self.portal_rows, self.dmarks,
         self.obj_opts) = copy.deepcopy(snap)

    def portal_keys(self):
        """ "kind:col" of every portal in the level."""
        keys = {"mode:%d" % c for c in self.portals} | {"grav:%d" % c for c in self.gravs}
        keys |= {"speed:%d" % c for c in self.speeds}
        keys |= {"dual:%d" % c for (c, r), v in self.cells.items() if v[0] in DUAL_PORTALS}
        return keys

    def live_portal_rows(self):
        """portal_rows without entries for portals that have been deleted."""
        keys = self.portal_keys()
        return {k: r for k, r in self.portal_rows.items() if k in keys}

    def portal_center_row(self, key):
        """The row a portal's centre is drawn at (chosen, or automatic)."""
        if key in self.portal_rows:
            return self.portal_rows[key]
        taken = defaultdict(set)
        for (c, r), v in self.cells.items():
            if v[0] in PORTAL_BLOCKERS:
                w, h = ramp_size(v[0]) if v[0] in RAMPS else (1, 1)
                for dc in range(w):
                    taken[c + dc].update(range(r, r + h))
        ceil = ceil_rows_for(self.top_row(), self.top_row(anchor=True))
        return auto_portal_row(lambda cc: taken.get(cc, set()), int(key.split(":")[1]), ceil)

    def last_col(self):
        cols = ([c for c, _ in self.cells] + [c for c, _ in self.bg] + [c for c, _ in self.fg]
                + [c for c, _ in self.texts] + [c for c, _ in self.triggers]
                + list(self.gravs) + list(self.portals) + list(self.speeds))
        return max(cols) if cols else 0

    def mode_list(self):
        return [self.start_mode] + [m for _, m in sorted(self.portals.items())]

    def object_count(self):
        return (len(self.cells) + len(self.bg) + len(self.fg) + len(self.texts)
                + len(self.triggers)
                + len(self.gravs) + len(self.portals) + len(self.speeds))

    def coin_count(self):
        return sum(1 for k, _, _, _ in self.cells.values() if k == "coin")

    def top_row(self, anchor=False):
        top = -1
        for (c, r), v in self.cells.items():
            if v[0] in MARKERS:
                continue
            top = max(top, r + (ramp_size(v[0])[1] - 1 if v[0] in RAMPS and not anchor else 0))
        for (c, r) in self.texts:
            top = max(top, r)
        return top

    def build(self, lv):
        lv.sections = [(self.start_mode, 0)] + [
            (m, c) for c, m in sorted(self.portals.items()) if c > 0]
        for (c, r), (kind, flip, grp, colr) in self.cells.items():
            o = Obj(kind, c, r, flip=flip, group=grp, color=colr)
            o.dmark = (c, r) in self.dmarks
            if (c, r) in self.obj_opts and (kind in PADS or kind in ORBS):
                o.opts = dict(self.obj_opts[(c, r)])
            lv._add(o)
        lv.palette = [tuple(p) for p in self.palette]
        for (c, r), (kind, flip, grp, colr) in self.bg.items():
            lv.bg_objs.append(Obj(kind, c, r, flip=flip, group=grp, color=colr))
        for (c, r), (kind, flip, grp, colr) in self.fg.items():
            lv.fg_objs.append(Obj(kind, c, r, flip=flip, group=grp, color=colr))
        lv.theme = self.theme
        lv.theme_zones = [tuple(z) for z in self.zones]
        lv.start_pos = tuple(self.start_pos) if self.start_pos else None
        lv.portal_rows = self.live_portal_rows()
        lv.portal_look = {k: v for k, v in self.portal_looks.items()
                          if k in self.portal_keys()}
        for (c, r), v in self.texts.items():
            text, grp, size, front = text_parts(v)
            lv.text(c, r, text, grp, size, front)
        for (c, r), cfg in self.triggers.items():
            lv.triggers.append((c, r, dict(cfg)))
        for c, up in self.gravs.items():
            lv.grav(c, up)
        for c, v in self.speeds.items():
            lv.speed(c, v)
        end = self.finish if self.finish is not None else max(self.last_col() + 12, 40)
        lv.end_col = max(end, lv.sections[-1][1] + 4)
        lv.music = music_path(self.music)
        lv.music_name = self.music               # (to download it, if it's missing)

    def to_json(self):
        j = {
            "name": self.name, "author": self.author, "description": self.description,
            "start_mode": self.start_mode, "finish": self.finish,
            "cells": [[c, r, k, bool(f)] + ([g, col] if col else [g] if g else [])
                      for (c, r), (k, f, g, col) in sorted(self.cells.items())],
            "gravs": [[c, bool(u)] for c, u in sorted(self.gravs.items())],
            "portals": [[c, m] for c, m in sorted(self.portals.items())],
            "speeds": [[c, v] for c, v in sorted(self.speeds.items())],
        }
        if self.bg:
            j["background"] = [[c, r, k, bool(f)] + ([g, col] if col else [g] if g else [])
                               for (c, r), (k, f, g, col) in sorted(self.bg.items())]
        if self.fg:
            j["foreground"] = [[c, r, k, bool(f)] + ([g, col] if col else [g] if g else [])
                               for (c, r), (k, f, g, col) in sorted(self.fg.items())]
        if self.theme:
            j["theme"] = self.theme
        if self.zones:
            j["theme_zones"] = [list(z) for z in self.zones]
        if self.start_pos:
            j["start"] = list(self.start_pos)
        rows = self.live_portal_rows()
        if rows:
            j["portal_rows"] = dict(sorted(rows.items()))
        looks = {k: v for k, v in self.portal_looks.items() if k in self.portal_keys()}
        if looks:
            j["portal_looks"] = looks
        marks = sorted(m for m in self.dmarks if m in self.cells)
        if marks:
            j["d_blocks"] = [list(m) for m in marks]
        setups = [[c, r, o] for (c, r), o in sorted(self.obj_opts.items())
                  if (c, r) in self.cells and (self.cells[(c, r)][0] in PADS
                                               or self.cells[(c, r)][0] in ORBS)]
        if setups:
            j["obj_setup"] = setups
        if self.difficulty:
            j["difficulty"] = difficulty_text(self.difficulty, self.demon)
        if [tuple(p) for p in self.palette] != DEFAULT_PALETTE:
            j["palette"] = [list(p) for p in self.palette]
        if self.texts:
            j["texts"] = []
            for (c, r), v in sorted(self.texts.items()):
                t, g, size, front = text_parts(v)
                j["texts"].append([c, r, t, g] + ([size, front] if front else
                                                  [size] if size != 1.0 else []))
        if self.triggers:
            j["triggers"] = [[c, r, cfg] for (c, r), cfg in sorted(self.triggers.items())]
        if self.music:                        # (just its name: songs never go inside
            j["music"] = self.music           # level files - see Game.share)
        return j

    @classmethod
    def from_json(cls, j):
        d = cls(str(j.get("name", "Untitled"))[:NAME_MAX])
        d.description = str(j.get("description", ""))[:DESC_MAX]
        d.author = str(j.get("author", "") or "")[:NAME_MAX]
        diff, kind = parse_difficulty(j.get("difficulty"))
        d.difficulty = diff if diff in MAIN_DIFFICULTIES else ""
        d.demon = kind if d.difficulty == "DEMON" else ""
        sm = j.get("start_mode", "cube")
        d.start_mode = sm if sm in MODE_ORDER else "cube"
        fin = j.get("finish")
        d.finish = int(fin) if isinstance(fin, int) else None

        def cells_from(rows, kinds, out, colored=False, invis_ok=False):
            for item in rows or []:
                try:
                    c, r, k, f = item[:4]
                    g = int(item[4]) if len(item) > 4 else 0
                    col = int(item[5]) if len(item) > 5 else 0
                    c, r = int(c), int(r)
                except (TypeError, ValueError):
                    continue
                if k in kinds and 0 <= r < EDIT_ROWS and 0 <= c < MAX_COLS:
                    v = (k, bool(f), max(0, min(GROUP_MAX, g)))
                    if colored:
                        hidden = invis_ok and col >= INVISIBLE and k in COLORABLE
                        col = col - INVISIBLE if col >= INVISIBLE else col
                        v += ((col if 0 <= col < COLOR_SLOTS else 0)
                              + (INVISIBLE if hidden else 0),)
                    out[(c, r)] = v

        cells_from(j.get("cells"), CELL_KINDS, d.cells, colored=True, invis_ok=True)
        pal = j.get("palette")
        if isinstance(pal, list) and len(pal) == len(DEFAULT_PALETTE):
            try:
                d.palette = [tuple(max(0, min(255, int(v))) for v in p[:3]) for p in pal]
            except (TypeError, ValueError):
                d.palette = list(DEFAULT_PALETTE)
        cells_from(j.get("background"), BG_KINDS, d.bg, colored=True)
        cells_from(j.get("foreground"), BG_KINDS, d.fg, colored=True)
        d.theme = j.get("theme") if j.get("theme") in dict(THEMES) else ""
        for z in (j.get("theme_zones") or [])[:ZONES_MAX]:
            try:
                c0, r0, c1, r1 = (int(v) for v in z[:4])
                th = z[4]
            except (TypeError, ValueError, IndexError):
                continue
            if th in dict(THEMES) and 0 <= c0 <= c1 < MAX_COLS and 0 <= r0 <= r1 < EDIT_ROWS:
                d.zones.append([c0, r0, c1, r1, th])
        try:
            sc, sr = (int(v) for v in j["start"][:2])
            if 0 <= sc < MAX_COLS and 0 <= sr < EDIT_ROWS:
                d.start_pos = (sc, sr)
        except (KeyError, TypeError, ValueError):
            pass
        pr = j.get("portal_rows")
        if isinstance(pr, dict):
            for k, r in pr.items():
                kind, _, c = str(k).partition(":")
                if kind in ("mode", "grav", "speed", "dual") and c.isdigit() \
                        and isinstance(r, (int, float)) and not isinstance(r, bool) \
                        and 0 <= r < EDIT_ROWS:
                    d.portal_rows["%s:%d" % (kind, int(c))] = r     # (x.5 = between rows)
        for m in j.get("obj_setup") or []:
            try:
                c, r = int(m[0]), int(m[1])
            except (TypeError, ValueError, IndexError):
                continue
            if 0 <= c < MAX_COLS and 0 <= r < EDIT_ROWS and len(m) > 2:
                d.obj_opts[(c, r)] = clean_objsetup(m[2])
        for m in j.get("d_blocks") or []:
            try:
                c, r = int(m[0]), int(m[1])
            except (TypeError, ValueError, IndexError):
                continue
            if 0 <= c < MAX_COLS and 0 <= r < EDIT_ROWS:
                d.dmarks.add((c, r))
        pl = j.get("portal_looks")
        if isinstance(pl, dict):
            for k, v in pl.items():
                if str(k).startswith("mode:") and v in ("grav_down", "grav_up"):
                    d.portal_looks[str(k)] = v
        for item in j.get("texts") or []:
            try:
                c, r, t, g = int(item[0]), int(item[1]), str(item[2]), int(item[3])
            except (TypeError, ValueError, IndexError):
                continue
            if 0 <= r < EDIT_ROWS and 0 <= c < MAX_COLS and t:
                try:
                    size = float(item[4]) if len(item) > 4 else 1.0
                except (TypeError, ValueError):
                    size = 1.0
                d.texts[(c, r)] = text_parts((t[:TEXT_MAX], max(0, min(GROUP_MAX, g)), size,
                                              len(item) > 5 and bool(item[5])))
        for item in j.get("triggers") or []:
            try:
                c, r, cfg = int(item[0]), int(item[1]), clean_trigger(item[2])
            except (TypeError, ValueError, IndexError):
                continue
            if cfg and 0 <= r < EDIT_ROWS and 0 <= c < MAX_COLS:
                d.triggers[(c, r)] = cfg
        for c, u in j.get("gravs", []):
            if 0 <= int(c) < MAX_COLS:
                d.gravs[int(c)] = bool(u)
        for c, m in j.get("portals", []):
            if m in PORTAL_MODES and 0 < int(c) < MAX_COLS:
                d.portals[int(c)] = m
        for c, v in j.get("speeds", []):
            near = min(SPEED_VALUES, key=lambda s: abs(s - float(v)))
            if abs(near - float(v)) < 0.01 and 0 <= int(c) < MAX_COLS:
                d.speeds[int(c)] = near
        music = str(j.get("music", "") or "")
        if j.get("music_data"):               # (older level files carried their song inside)
            try:
                raw = base64.b64decode(j["music_data"])
                ext = os.path.splitext(music)[1] or ".mp3"
                music = store_music(raw=raw, name_hint=d.name, ext=ext)
            except Exception:
                music = ""
        d.music = os.path.basename(music)
        return d


def level_to_data(level, name):
    """Turn a built Level into editable data (used to copy built-in levels)."""
    d = LevelData(name)
    d.description = str(getattr(level.defn, "description", ""))[:DESC_MAX]
    d.start_mode = level.sections[0][0]
    for o in level.objs:
        if o.kind == "grav":
            d.gravs[o.col] = o.up
        elif o.kind == "speed":
            d.speeds[o.col] = o.val
        else:
            d.cells[(o.col, o.row)] = (o.kind, o.flip, o.group, o.color)
            if o.dmark:
                d.dmarks.add((o.col, o.row))
            if o.opts:
                d.obj_opts[(o.col, o.row)] = dict(o.opts)
    for o in level.bg_objs:
        d.bg[(o.col, o.row)] = (o.kind, o.flip, o.group, o.color)
    for o in getattr(level, "fg_objs", []):
        d.fg[(o.col, o.row)] = (o.kind, o.flip, o.group, o.color)
    d.theme = level.theme
    d.zones = [list(z) for z in getattr(level, "theme_zones", [])]
    d.start_pos = getattr(level, "start_pos", None)
    d.portal_rows = dict(getattr(level, "portal_rows", {}))
    d.portal_looks = dict(getattr(level, "portal_look", {}))
    d.palette = list(level.palette)
    for t in level.texts:
        d.texts[(t.col, t.row)] = (t.text, t.group, t.size, t.front)
    for c, r, cfg in level.triggers:
        d.triggers[(c, r)] = dict(cfg)
    for mode, col in level.sections[1:]:
        d.portals[col] = mode
    d.finish = level.end_col
    if level.music:
        d.music = os.path.basename(level.music)
    return d


class _AutoRun:
    """Just enough of a Game for a player to run through a level by itself."""
    noclip = False

    def __init__(self, level):
        self.level, self.dead, self.cp_section = level, False, 0

    def kill(self):
        self.dead = True

    def burst(self, *a, **k):
        pass

    def set_dual(self, on):
        pass


_auto_cache = {}


def plays_itself(data):
    """True if the level can be finished without pressing anything (an AUTO level).
    Runs the level with no input - fast: a level that needs input fails within a few
    seconds of play.  The answer is remembered for each version of a level."""
    try:
        key = hashlib.sha1(json.dumps(data.to_json(), sort_keys=True).encode()).hexdigest()
    except Exception:
        return False
    if key in _auto_cache:
        return _auto_cache[key]
    ok = False
    try:
        lv = Level(LevelDef(data.name, "CUSTOM", "", lambda l, d=data: d.build(l)))
        run, p = _AutoRun(lv), Player()
        p.respawn(lv, 0)
        lv.reset_runtime(p.x)
        end = lv.end_col * B
        for _ in range(40000):                   # (far longer than any level)
            if run.dead or p.x >= end:
                break
            lv.update(p.x, p.y)
            p.step(False, run)
        ok = not run.dead and p.x >= end and bool(data.cells)   # (an empty level isn't one)
    except Exception:
        ok = False
    _auto_cache[key] = ok
    return ok


def level_rating(data):
    """A level's rating: what it was rated when approved, AUTO if it plays itself, or
    UNRATED."""
    if data.difficulty:
        return data.difficulty
    return "AUTO" if plays_itself(data) else "UNRATED"


def custom_def(data, origin="CUSTOM"):
    """origin: "CUSTOM" = built by you in the editor, "OTHER" = imported level file."""
    what = "made in the editor" if origin == "CUSTOM" else "downloaded level"
    blurb = data.description or "%d objects  -  %s" % (data.object_count(), what)
    rating = level_rating(data)
    if origin == "OTHER" and rating != "UNRATED":       # a downloaded level shows its rating
        origin_tag = rating
    elif origin == "CUSTOM" and rating == "AUTO":       # yours: AUTO if it plays itself
        origin_tag = "AUTO"
    else:
        origin_tag = origin
    ld = LevelDef(data.name, origin_tag, blurb, lambda lv, d=data: data.build(lv))
    ld.demon = data.demon if origin_tag == "DEMON" else ""
    ld.description = data.description
    ld.path = data.path
    ld.author = data.author
    if origin == "OTHER" and data.author:
        ld.title = "%s by %s" % (data.name, data.author)
    prefix = "custom:" if origin == "CUSTOM" else "other:"
    ld.key = prefix + (os.path.basename(data.path) if data.path else "?")
    return ld


def load_custom_levels(directory=None):
    out = []
    directory = directory or LEVEL_DIR
    try:
        names = sorted(os.listdir(directory))
    except OSError:
        return out
    for fn in names:
        if not fn.endswith(".json") or fn.startswith("_"):     # "_..." = settings files
            continue
        path = os.path.join(directory, fn)
        try:
            with open(path) as f:
                d = LevelData.from_json(json.load(f))
            d.path = path
            out.append(d)
        except Exception:
            continue
    return out


def unique_level_path(name, directory=None):
    directory = directory or LEVEL_DIR
    base = slugify(name)
    path = os.path.join(directory, base + ".json")
    i = 2
    while os.path.exists(path):
        path = os.path.join(directory, "%s-%d.json" % (base, i))
        i += 1
    return path


def copy_name(name, taken):
    """'[Level Name] Copy' - or 'Copy 2', 'Copy 3'... if that name is already used."""
    cand = (name[:NAME_MAX - 5] + " Copy")
    n = 2
    while cand in taken:
        suffix = " Copy %d" % n
        cand = name[:NAME_MAX - len(suffix)] + suffix
        n += 1
    return cand


def slugify(name):
    s = "".join(ch.lower() if ch.isalnum() else "-" for ch in name).strip("-")
    while "--" in s:
        s = s.replace("--", "-")
    return s or "level"


# --------------------------------------------------------------------------
# Obstacle patterns.  Each takes (level, column, *args), places objects
# starting at `column` and returns how many columns it used (including the
# breathing room after it).
# --------------------------------------------------------------------------
# --- cube ---
def p_cube_spike(lv, c):
    lv.spike(c)
    return 9


def p_cube_double(lv, c):
    lv.spike(c, w=2)
    return 9


def p_cube_split(lv, c):
    lv.spike(c, w=2)
    lv.spike(c + 6)
    return 14


def p_cube_step(lv, c):
    lv.block(c, 0, 3, 1)
    return 10


def p_cube_stairs(lv, c):
    lv.block(c, 0, 2, 1)
    lv.block(c + 2, 0, 2, 2)
    lv.block(c + 4, 0, 2, 3)
    return 14


def p_cube_pad(lv, c):
    lv.pad(c)
    lv.block(c + 2, 0, 3, 2)
    return 12


def p_cube_orb(lv, c):
    lv.spike(c, w=5)
    lv.orb(c + 2, 1)
    return 13


def p_cube_orb2(lv, c):          # two orbs in a row over a long spike bed
    lv.spike(c, w=9)
    lv.orb(c + 2, 1)
    lv.orb(c + 6, 1)
    return 17


def p_cube_platform(lv, c):      # hop onto a long block, hop a spike on top
    lv.block(c, 0, 7, 1)
    lv.spike(c + 4, row=1)
    return 14


def p_cube_dorb(lv, c):          # a pad flings you up; the blue orb slams you back down
    lv.pad(c)                    # in time to land before the spikes
    lv.dorb(c + 2, 3)
    lv.spike(c + 5, w=3)
    return 14


def p_speed(lv, c, val):         # a speed portal (0.8, 1.0, 1.25, 1.5 or 1.8)
    lv.speed(c, val)
    return 7


# --- ship ---
def p_ship_gap(lv, c, fh, ch):
    if fh:
        lv.floor_pillar(c, fh)
    if ch:
        lv.ceil_pillar(c, ch)
    return 10


def p_ship_stairs(lv, c):
    lv.floor_pillar(c, 1)
    lv.floor_pillar(c + 4, 2)
    lv.floor_pillar(c + 8, 3)
    return 18


def p_ship_flip(lv, c):
    lv.grav(c, up=True)
    lv.spike(c + 6, w=4)
    lv.ceil_spike(c + 12, w=4)
    lv.grav(c + 20, up=False)
    return 28


# --- ball ---
def p_ball_floor(lv, c):
    lv.spike(c)
    return 9


def p_ball_ceil(lv, c):
    lv.ceil_spike(c)
    return 9


def p_ball_double(lv, c):
    lv.spike(c, w=2)
    return 9


def p_ball_pair(lv, c):
    lv.spike(c)
    lv.ceil_spike(c + 6)
    return 15


def p_ball_step(lv, c):
    lv.block(c, 0, 3, 1)
    return 10


def p_ball_cstep(lv, c):
    lv.ceil_pillar(c, 1, 3)
    return 10


# --- ufo ---
def p_ufo_floor(lv, c, h=3):
    lv.floor_pillar(c, h)
    return 11


def p_ufo_ceil(lv, c, h=4):
    lv.ceil_pillar(c, h)
    return 11


def p_ufo_gap(lv, c):
    lv.floor_pillar(c, 3)
    lv.ceil_pillar(c, 3)
    return 11


def p_ufo_spikes(lv, c):
    lv.spike(c, w=3)
    return 10


def p_ufo_flip(lv, c):
    lv.grav(c, up=True)
    lv.ceil_pillar(c + 8, 3)
    lv.floor_pillar(c + 14, 3)
    lv.grav(c + 18, up=False)
    return 26


# --- wave ---
WAVE_VARIANTS = {
    # (centre keypoints, gap keypoints) in rows, relative column
    "a": ([(0, 5), (12, 5), (28, 7.5), (38, 7.5), (56, 2.6), (66, 2.6), (72, 5)],
          [(0, 10), (12, 4.5), (64, 4.5), (72, 10)]),
    "b": ([(0, 5), (12, 5), (28, 2.6), (38, 2.6), (56, 7.5), (66, 7.5), (72, 5)],
          [(0, 10), (12, 4.5), (64, 4.5), (72, 10)]),
    "c": ([(0, 5), (12, 5), (22, 7.8), (32, 2.2), (42, 7.8), (52, 2.2), (60, 5), (72, 5)],
          [(0, 10), (12, 4.2), (60, 4.2), (72, 10)]),
}


def p_wave_tunnel(lv, c, variant="a"):
    centre, gap = WAVE_VARIANTS[variant]
    for k in range(0, 73):
        g_ = _interp(gap, k)
        c_ = _interp(centre, k)
        floor_h = int(math.floor(c_ - g_ / 2 + 1e-6))
        ceil_h = ROWS - int(math.ceil(c_ + g_ / 2 - 1e-6))
        if floor_h > 0:
            lv.block(c + k, 0, 1, floor_h)
        if ceil_h > 0:
            lv.block(c + k, ROWS - ceil_h, 1, ceil_h)
    return 80


def p_wave_zigzag(lv, c):
    lv.spike(c)
    lv.ceil_spike(c + 4)
    lv.spike(c + 8)
    lv.ceil_spike(c + 12)
    return 20


def p_wave_pillars(lv, c):
    lv.floor_pillar(c, 4)
    lv.ceil_pillar(c + 8, 4)
    lv.floor_pillar(c + 16, 4)
    lv.ceil_pillar(c + 24, 4)
    return 34


# --- robot ---
def p_robot_spike(lv, c):
    lv.spike(c)
    return 9


def p_robot_spikes(lv, c):
    lv.spike(c, w=3)
    return 10


def p_robot_tower(lv, c, h=2, w=3):
    lv.block(c, 0, w, h)
    return 10


def p_robot_stairs(lv, c):
    lv.block(c, 0, 2, 1)
    lv.block(c + 2, 0, 2, 2)
    lv.block(c + 4, 0, 2, 3)
    return 14


def p_robot_tower_spike(lv, c):
    lv.block(c, 0, 2, 3)
    lv.spike(c + 7, w=2)
    return 14


# --- spider ---
def p_spider_floor(lv, c):
    lv.spike(c)
    return 9


def p_spider_ceil(lv, c):
    lv.ceil_spike(c)
    return 9


def p_spider_block_floor(lv, c):
    lv.floor_pillar(c, 2)
    return 9


def p_spider_block_ceil(lv, c):
    lv.ceil_pillar(c, 2)
    return 9


def p_spider_pair(lv, c):
    lv.spike(c, w=2)
    lv.ceil_spike(c + 7, w=2)
    return 16


def p_spider_float(lv, c):
    lv.block(c, 4, 3, 1)
    return 10


# --- swing copter ---
def p_swing_pillars(lv, c, fh, ch):
    lv.floor_pillar(c, fh)
    lv.ceil_pillar(c, ch)
    return 11


def p_swing_spikes(lv, c):
    lv.spike(c, w=3)
    lv.ceil_spike(c + 6, w=3)
    return 15


def compose(lv, plan, lead=9, tail=6):
    """plan = [(mode, [(pattern_fn, *args), ...]), ...]"""
    col = 0
    lv.sections = []
    for mode, pats in plan:
        lv.sections.append((mode, col))
        c = col + lead
        for item in pats:
            fn, args = item[0], item[1:]
            c += fn(lv, c, *args)
        col = c + tail - 3
    lv.end_col = col + 3


# --------------------------------------------------------------------------
# The built-in levels
# --------------------------------------------------------------------------
def build_test_course(lv):
    """Every mode, hand-placed.  Columns are in blocks."""
    lv.sections = [
        ("cube", 0), ("ship", 78), ("ball", 148), ("ufo", 212),
        ("wave", 274), ("robot", 374), ("spider", 444), ("swing", 510),
        ("cube", 566),
    ]
    lv.end_col = 600

    # ===== CUBE (0-78): spikes, steps, a jump pad, a jump orb ===============
    lv.spike(14)
    lv.spike(22, w=2)
    lv.block(30, 0, 3, 1)             # step platform
    lv.pad(42)                        # yellow pad -> big jump
    lv.block(44, 0, 3, 2)             # tower you land on after the pad
    lv.spike(58, w=2)
    lv.spike(66, w=5)                 # 5-wide spike bed ...
    lv.orb(68, 1)                     # ... use the orb mid-air

    # ===== SHIP (78-148): pillars + gravity portals ==========================
    lv.floor_pillar(86, 4)
    lv.ceil_pillar(94, 4)
    lv.floor_pillar(102, 4)
    lv.ceil_pillar(102, 2)
    lv.grav(110, up=True)             # gravity flips upward
    lv.spike(116, w=4)
    lv.ceil_spike(122, w=4)
    lv.grav(130, up=False)            # back to normal
    lv.floor_pillar(134, 1)
    lv.floor_pillar(138, 2)
    lv.floor_pillar(142, 3)

    # ===== BALL (148-212): flip between floor and ceiling ====================
    lv.spike(160)
    lv.ceil_spike(170)
    lv.spike(178)
    lv.ceil_spike(184)
    lv.block(194, 0, 3, 1)            # step you can't roll over
    lv.spike(204, w=2)

    # ===== UFO (212-274): hop through gaps ===================================
    lv.floor_pillar(222, 3)
    lv.ceil_pillar(230, 4)
    lv.floor_pillar(238, 3)
    lv.ceil_pillar(238, 3)
    lv.spike(246, w=3)
    lv.grav(254, up=True)             # UFO now falls upward
    lv.ceil_pillar(262, 3)
    lv.floor_pillar(268, 3)
    lv.grav(272, up=False)

    # ===== WAVE (274-374): a winding tunnel then zig-zag spikes ===============
    centre = [(280, 5), (292, 5), (308, 7.5), (318, 7.5),
              (336, 2.6), (346, 2.6), (352, 5)]
    gap = [(280, 10), (292, 4.5), (344, 4.5), (352, 10)]
    for col in range(280, 353):
        g_ = _interp(gap, col)
        c_ = _interp(centre, col)
        floor_h = int(math.floor(c_ - g_ / 2 + 1e-6))
        ceil_h = ROWS - int(math.ceil(c_ + g_ / 2 - 1e-6))
        if floor_h > 0:
            lv.block(col, 0, 1, floor_h)
        if ceil_h > 0:
            lv.block(col, ROWS - ceil_h, 1, ceil_h)
    lv.spike(358)
    lv.ceil_spike(362)
    lv.spike(366)
    lv.ceil_spike(370)

    # ===== ROBOT (374-444): variable height jumps ============================
    lv.spike(382)
    lv.block(388, 0, 3, 2)
    lv.block(398, 0, 2, 3)
    lv.spike(408, w=2)
    lv.block(416, 0, 2, 1)            # staircase
    lv.block(418, 0, 2, 2)
    lv.block(420, 0, 2, 3)
    lv.spike(430, w=3)

    # ===== SPIDER (444-510): teleport between surfaces =======================
    lv.spike(452)
    lv.ceil_spike(460)
    lv.floor_pillar(468, 2)
    lv.ceil_pillar(476, 2)
    lv.spike(484, w=2)
    lv.ceil_spike(492, w=2)
    lv.block(500, 4, 3, 1)            # floating block: spider sticks to its underside

    # ===== SWING COPTER (510-566): flip gravity anywhere =====================
    lv.floor_pillar(518, 3)
    lv.ceil_pillar(518, 2)
    lv.floor_pillar(526, 2)
    lv.ceil_pillar(526, 3)
    lv.floor_pillar(534, 4)
    lv.ceil_pillar(534, 1)
    lv.floor_pillar(542, 1)
    lv.ceil_pillar(542, 4)
    lv.spike(550, w=3)
    lv.ceil_spike(556, w=3)

    # ===== final CUBE (566-600) ==============================================
    lv.spike(576)
    lv.spike(584, w=2)
    lv.block(592, 0, 2, 1)


def build_warm_up(lv):
    compose(lv, [
        ("cube", [(p_cube_spike,), (p_cube_double,), (p_cube_step,), (p_cube_split,),
                  (p_cube_pad,), (p_cube_spike,), (p_cube_orb,), (p_cube_double,)]),
        ("ship", [(p_ship_gap, 4, 0), (p_ship_gap, 0, 4), (p_ship_gap, 2, 2),
                  (p_ship_gap, 4, 0), (p_ship_stairs,), (p_ship_gap, 0, 4)]),
        ("cube", [(p_cube_stairs,), (p_cube_split,), (p_cube_orb,), (p_cube_step,),
                  (p_cube_double,)]),
    ])
    for c, r in ((61, 2), (138, 7), (213, 2)):
        lv.coin(c, r)                                    # coins (added in 0.9.1)


def build_flip_side(lv):
    compose(lv, [
        ("cube", [(p_cube_spike,), (p_cube_double,), (p_cube_split,)]),
        ("ball", [(p_ball_floor,), (p_ball_ceil,), (p_ball_pair,), (p_ball_step,),
                  (p_ball_double,), (p_ball_cstep,), (p_ball_pair,), (p_ball_floor,)]),
        ("spider", [(p_spider_floor,), (p_spider_ceil,), (p_spider_block_floor,),
                    (p_spider_block_ceil,), (p_spider_pair,), (p_spider_float,),
                    (p_spider_pair,)]),
        ("swing", [(p_swing_pillars, 3, 2), (p_swing_pillars, 2, 3),
                   (p_swing_pillars, 4, 1), (p_swing_pillars, 1, 4),
                   (p_swing_spikes,)]),
        ("ball", [(p_ball_pair,), (p_ball_cstep,), (p_ball_floor,)]),
        ("cube", [(p_cube_double,)]),
    ])
    for c, r in ((93, 7), (208, 2), (316, 7)):
        lv.coin(c, r)                                    # coins (added in 0.9.1)


def build_wave_runner(lv):
    compose(lv, [
        ("cube", [(p_cube_spike,), (p_cube_double,), (p_cube_step,)]),
        ("wave", [(p_wave_zigzag,), (p_wave_tunnel, "a"), (p_wave_pillars,)]),
        ("ship", [(p_ship_gap, 3, 3), (p_ship_gap, 4, 2)]),
        ("wave", [(p_wave_tunnel, "b"), (p_wave_zigzag,), (p_wave_tunnel, "a")]),
        ("cube", [(p_cube_split,)]),
    ])
    for c, r in ((108, 7), (241, 5), (375, 4)):
        lv.coin(c, r)                                    # coins (added in 0.9.1)


def build_robot_factory(lv):
    compose(lv, [
        ("cube", [(p_cube_pad,), (p_cube_orb,), (p_cube_split,)]),
        ("robot", [(p_robot_spike,), (p_robot_tower, 2, 3), (p_robot_stairs,),
                   (p_robot_spikes,), (p_robot_tower_spike,), (p_robot_tower, 3, 2)]),
        ("spider", [(p_spider_floor,), (p_spider_block_floor,), (p_spider_pair,),
                    (p_spider_block_ceil,)]),
        ("robot", [(p_robot_tower_spike,), (p_robot_stairs,), (p_robot_spikes,),
                   (p_robot_tower, 3, 2)]),
        ("ball", [(p_ball_pair,), (p_ball_step,)]),
        ("cube", [(p_cube_orb2,), (p_cube_double,)]),
    ])
    for c, r in ((80, 4), (200, 2), (274, 6)):
        lv.coin(c, r)                                    # coins (added in 0.9.1)


def build_turbo(lv):
    compose(lv, [
        ("cube", [(p_cube_spike,), (p_speed, 1.25), (p_cube_double,), (p_cube_step,),
                  (p_cube_orb,), (p_speed, 1.0), (p_cube_dorb,), (p_cube_double,),
                  (p_speed, 1.5), (p_cube_double,), (p_cube_step,), (p_speed, 1.0)]),
        ("ship", [(p_speed, 1.25), (p_ship_gap, 3, 3), (p_ship_gap, 4, 2),
                  (p_ship_gap, 2, 4), (p_ship_gap, 3, 3), (p_speed, 1.0)]),
        ("wave", [(p_speed, 1.5), (p_wave_zigzag,), (p_speed, 0.8), (p_wave_pillars,),
                  (p_speed, 1.0)]),
        ("ufo", [(p_speed, 1.25), (p_ufo_gap,), (p_ufo_floor,), (p_ufo_ceil,),
                 (p_speed, 1.0)]),
        ("cube", [(p_speed, 1.8), (p_cube_spike,), (p_cube_double,), (p_cube_step,),
                  (p_cube_spike,)]),
    ])
    for c, r in ((97, 0), (216, 6), (336, 2)):
        lv.coin(c, r)                                    # coins (added in 0.9.1)


def build_sky_high(lv):
    compose(lv, [
        ("ship", [(p_ship_gap, 4, 2), (p_ship_gap, 2, 4), (p_ship_gap, 3, 3),
                  (p_ship_flip,), (p_ship_stairs,), (p_ship_gap, 4, 2)]),
        ("ufo", [(p_ufo_floor,), (p_ufo_ceil,), (p_ufo_gap,), (p_ufo_spikes,),
                 (p_ufo_flip,)]),
        ("wave", [(p_wave_tunnel, "a"), (p_wave_zigzag,), (p_wave_tunnel, "b"),
                  (p_wave_pillars,)]),
        ("ufo", [(p_ufo_gap,), (p_ufo_floor, 4), (p_ufo_ceil, 3)]),
        ("ship", [(p_ship_gap, 3, 3), (p_ship_gap, 4, 2), (p_ship_gap, 2, 4)]),
        ("cube", [(p_cube_double,)]),
    ])
    for c, r in ((127, 4), (283, 8), (437, 3)):
        lv.coin(c, r)                                    # coins (added in 0.9.1)


def build_finale(lv):
    compose(lv, [
        ("cube", [(p_cube_split,), (p_cube_orb2,), (p_cube_pad,), (p_cube_platform,),
                  (p_cube_orb,)]),
        ("ship", [(p_ship_gap, 3, 3), (p_ship_gap, 4, 2), (p_ship_flip,),
                  (p_ship_gap, 2, 4)]),
        ("ball", [(p_ball_pair,), (p_ball_step,), (p_ball_cstep,), (p_ball_pair,)]),
        ("ufo", [(p_ufo_gap,), (p_ufo_flip,), (p_ufo_floor, 4)]),
        ("wave", [(p_wave_tunnel, "c"), (p_wave_zigzag,)]),
        ("robot", [(p_robot_tower, 3, 2), (p_robot_stairs,), (p_robot_spikes,),
                   (p_robot_tower_spike,), (p_robot_tower, 2, 3)]),
        ("spider", [(p_spider_pair,), (p_spider_block_floor,), (p_spider_block_ceil,),
                    (p_spider_float,), (p_spider_pair,)]),
        ("swing", [(p_swing_pillars, 3, 3), (p_swing_pillars, 2, 4),
                   (p_swing_pillars, 4, 2), (p_swing_spikes,)]),
        ("cube", [(p_cube_orb2,), (p_cube_split,)]),
    ])
    for c, r in ((158, 3), (348, 2), (538, 4)):
        lv.coin(c, r)                                    # coins (added in 0.9.1)


def build_golden_vault(lv):
    """The coin demon: locked until you have 20 coins from main levels.  Every mode at
    high speed, with tight gaps all the way."""
    compose(lv, [
        ("cube", [(p_speed, 1.5), (p_cube_double,), (p_cube_split,), (p_cube_orb2,),
                  (p_cube_dorb,), (p_cube_platform,), (p_cube_double,)]),
        ("ship", [(p_speed, 1.8), (p_ship_gap, 5, 3), (p_ship_gap, 2, 6), (p_ship_gap, 6, 2),
                  (p_ship_flip,), (p_ship_gap, 3, 5), (p_ship_gap, 5, 3)]),
        ("ball", [(p_ball_pair,), (p_ball_cstep,), (p_ball_double,), (p_ball_step,),
                  (p_ball_pair,)]),
        ("ufo", [(p_speed, 1.5), (p_ufo_gap,), (p_ufo_spikes,), (p_ufo_flip,),
                 (p_ufo_floor, 4), (p_ufo_ceil, 4)]),
        ("wave", [(p_speed, 1.8), (p_wave_tunnel, "c"), (p_wave_zigzag,),
                  (p_wave_pillars,)]),
        ("robot", [(p_robot_tower_spike,), (p_robot_spikes,), (p_robot_tower, 3, 2),
                   (p_robot_stairs,), (p_robot_tower_spike,)]),
        ("spider", [(p_speed, 1.8), (p_spider_pair,), (p_spider_block_ceil,),
                    (p_spider_float,), (p_spider_block_floor,), (p_spider_pair,)]),
        ("swing", [(p_speed, 1.8), (p_swing_pillars, 5, 3), (p_swing_pillars, 3, 5),
                   (p_swing_pillars, 5, 3), (p_swing_spikes,), (p_swing_pillars, 4, 4)]),
        ("cube", [(p_speed, 1.8), (p_cube_double,), (p_cube_orb2,), (p_cube_split,),
                  (p_cube_double,), (p_speed, 1.0)]),
    ])
    for c, r in ((203, 8), (447, 6), (807, 2)):    # (the 3rd: one jump in the 1x cube end)
        lv.coin(c, r)
    lv.theme = "vault"                  # gold everything, vault doors and stacks of gold
    lv.text(2, 6, "GOLDEN VAULT")
    lv.text(lv.end_col - 7, 5, "Vault Breached!")


# --------------------------------------------------------------------------
# Insane levels built with the newer objects: ramps, coins, triggers, text
# --------------------------------------------------------------------------
def boundary_heights(keys):
    """keys = [(column offset, height), ...]  ->  a height for every column boundary,
    moving at most 1 row per column (so ramps can join the steps)."""
    out = [keys[0][1]]
    for off, h in keys[1:]:
        while len(out) <= off:
            cur = out[-1]
            out.append(cur + (h > cur) - (h < cur))
    return out


def ramp_corridor(lv, c, floor_keys, ceil_keys, group=0):
    """Solid floor and ceiling (heights in rows) joined by 45-degree ramps.
    Ships and cubes can ride the slopes; the wave must not touch them."""
    fl = boundary_heights(floor_keys)
    ce = boundary_heights(ceil_keys)
    n = min(len(fl), len(ce)) - 1
    for i in range(n):
        a, b = fl[i], fl[i + 1]
        lo = min(a, b)
        if lo:
            lv.block(c + i, 0, 1, lo, group=group)
        if b > a:
            lv.ramp(c + i, a, "ramp_br", group=group)
        elif b < a:
            lv.ramp(c + i, b, "ramp_bl", group=group)
        a, b = ce[i], ce[i + 1]
        lo = min(a, b)
        if lo:
            lv.block(c + i, ROWS - lo, 1, lo, group=group)
        if b > a:
            lv.ramp(c + i, ROWS - a - 1, "ramp_tr", group=group)
        elif b < a:
            lv.ramp(c + i, ROWS - b - 1, "ramp_tl", group=group)
    return n


def gate(lv, c, floor, ceil, w=2, spikes=False):
    """A wall with a gap: `floor` rows from the bottom, `ceil` rows from the top.
    With spikes=True the gap is lined with spikes (their hitboxes are small)."""
    if floor:
        lv.block(c, 0, w, floor)
        if spikes:
            lv.spike(c, floor, w=w)
    if ceil:
        lv.block(c, ROWS - ceil, w, ceil)
        if spikes:
            lv.spike(c, ROWS - ceil - 1, flip=True, w=w)


def build_neon_gauntlet(lv):
    lv.sections = [("cube", 0), ("ship", 56), ("spider", 110), ("wave", 152),
                   ("cube", 208)]
    lv.end_col = 256
    lv.text(3, 6, "NEON GAUNTLET")
    lv.deco(0, 6, "ramp_br")
    lv.deco(1, 6, "block", w=1)

    # ===== CUBE at 1.25x: hops, a ramp hill, then running on the ceiling ======
    lv.speed(8, 1.25)
    lv.block(12, 0)
    lv.spike(13, w=2)
    lv.block(15, 0)
    lv.ramp(21, 0, "ramp_br")                 # a hill with a spike on top
    lv.block(22, 0, 3, 1)
    lv.ramp(25, 0, "ramp_bl")
    lv.spike(23, 1)
    lv.coin(23, 3)                            # coin 1: jump over the hilltop spike
    lv.spike(30, w=2)
    lv.grav(34, up=True)                      # now you run along the ceiling
    lv.spike(41, ROWS - 1, flip=True, w=2)
    lv.block(46, ROWS - 1, 3, 1)
    lv.spike(48, ROWS - 2, flip=True)
    lv.grav(52, up=False)
    lv.deco(36, 3, "block", w=12)

    # ===== SHIP: gates, then a spiked tunnel =================================
    gate(lv, 62, 5, 2)
    gate(lv, 70, 2, 5)
    gate(lv, 78, 4, 3)
    lv.block(84, 0, 10, 3)
    lv.spike(84, 3, w=10)
    lv.block(84, 8, 10, 2)
    lv.spike(84, 7, flip=True, w=10)
    lv.coin(89, 6)                            # coin 2: top of the tunnel
    gate(lv, 98, 6, 1)
    gate(lv, 105, 2, 4)

    # ===== SPIDER at 1x: alternating walls, then spikes on both sides =========
    lv.speed(110, 1.0)
    lv.block(116, 4, 1, 6)
    lv.block(121, 0, 1, 6)
    lv.block(126, 4, 1, 6)
    lv.block(131, 0, 1, 6)
    lv.spike(135, w=3)
    lv.spike(141, ROWS - 1, flip=True, w=3)
    lv.block(147, 5, 3, 1)

    # ===== WAVE through a sloped tunnel, in a circle of light =================
    lv.trigger(154, effect="close_circle", type="light", radius=6, time=1.0)
    c = 152
    ramp_corridor(lv, c,
                  [(0, 0), (8, 0), (12, 4), (15, 4), (19, 0), (21, 0), (25, 4), (28, 4),
                   (32, 0), (34, 0), (39, 5), (41, 5), (45, 1), (48, 1), (49, 0), (54, 0)],
                  [(0, 0), (6, 6), (8, 6), (12, 2), (15, 2), (19, 6), (21, 6), (25, 2),
                   (27, 2), (28, 3), (32, 7), (34, 7), (39, 2), (41, 2), (45, 6), (48, 6),
                   (54, 0)])
    lv.coin(c + 13, 6)                        # coin 3: the first flat bit of the tunnel
    lv.trigger(206, effect="open_circle", type="light", time=1.0)

    # ===== CUBE at 1.5x: a platform appears, a wall lifts out of the way ======
    lv.speed(210, 1.5)
    lv.trigger(212, type="reveal", group=2, show=True)
    lv.pad(219)
    lv.spike(221, w=9)
    lv.block(221, 1, 7, 1, group=2)
    lv.spike(225, 2, group=2)
    lv.block(240, 0, 1, 4, group=3)           # this wall...
    lv.trigger(230, type="move", group=3, dx=0, dy=4, time=0.4)   # ...moves up
    lv.spike(246, w=2)
    lv.text(251, 5, "GG!")


def build_inferno_circuit(lv):
    lv.sections = [("cube", 0), ("ufo", 20), ("ball", 66), ("swing", 106),
                   ("robot", 148), ("ship", 190)]
    lv.end_col = 246
    lv.text(3, 6, "INFERNO CIRCUIT")

    # ===== CUBE ==============================================================
    lv.spike(9, w=2)
    lv.spike(14, w=2)

    # ===== UFO: spiked gaps ==================================================
    gate(lv, 28, 2, 3, w=3, spikes=True)       # gap rows 3-5
    lv.coin(33, 5)                             # coin 1: between the gaps, up high
    gate(lv, 38, 4, 1, w=3, spikes=True)       # gap rows 5-7
    lv.spike(45, w=3)
    gate(lv, 51, 0, 5)                         # stay low
    lv.spike(52, w=1)
    gate(lv, 58, 3, 3, w=3)                    # gap rows 3-6

    # ===== BALL ==============================================================
    lv.spike(72)
    lv.spike(77, ROWS - 1, flip=True)
    lv.coin(80, 5)                             # coin 2: flip right through it
    lv.spike(82, w=2)
    lv.block(86, ROWS - 1, 7, 1)
    lv.spike(90, ROWS - 2, flip=True)
    lv.spike(94, w=2)
    lv.grav(98, up=True)
    lv.spike(100, w=2)
    lv.grav(103, up=False)

    # ===== SWING COPTER: gates with 3-row gaps =================================
    lv.trigger(106, type="light", effect="flicker_off", time=0.5)
    lv.trigger(112, type="light", effect="flicker_on", time=0.5)
    gate(lv, 112, 4, 3)                        # gap rows 4-6
    gate(lv, 119, 2, 5)                        # gap rows 2-4
    gate(lv, 126, 5, 2)                        # gap rows 5-7
    gate(lv, 133, 3, 4)                        # gap rows 3-5
    lv.spike(140, w=3)
    lv.spike(140, ROWS - 1, flip=True, w=3)

    # ===== ROBOT at 1.25x: high jumps, low ceilings ==========================
    lv.speed(148, 1.25)
    lv.spike(154, w=2)
    lv.block(164, 0, 2, 3)                     # hold for a big jump (plenty of run-up)
    lv.coin(164, 4)                            # coin 3: top of the tower
    lv.block(170, 6, 5, 4)                     # low ceiling - keep it small
    lv.spike(172, w=2)
    lv.block(181, 0, 3, 2)
    lv.spike(182, 2)

    # ===== SHIP at 1x: spiked corridor, then ride the ramps =====================
    lv.speed(190, 1.0)
    lv.block(196, 0, 13, 3)
    lv.spike(196, 3, w=13)
    lv.block(196, 8, 13, 2)
    lv.spike(196, 7, flip=True, w=13)
    ramp_corridor(lv, 212,
                  [(0, 0), (2, 0), (6, 4), (9, 4), (13, 7), (16, 7), (21, 2), (23, 2),
                   (25, 0), (30, 0)],
                  [(0, 0), (3, 3), (6, 3), (9, 3), (12, 0), (16, 0), (21, 5), (23, 5),
                   (30, 0)])
    lv.text(243, 5, "GG!")


def build_abyss_drift(lv):
    lv.sections = [("cube", 0), ("ship", 46), ("cube", 96), ("spider", 146),
                   ("swing", 186)]
    lv.end_col = 236
    lv.text(3, 6, "ABYSS DRIFT")

    # ===== CUBE at 1.5x: block hops ===========================================
    lv.speed(6, 1.5)
    lv.block(12, 0, 2, 1)
    lv.spike(14, w=2)
    lv.block(16, 0, 2, 1)
    lv.ramp(23, 0, "ramp_br")
    lv.block(24, 0, 2, 1)
    lv.ramp(26, 1, "ramp_br")
    lv.block(26, 0, 1, 1)
    lv.block(27, 0, 3, 2)
    lv.spike(30, w=4)
    lv.coin(31, 4)                            # coin 1: big jump off the stairs
    lv.spike(39, w=2)

    # ===== SHIP at 1.5x: up/down gravity, rising gates ========================
    gate(lv, 52, 4, 2)
    gate(lv, 59, 1, 5)
    lv.grav(64, up=True)
    gate(lv, 70, 5, 1)
    lv.coin(76, 3)                            # coin 2: dive low between the gates
    gate(lv, 80, 2, 4, spikes=True)
    lv.grav(86, up=False)
    gate(lv, 90, 3, 3)

    # ===== CUBE at 1x: flipping between floor and ceiling =====================
    lv.speed(96, 1.0)
    lv.spike(102, w=2)
    lv.grav(106, up=True)
    lv.spike(113, ROWS - 1, flip=True, w=2)
    lv.block(118, ROWS - 1, 2, 1)
    lv.grav(122, up=False)
    lv.spike(128, w=5)
    lv.orb(130, 1)
    lv.coin(131, 4)                           # coin 3: ride the orb up to it
    lv.pad(137)
    lv.dorb(139, 3)
    lv.spike(142, w=3)

    # ===== SPIDER at 1x =======================================================
    lv.block(152, 5, 1, 5)
    lv.block(157, 0, 1, 5)
    lv.block(162, 5, 1, 5)
    lv.spike(166, w=3)
    lv.spike(172, ROWS - 1, flip=True, w=3)
    lv.block(178, 0, 1, 5)
    lv.block(182, 5, 1, 5)

    # ===== SWING at 1.25x in the dark =========================================
    lv.speed(186, 1.25)
    lv.trigger(188, type="light", effect="close_circle", radius=7, time=0.8)
    gate(lv, 194, 4, 3)
    gate(lv, 201, 2, 5)
    gate(lv, 208, 5, 2)
    gate(lv, 215, 3, 4)
    lv.trigger(222, type="light", effect="open_circle", time=0.8)
    lv.spike(224, w=3)
    lv.spike(224, ROWS - 1, flip=True, w=3)
    lv.text(232, 5, "GG!")


def coral(lv, c, h, color):
    """A little background coral: a stack of blocks with a pointed top."""
    lv.deco(c, 0, "block", h=h, color=color)
    lv.deco(c - 1, 0, "ramp_br", color=color)
    lv.deco(c + 1, 0, "ramp_bl", color=color)
    lv.deco(c, h, "spike", color=color)


def build_axolotl_lagoon(lv):
    lv.theme = "underwater"
    lv.sections = [("cube", 0), ("ufo", 40), ("ship", 88), ("swing", 140), ("cube", 184)]
    lv.end_col = 228
    lv.text(3, 6, "AXOLOTL LAGOON")
    for i, c in enumerate(range(9, 226, 11)):          # coral along the sea floor
        coral(lv, c, 1 + (i * 7) % 3, (9, 4, 8, 3, 6)[i % 5])

    # ===== CUBE: a sandy hill ===================================================
    lv.spike(11)
    lv.spike(17, w=2)
    lv.ramp(23, 0, "ramp_br")
    lv.block(24, 0, 3, 1)
    lv.ramp(27, 0, "ramp_bl")
    lv.spike(25, 1)
    lv.coin(25, 3)                              # coin 1: over the hilltop spike
    lv.spike(32, w=2)

    # ===== UFO: swim through the rocks ==========================================
    gate(lv, 48, 2, 4)                          # gap rows 2-5
    gate(lv, 56, 4, 2)                          # gap rows 4-7
    lv.spike(62, w=3)
    gate(lv, 68, 2, 3, spikes=True)             # gap rows 3-5, spiky
    lv.coin(74, 7)                              # coin 2: up high between the rocks
    gate(lv, 78, 5, 1)                          # gap rows 5-8

    # ===== SHIP: a kelp tunnel you can ride ====================================
    gate(lv, 94, 4, 3)
    gate(lv, 101, 2, 4)
    ramp_corridor(lv, 108, [(0, 0), (3, 0), (6, 3), (9, 3), (12, 0), (16, 0)],
                  [(0, 0), (3, 3), (6, 3), (9, 3), (12, 6), (14, 6), (16, 0)])
    lv.coin(129, 7)                             # coin 3: hug the surface
    gate(lv, 130, 5, 2)                         # gap rows 5-7
    gate(lv, 136, 2, 5)                         # gap rows 2-4

    # ===== SWING: bob between the reefs ========================================
    gate(lv, 146, 4, 3)
    gate(lv, 153, 2, 5)
    gate(lv, 160, 5, 2)
    gate(lv, 167, 3, 4)
    lv.spike(174, w=3)
    lv.spike(174, ROWS - 1, flip=True, w=3)

    # ===== CUBE: bubble (orb) jumps home ========================================
    lv.spike(190, w=5)
    lv.orb(192, 1)
    lv.pad(200)
    lv.block(202, 0, 3, 2)
    lv.spike(210, w=2)
    lv.spike(216)
    lv.text(222, 5, "You found the axolotls!")


def build_dolphin_bay(lv):
    lv.theme = "ocean"
    lv.sections = [("cube", 0), ("wave", 34), ("ufo", 100), ("wave", 140), ("cube", 206)]
    lv.end_col = 238
    lv.text(3, 6, "DOLPHIN BAY")
    for i, c in enumerate(range(12, 232, 17)):          # rocks on the sea floor
        coral(lv, c, 1 + (i * 5) % 2, (7, 6, 1)[i % 3])

    # ===== CUBE ============================================================
    lv.spike(10)
    lv.spike(16, w=2)
    lv.coin(16, 2)                              # coin 1: jump through it over the spikes
    lv.block(22, 0, 3, 1)
    lv.spike(25, w=2)

    # ===== WAVE: a sloped channel, 4 rows wide ==============================
    ramp_corridor(lv, 40,
                  [(0, 0), (6, 0), (10, 4), (13, 4), (17, 0), (20, 0), (23, 3), (27, 3),
                   (30, 0), (33, 0), (37, 4), (40, 4), (44, 0), (50, 0)],
                  [(0, 0), (6, 6), (10, 2), (13, 2), (17, 6), (20, 6), (23, 3), (27, 3),
                   (30, 6), (33, 6), (37, 2), (40, 2), (44, 6), (46, 6), (50, 0)])
    lv.coin(51, 7)                              # coin 2: top of the first flat
    lv.spike(92)
    lv.ceil_spike(96)

    # ===== UFO =============================================================
    gate(lv, 108, 2, 4)                         # gap rows 2-5
    gate(lv, 116, 4, 2)                         # gap rows 4-7
    lv.spike(122, w=3)
    gate(lv, 128, 3, 3)                         # gap rows 3-6

    # ===== WAVE: the channel narrows to 3 rows ===============================
    ramp_corridor(lv, 146,
                  [(0, 0), (5, 0), (9, 4), (13, 4), (16, 1), (18, 1), (22, 5), (24, 5),
                   (28, 1), (30, 1), (31, 0), (36, 0)],
                  [(0, 0), (5, 5), (9, 1), (11, 1), (13, 3), (16, 6), (18, 6), (22, 2),
                   (24, 2), (28, 6), (30, 6), (36, 0)])
    lv.coin(169, 6)                             # coin 3: the narrowest flat
    lv.floor_pillar(188, 4)
    lv.ceil_pillar(195, 4)

    # ===== CUBE home =========================================================
    lv.spike(214)
    lv.block(220, 0, 2, 1)
    lv.spike(222, w=2)
    lv.text(233, 5, "Splash!")


def build_chopper_city(lv):
    lv.theme = "city"
    lv.sections = [("cube", 0), ("swing", 40), ("ship", 92), ("spider", 132),
                   ("swing", 170), ("cube", 226)]
    lv.end_col = 262
    lv.text(3, 6, "CHOPPER CITY")

    # ===== CUBE at 1.25x: over the rooftops ==================================
    lv.speed(6, 1.25)
    lv.block(12, 0)
    lv.spike(13, w=2)
    lv.block(15, 0)
    lv.block(19, 0)                             # step up onto a roof...
    lv.block(20, 0, 3, 2)
    lv.coin(21, 4)                              # coin 1: jump on the roof to grab it
    lv.spike(23, w=2)                           # ...then leap off it
    lv.spike(30, w=3)

    # ===== SWING: weave between the towers ===================================
    gate(lv, 46, 4, 3)                          # gap rows 4-6
    gate(lv, 53, 2, 5)                          # gap rows 2-4
    gate(lv, 60, 5, 2)                          # gap rows 5-7
    lv.coin(57, 7)                              # coin 2: fly high between towers
    gate(lv, 67, 3, 4)                          # gap rows 3-5
    gate(lv, 74, 2, 3, spikes=True)             # gap rows 3-5, spiky
    gate(lv, 81, 4, 1, spikes=True)             # gap rows 5-7, spiky

    # ===== SHIP: between skyscrapers ===========================================
    gate(lv, 98, 4, 3)
    gate(lv, 104, 1, 6)                         # gap rows 1-3
    gate(lv, 111, 5, 2)                         # gap rows 5-7
    lv.block(116, 0, 10, 2)                     # spiky street canyon
    lv.spike(116, 2, w=10)
    lv.block(116, 7, 10, 3)
    lv.spike(116, 6, flip=True, w=10)
    gate(lv, 128, 3, 4)

    # ===== SPIDER: scaffolding =================================================
    lv.block(138, 4, 1, 6)
    lv.block(143, 0, 1, 6)
    lv.block(148, 4, 1, 6)
    lv.block(153, 0, 1, 6)
    lv.spike(157, w=3)
    lv.spike(163, ROWS - 1, flip=True, w=3)

    # ===== SWING at 1.5x: rush hour ============================================
    lv.speed(170, 1.5)
    gate(lv, 178, 4, 3)
    gate(lv, 186, 2, 5)
    gate(lv, 194, 5, 2)
    lv.coin(191, 7)                             # coin 3: up by the rooftops
    gate(lv, 202, 3, 4)
    gate(lv, 210, 1, 6)
    gate(lv, 218, 4, 2)

    # ===== CUBE at 1.25x: touchdown =============================================
    lv.speed(226, 1.25)
    lv.spike(234, w=2)                          # room to land after the swing first
    lv.block(241, 0, 4, 1)                      # hop onto a rooftop, run off the end...
    lv.spike(250, w=2)                          # ...then clear these with room to spare
    lv.text(258, 5, "Touchdown!")


def build_crystal_caverns(lv):
    lv.theme = "crystal"
    lv.sections = [("cube", 0), ("spider", 34), ("ufo", 80), ("spider", 120),
                   ("ball", 170), ("cube", 214)]
    lv.end_col = 252
    lv.text(3, 6, "CRYSTAL CAVERNS")

    # ===== CUBE at 1.25x ===================================================
    lv.speed(6, 1.25)
    lv.spike(11, w=2)
    lv.spike(19, w=2)
    lv.spike(27, w=2)

    # ===== SPIDER at 1x: a crystal maze ======================================
    lv.speed(34, 1.0)
    lv.block(40, 4, 1, 6)                       # ceiling wall: stay on the floor
    lv.block(45, 0, 1, 6)                       # floor wall: be on the ceiling
    lv.block(50, 4, 1, 6)
    lv.coin(53, 0)                              # coin 1: wait until the last moment
    lv.block(55, 0, 1, 6)
    lv.spike(59, w=3)
    lv.spike(64, ROWS - 1, flip=True, w=3)
    lv.ramp(69, 0, "ramp_br")                   # a crystal hump to scuttle over
    lv.block(70, 0)
    lv.ramp(71, 0, "ramp_bl")
    lv.spike(70, ROWS - 1, flip=True)

    # ===== UFO: spiky gaps ===================================================
    gate(lv, 88, 2, 3, w=3, spikes=True)        # gap rows 3-5
    gate(lv, 96, 4, 1, w=3, spikes=True)        # gap rows 5-7
    gate(lv, 104, 1, 4, w=2)                    # gap rows 1-5
    gate(lv, 111, 3, 2, w=3, spikes=True)       # gap rows 4-6

    # ===== SPIDER at 1.25x: the deep caves ====================================
    lv.speed(120, 1.25)
    lv.block(126, 4, 1, 6)
    lv.block(131, 0, 1, 6)
    lv.block(136, 4, 1, 6)
    lv.block(141, 0, 1, 6)
    lv.block(146, 4, 1, 6)
    lv.spike(150, w=3)
    lv.spike(156, ROWS - 1, flip=True, w=3)
    lv.block(162, 3, 2, 4)                      # a floating crystal
    lv.coin(164, ROWS - 1)                      # coin 2: on the ceiling past it

    # ===== BALL at 1.25x =====================================================
    lv.spike(176)
    lv.spike(184, ROWS - 1, flip=True)
    lv.coin(188, 5)                             # coin 3: flip through it
    lv.spike(192, w=2)
    lv.spike(200, ROWS - 1, flip=True, w=2)
    lv.spike(208)

    # ===== CUBE at 1.25x: the way out =========================================
    lv.spike(222, w=2)
    lv.block(230, 0, 4, 1)
    lv.spike(239, w=2)
    lv.text(247, 5, "You escaped!")


def build_backyard_pups(lv):
    lv.theme = "backyard"
    lv.sections = [("cube", 0), ("robot", 34), ("ship", 84), ("robot", 124),
                   ("ufo", 176), ("cube", 212)]
    lv.end_col = 252
    lv.text(3, 6, "BACKYARD PUPS")

    # ===== CUBE at 1.25x ===================================================
    lv.speed(6, 1.25)
    lv.spike(11)
    lv.spike(19, w=2)
    lv.spike(27, w=2)

    # ===== ROBOT at 1x: over the garden furniture =============================
    lv.speed(34, 1.0)
    lv.block(41, 0, 2, 2)                       # a medium jump
    lv.spike(47, w=2)
    lv.block(57, 0, 2, 3)                       # hold for a big jump (plenty of run-up)
    lv.coin(57, 4)                              # coin 1: on top of the tall box
    lv.block(64, 6, 5, 4)                       # a low branch - keep the hop small
    lv.spike(65, w=2)
    lv.block(74, 0, 3, 1)
    lv.spike(75, 1)

    # ===== SHIP: over the hedges ==============================================
    gate(lv, 90, 4, 3)
    gate(lv, 97, 2, 5)
    gate(lv, 104, 2, 3, spikes=True)            # gap rows 3-5, spiky
    gate(lv, 111, 5, 2)
    lv.coin(115, 8)                             # coin 2: up by the tree tops

    # ===== ROBOT at 1.25x: the doghouse run ===================================
    lv.speed(124, 1.25)
    lv.spike(130, w=2)
    lv.block(141, 0, 2, 3)                      # big jump (plenty of run-up)
    lv.spike(149, w=2)
    lv.ramp(155, 0, "ramp_br")                  # the doghouse roof
    lv.block(156, 0)
    lv.ramp(157, 0, "ramp_bl")
    lv.coin(156, 3)                             # coin 3: leap off the roof
    lv.block(164, 6, 4, 4)                      # low branch
    lv.spike(165, w=2)
    lv.spike(171, w=2)

    # ===== UFO: chasing the ball ===============================================
    gate(lv, 184, 2, 3, w=3, spikes=True)       # gap rows 3-5
    gate(lv, 192, 4, 1, w=3, spikes=True)       # gap rows 5-7
    gate(lv, 200, 1, 4, w=2)                    # gap rows 1-5

    # ===== CUBE at 1.25x: home time ============================================
    lv.speed(212, 1.25)
    lv.spike(220, w=2)
    lv.spike(228, w=2)
    lv.spike(236, w=2)
    lv.text(247, 5, "Good dog!")


# --------------------------------------------------------------------------
# Demons.  TOP_DEMONS is the demon list, hardest first: TOP_DEMONS[0] is the
# "Top 1".  Beating whatever level is Top 1 at the time earns the Crown cube for
# good - it stays unlocked even if a new level takes the Top 1 spot later.
# --------------------------------------------------------------------------
# The official level ranks (hardest first).  RANKED_LEVELS[0] is the "Top 1":
# beating it earns the Crown cube.  Shown in the level select's "Ranks" tab.
RANKED_LEVELS = [
    dict(name="Velocity Finish", maker="AugmentedMagic", verifier="AXO",
         victors=["AXO"], frame_perfects="0"),
    dict(name="Velocity Battle", maker="AugmentedMagic", verifier="AXO",
         victors=["AXO"], frame_perfects="0"),
    dict(name="Neon Gauntlet", maker="Claude", verifier="AXO",
         victors=["AXO"], frame_perfects="1 (60 Hz)"),
    dict(name="Chopper City", maker="Claude", verifier="AXO",
         victors=["AXO"], frame_perfects="0"),
    dict(name="Inferno Circuit", maker="Claude", verifier="AXO",
         victors=["AXO"], frame_perfects="0"),
]
for _r in RANKED_LEVELS:
    _r.setdefault("kind", "ingame")
    _r.setdefault("id", _r["name"])
TOP_DEMONS = [r["name"] for r in RANKED_LEVELS]          # hardest first: [0] is the Top 1

# Completions earned before a level was added to the game: account name -> 100 percent.
# (Accounts live on each computer, so this goes to any account with that name.)
VERIFIED_COMPLETIONS = {"main:velocity-finish.json": ["AXO"]}   # save key -> accounts

# Levels that moved: old save key -> new one (progress and coins move with them).
# Velocity Battle and Velocity Finish were built in; they're main levels now.
MOVED_LEVELS = {"Velocity Battle": "main:velocity-battle.json",
                "Velocity Finish": "main:velocity-finish.json",
                # (its online copy, levels/velocity-finish.json, was merged into it)
                "other:velocity-finish.json": "main:velocity-finish.json"}


# Where each built-in level's portals are drawn ("kind:col" -> row): the height a solver
# run went through them at, so they sit on the main path.  (Not listed: automatic.)
BUILTIN_PORTAL_ROWS = {
    "build_warm_up": {"mode:97": 0, "mode:177": 0},
    "build_flip_side": {"mode:44": 0, "mode:142": 9, "mode:232": 0, "mode:303": 0, "mode:349":
        9},
    "build_wave_runner": {"mode:40": 0, "mode:186": 0, "mode:218": 0, "mode:410": 0},
    "build_robot_factory": {"mode:51": 0, "mode:130": 0, "mode:185": 0, "mode:245": 0,
        "mode:282": 9},
    "build_turbo": {"speed:18": 0, "speed:57": 0, "speed:87": 0, "speed:113": 0, "mode:123": 0,
        "speed:132": 0, "speed:179": 0, "mode:189": 0, "speed:198": 0, "speed:225": 0,
        "speed:266": 0, "mode:276": 0, "speed:285": 0, "speed:325": 0, "mode:335": 0,
        "speed:344": 0},
    "build_sky_high": {"grav:39": 0, "grav:59": 9, "mode:98": 0, "grav:150": 0, "grav:168": 9,
        "mode:179": 0, "mode:405": 0, "mode:450": 0, "mode:492": 0},
    "build_axolotl_lagoon": {"mode:40": 0, "mode:88": 0, "mode:140": 1, "mode:184": 9},
    "build_dolphin_bay": {"mode:34": 0, "mode:100": 9, "mode:140": 0, "mode:206": 0},
    "build_finale": {"mode:82": 0, "grav:111": 0, "grav:131": 9, "mode:152": 0, "mode:214": 0,
        "grav:234": 0, "grav:252": 9, "mode:274": 0, "mode:386": 0, "mode:456": 0, "mode:528":
        0, "mode:588": 0},
    "build_neon_gauntlet": {"speed:8": 0, "grav:34": 1, "grav:52": 9, "mode:56": 3, "mode:110":
        0, "speed:110": 0, "mode:152": 0, "mode:208": 9, "speed:210": 7},
    "build_inferno_circuit": {"mode:20": 0, "mode:66": 0, "grav:98": 9, "grav:103": 9,
        "mode:106": 2, "mode:148": 9, "speed:148": 9, "mode:190": 0, "speed:190": 0},
    "build_chopper_city": {"speed:6": 0, "mode:40": 1, "mode:92": 9, "mode:132": 2, "mode:170":
        0, "speed:170": 0, "mode:226": 9, "speed:226": 9},
    "build_crystal_caverns": {"speed:6": 0, "mode:34": 0, "speed:34": 0, "mode:80": 0,
        "mode:120": 0, "speed:120": 0, "mode:170": 0, "mode:214": 9},
    "build_backyard_pups": {"speed:6": 0, "mode:34": 0, "speed:34": 0, "mode:84": 0,
        "mode:124": 0, "speed:124": 0, "mode:176": 0, "mode:212": 0, "speed:212": 0},
    "build_abyss_drift": {"speed:6": 0, "mode:46": 1, "grav:64": 1, "grav:86": 4, "mode:96": 1,
        "speed:96": 1, "grav:106": 0, "grav:122": 9, "mode:146": 0, "mode:186": 0, "speed:186":
        0},
    "build_golden_vault": {"speed:9": 0, "mode:96": 0, "speed:105": 1, "grav:142": 4,
        "grav:162": 8, "mode:193": 1, "mode:264": 0, "speed:273": 0, "grav:301": 0, "grav:319":
        9, "mode:352": 0, "speed:361": 0, "mode:505": 0, "mode:579": 0, "speed:588": 0,
        "mode:658": 0, "speed:667": 1, "mode:736": 9, "speed:745": 0, "speed:801": 0},
}

# Mode portals drawn as something else, e.g. {"mode:230": "grav_down"} (a level file
# can say the same with "portal_looks" - Velocity Finish does).
BUILTIN_PORTAL_LOOKS = {}


LEVELS = [
    LevelDef("Test Course", "TEST", "Every game mode, in order, plus pads, orbs and portals",
             build_test_course),
    LevelDef("Warm Up", "EASY", "Cube and ship basics - a gentle start", build_warm_up),
    LevelDef("Flip Side", "NORMAL", "Ball, spider and swing copter: all about gravity",
             build_flip_side),
    LevelDef("Wave Runner", "NORMAL", "Tap to weave the wave through tunnels and spikes",
             build_wave_runner),
    LevelDef("Robot Factory", "HARD", "Precise robot jumps, spiders and a few orbs",
             build_robot_factory),
    LevelDef("Turbo Charge", "HARD", "Speed portals from 0.8x to 1.8x, plus a down orb",
             build_turbo),
    LevelDef("Sky High", "HARD", "Ship, UFO and wave through tight corridors", build_sky_high),
    LevelDef("Axolotl Lagoon", "HARD", "An underwater swim with the axolotls - beat it to "
             "unlock the Pink Axolotl ship", build_axolotl_lagoon),
    LevelDef("Dolphin Bay", "HARD", "Ride the wave with a pod of dolphins - beat it to "
             "unlock the Dolphin wave", build_dolphin_bay),
    LevelDef("Grand Finale", "INSANE", "All eight modes, no mercy", build_finale),
    LevelDef("Neon Gauntlet", "INSANE", "Ramps, ceiling runs, a spider maze and a wave in the "
             "dark - 3 coins", build_neon_gauntlet),
    LevelDef("Inferno Circuit", "INSANE", "UFO gaps, ball flips, swing gates, robot towers, "
             "sloped ship tunnel - 3 coins", build_inferno_circuit),
    LevelDef("Chopper City", "INSANE", "Swing through a city at night with helicopters "
             "overhead - beat it to unlock the Axo-Copter", build_chopper_city),
    LevelDef("Crystal Caverns", "INSANE", "Scuttle through glowing caves - beat it to unlock "
             "the Crystal Monster spider", build_crystal_caverns),
    LevelDef("Backyard Pups", "INSANE", "Romp around a backyard full of puppies - beat it to "
             "unlock the Puppy Bot robot", build_backyard_pups),
    LevelDef("Abyss Drift", "INSANE", "Gravity-flipping cube and ship, then a swing in the "
             "dark - 3 coins", build_abyss_drift),
    LevelDef("Golden Vault", "HARD-DEMON", "COIN DEMON  -  collect 20 coins in main levels to "
             "unlock it  -  3 coins", build_golden_vault),
]
LEVELS[-1].need_coins = 20       # Golden Vault: main-level coins needed before you can play



def apply_rank_titles():
    """Show each built-in level's rank in its title ("#3  Neon Gauntlet"), or just its
    plain name if it is not ranked.  Re-run whenever the ranks change."""
    for _d in LEVELS:                    # ranked levels show their rank: "#3  Neon Gauntlet"
        _d.title = ("#%d  %s" % (TOP_DEMONS.index(_d.name) + 1, _d.name)
                    if _d.name in TOP_DEMONS else _d.name)


RANK_SLOTS = ["first", "second", "third", "fourth", "fifth", "sixth", "seventh", "eighth",
              "ninth", "tenth", "eleventh", "twelfth", "thirteenth", "fourteenth",
              "fifteenth", "sixteenth", "seventeenth", "eighteenth", "nineteenth",
              "twentieth"]                       # the hardest-levels list: up to 20


def parse_rank_ref(ref):
    """"online:grief" -> ("online", "grief");  "ingame:Neon Gauntlet" (or just the
    name) -> ("ingame", "Neon Gauntlet")."""
    kind, sep, rest = ref.partition(":")
    if sep and kind.strip().lower() in ("online", "ingame"):
        return kind.strip().lower(), rest.strip()
    return "ingame", ref.strip()


def _rank_entry(kind, ident, info):
    info = info if isinstance(info, dict) else {}
    vic = info.get("victors")
    return {
        "kind": kind, "id": ident, "name": ident,
        "maker": str(info.get("maker", "")).strip() or "unknown",
        "verifier": str(info.get("verifier", "")).strip() or "unknown",
        "victors": [str(v).strip() for v in vic if str(v).strip()]
                   if isinstance(vic, list) else [],
        "frame_perfects": str(info.get("frame_perfects", "")).strip() or "unknown",
    }


def set_ranks(entries):
    """Replace the official ranks (hardest first) from the GitHub hardest-levels list.

    The list is {"first": "ingame:Velocity Finish", "second": "online:grief", ...,
    "twentieth": "", "info": {"ingame:Velocity Finish": {"maker": ..., "verifier": ...,
    "victors": [...], "frame_perfects": ...}}}.  "ingame:" names a built-in or main
    level, "online:" a level in the repo's levels/ folder (its file name, or its name).
    Blank slots are skipped.  (The older {"ranks": [{"name": ...}, ...]} list works too.)
    Returns True if a valid, non-empty list was applied; otherwise the built-in ranks
    are left untouched (being offline, or a broken file, falls back to them).
    """
    clean = []
    if isinstance(entries, dict) and any(k in entries for k in RANK_SLOTS):
        info = entries.get("info") if isinstance(entries.get("info"), dict) else {}
        for slot in RANK_SLOTS:
            ref = entries.get(slot)
            if not isinstance(ref, str) or not ref.strip():
                continue                                  # a blank spot: not read
            kind, ident = parse_rank_ref(ref)
            if ident:
                clean.append(_rank_entry(kind, ident, info.get(ref.strip())))
    else:
        if isinstance(entries, dict):
            entries = entries.get("ranks")
        if not isinstance(entries, list):
            return False
        for e in entries:
            if isinstance(e, dict) and str(e.get("name", "")).strip():
                clean.append(_rank_entry("ingame", str(e["name"]).strip(), e))
    if not clean:
        return False
    RANKED_LEVELS[:] = clean
    TOP_DEMONS[:] = [r["name"] for r in RANKED_LEVELS]
    apply_rank_titles()
    return True


class RankStub:
    """A ranked online level you haven't downloaded yet (Ranks tab)."""
    def __init__(self, entry, found):
        self.entry, self.found = entry, found       # found: the online level, or None
        self.name = found["name"] if found else entry["id"]
        self.title, self.key, self.path, self.difficulty = self.name, "", None, "UNRATED"


apply_rank_titles()
# --------------------------------------------------------------------------
# Player
# --------------------------------------------------------------------------
class Player:
    def __init__(self):
        self.x = 0.0
        self.y = 240.0
        self.vy = 0.0
        self.g = 1
        self.mode = "cube"
        self.w, self.h = SIZE["cube"]
        self.section = 0
        self.on_ground = False
        self.alive = True
        self.rot = 0.0
        self.buffer = 0
        self.anim = 0
        self.robot_jumping = False
        self.robot_t = 0
        self.wave_dir = 1            # +1 = toward gravity (down), -1 = away (up)
        self.speed_mult = 1.0        # set by speed portals
        self.used_orbs = frozenset()
        self.coins = frozenset()     # coins picked up this attempt: {(col, row)}
        self.mini = False            # mini wave
        self.wave_hold = False       # wave control: False = click to switch, True = hold to rise
        self.wave_t = 0              # wave animation: frames left of a turn (see wave_turn)
        self.wave_sign = 0           # which way the wave was last moving (+1 down, -1 up)
        self.wave_from = self.wave_shown = 0.0
        self.trail = deque(maxlen=28)
        self.ceil = CEIL             # y of this level's ceiling (set on respawn)
        self.dash = 0                # frames into a dash-orb dash (0 = not dashing)
        self.touching = frozenset()  # pads touched last frame (some only fire on arrival)
        self.twin = False            # True for dual mode's second player
        self.clicked = False         # the button was pressed this frame (click pads)

    @property
    def speed(self):
        return SPEED * self.speed_mult

    def clone(self):
        c = copy.copy(self)
        c.trail = deque(maxlen=28)      # visual only
        return c

    # ---- state management ------------------------------------------------
    def rect(self):
        return pygame.Rect(int(round(self.x - self.w / 2)),
                           int(round(self.y - self.h / 2)), self.w, self.h)

    def set_mode(self, mode):
        self.mini = mode == "miniwave"       # the mini wave: small, and twice as steep
        if self.mini:
            mode = "wave"
        self.mode = mode
        self.w, self.h = MINI_WAVE_SIZE if self.mini else SIZE[mode]
        half = self.h / 2
        self.y = min(self.y, FLOOR - half)
        if mode in CEIL_MODES:
            self.y = max(self.y, self.ceil + half)
        self.robot_jumping = False
        self.dash = 0
        self.robot_t = 0
        self.wave_dir = 1
        self.wave_t = self.wave_sign = 0
        self.trail.clear()

    def respawn(self, level, sec):
        mode, _ = level.sections[sec]
        self.section = sec
        self.x = level.start_x if sec == 0 else float(level.starts_px[sec])
        self.speed_mult = level.speed_at(self.x)
        self.ceil = level.ceil_y
        self.y = 240.0
        self.vy = 0.0
        self.g = 1
        self.rot = 0.0
        self.alive = True
        self.buffer = 0
        self.anim = 0
        self.used_orbs = frozenset()
        self.touching = frozenset()
        self.coins = frozenset()
        self.set_mode(mode)
        if mode in ("cube", "robot", "ball", "spider"):
            self.y = FLOOR - self.h / 2
            self.on_ground = True
        else:
            self.on_ground = False
        if sec == 0 and level.start_pos:          # a START placed in the editor
            top = FLOOR - (level.start_pos[1] + 1) * B
            half = self.h / 2
            self.y = top + B - half if self.on_ground else top + B / 2
            self.y = max(level.ceil_y + half, min(FLOOR - half, self.y))

    def enter_section(self, idx, game):
        self.section = idx
        mode = game.level.sections[idx][0]
        game.cp_section = idx
        self.set_mode(mode)
        self.g = -1 if self.twin else 1          # (the second player: inverse gravity)
        self.vy = 0.0
        self.rot = 0.0

    def bounce(self, up, power):
        """Pads and orbs.  `up` kicks you away from gravity, otherwise toward it.
        Works in every mode: the wave (which only has a direction) is simply pointed
        up or down, the others get a velocity kick that their own physics then plays out."""
        if self.mode == "wave":
            self.wave_dir = -1 if up else 1
            self.vy = self.speed * self.g * self.wave_dir
        else:
            self.vy = (-power if up else power) * self.g
        self.on_ground = False
        self.robot_jumping = False

    def pad_orb(self, fx, power, level, angle=0):
        """Do what a pad or orb does (see PAD_FX / ORB_FX)."""
        self.robot_jumping = False
        if fx in ("dash", "gdash"):
            if fx == "gdash":
                self.g = -self.g
            # a dash orb flies the way it points (turned in the editor; 0 = straight ahead)
            a = max(-DASH_ANGLE_MAX, min(DASH_ANGLE_MAX, angle))
            self.dash_vy = -math.tan(math.radians(a)) * self.speed
            self.vy = self.dash_vy
            self.dash = 1
            self.on_ground = False
            return
        self.dash = 0
        if fx == "up":
            self.bounce(True, power)
        elif fx == "down":
            self.bounce(False, power)
        elif fx == "grav":                    # flip gravity, pushed toward the new floor
            self.g = -self.g
            self.bounce(False, power)
        elif fx == "flip":                    # green orb: flips gravity only - you keep
            self.g = -self.g                  # moving the way you were, and gravity
            self.on_ground = False            # starts pulling you the other way
        elif fx == "spider":                  # just like a spider click
            self.spider_teleport(level)
            if self.mode == "wave":
                self.wave_dir = 1

    # ---- per-mode controls -------------------------------------------------
    def clamp_fall(self, maxf):
        if self.vy * self.g > maxf:
            self.vy = maxf * self.g

    def spider_teleport(self, level):
        """Instantly jump to the nearest surface in the opposite direction."""
        new_g = -self.g
        half = self.h / 2
        r = self.rect()
        if new_g == -1:      # go up
            best = self.ceil
            for o in level.near(self.x):
                if (o.kind in SOLID and o.rect.right > r.left
                        and o.rect.left < r.right and o.rect.bottom <= r.top):
                    best = max(best, o.rect.bottom)
            self.y = best + half
        else:                # go down
            best = FLOOR
            for o in level.near(self.x):
                if (o.kind in SOLID and o.rect.right > r.left
                        and o.rect.left < r.right and o.rect.top >= r.bottom):
                    best = min(best, o.rect.top)
            self.y = best - half
        self.g = new_g
        self.vy = 0.0
        self.on_ground = True

    def control(self, held, level):
        m, g = self.mode, self.g
        press = self.buffer > 0
        if self.dash:                    # dash orb: fly straight ahead, no gravity
            self.dash += 1
            if self.dash > DASH_MAX or (self.dash > DASH_MIN and not held):
                self.dash = 0            # ...until you let go (or it runs out)
            else:
                self.vy = getattr(self, "dash_vy", 0.0)
                self.buffer = 0
                self.on_ground = False
                return

        if m == "cube":
            if self.on_ground and (held or press):
                self.vy = -CUBE_JUMP * g
                self.on_ground = False
                self.buffer = 0
            else:
                self.vy += g * CUBE_G
            self.clamp_fall(CUBE_MAXFALL)

        elif m == "robot":
            if self.on_ground and press:
                self.robot_jumping = True
                self.robot_t = 1
                self.vy = -ROBOT_V * g
                self.on_ground = False
                self.buffer = 0
            elif self.robot_jumping and held and self.robot_t < ROBOT_HOLD:
                self.vy = -ROBOT_V * g
                self.robot_t += 1
            else:
                self.robot_jumping = False
                self.vy += g * ROBOT_G
            self.clamp_fall(ROBOT_MAXFALL)

        elif m == "ball":
            if self.on_ground and press:
                self.g = -g
                g = self.g
                self.vy = 2.0 * g
                self.on_ground = False
                self.buffer = 0
            self.vy += g * BALL_G
            self.clamp_fall(BALL_MAXFALL)

        elif m == "ufo":
            self.vy += g * UFO_G
            if press:
                self.vy = -UFO_HOP * g
                self.buffer = 0
            self.clamp_fall(UFO_MAXFALL)

        elif m == "ship":
            self.vy += g * (-SHIP_UP if held else SHIP_DOWN)
            self.vy = max(-SHIP_MAX, min(SHIP_MAX, self.vy))

        elif m == "wave":
            if self.wave_hold:              # hold to rise, release to fall
                self.wave_dir = -1 if held else 1
                self.buffer = 0
            elif press:                     # each click toggles up <-> down
                self.wave_dir = -self.wave_dir
                self.buffer = 0
            self.vy = self.speed * g * self.wave_dir * (2 if self.mini else 1)

        elif m == "spider":
            if self.on_ground and press:
                self.spider_teleport(level)
                self.buffer = 0
            else:
                self.vy += g * SPIDER_G
                self.clamp_fall(SPIDER_MAXFALL)

        elif m == "swing":
            if press:
                self.g = -g
                self.buffer = 0
            self.vy += self.g * SWING_A
            self.vy = max(-SWING_MAX, min(SWING_MAX, self.vy))

    # ---- one physics step --------------------------------------------------
    def step(self, held, game):
        lv = game.level
        idx = bisect.bisect_right(lv.starts_px, self.x) - 1
        if idx != self.section:
            self.enter_section(idx, game)
        mode = self.mode
        self.anim += 1
        self.clicked = self.buffer > 0       # (before the game mode uses up the click)
        self.control(held, lv)

        # --- horizontal movement + side collisions -------------------------
        was_ground = self.on_ground
        self.x += self.speed
        near = lv.near(self.x)
        climb = self.speed + STEP_TOL            # how much a slope can lift you per frame
        if not game.noclip:
            r = self.rect()
            for o in near:
                if o.kind not in SOLID:
                    continue
                hit = solid_hit(o, r)
                if hit is None:
                    continue
                ramp = o.kind != "block"
                if mode == "wave" and not o.dmark:  # the wave dies on any block or ramp
                    game.kill()                     # (unless it has a D block on it)
                    return
                top_pen, bot_pen = hit
                lift = (self.speed * ramp_steepness(o.kind) + STEP_TOL) if ramp else climb
                tol_top = lift if o.kind in FLOOR_RAMPS else STEP_TOL
                tol_bot = lift if (ramp and o.kind not in FLOOR_RAMPS) else STEP_TOL
                if top_pen <= tol_top and top_pen <= bot_pen:       # clipped a top corner
                    self.y -= top_pen
                    if self.vy > 0:
                        self.vy = 0.0
                elif bot_pen <= tol_bot:                            # clipped an underside corner
                    self.y += bot_pen
                    if self.vy < 0:
                        self.vy = 0.0
                else:                                               # hit a wall
                    game.kill()
                    return
                r = self.rect()

        # --- vertical movement + landing -----------------------------------
        half = self.h / 2
        prev_top = self.y - half
        prev_bottom = self.y + half
        self.y += self.vy
        self.on_ground = False
        r = self.rect()
        reach = abs(self.vy) + climb
        for o in near:
            if o.kind not in SOLID:
                continue
            hit = solid_hit(o, r)
            if hit is None:
                continue
            ramp = o.kind != "block"
            if mode == "wave" and not game.noclip and not o.dmark:
                game.kill()
                return
            top_pen, bot_pen = hit
            if ramp:                       # steeper slopes lift you further per frame
                reach = abs(self.vy) + self.speed * ramp_steepness(o.kind) + STEP_TOL
            if ramp and o.kind in FLOOR_RAMPS and top_pen <= reach and top_pen <= bot_pen + 8:
                self.y -= top_pen                                   # on the slope
                if self.vy > 0:
                    self.vy = 0.0
                if self.g == 1:
                    self.on_ground = True
            elif ramp and o.kind not in FLOOR_RAMPS and bot_pen <= reach \
                    and bot_pen <= top_pen + 8:
                self.y += bot_pen                                   # under a ceiling slope
                if self.vy < 0:
                    self.vy = 0.0
                if self.g == -1:
                    self.on_ground = True
            elif prev_bottom <= o.rect.top + 1:                     # landed on top
                self.y = o.rect.top - half
                if self.vy > 0:
                    self.vy = 0.0
                if self.g == 1:
                    self.on_ground = True
            elif prev_top >= o.rect.bottom - 1:                     # bumped underside
                self.y = o.rect.bottom + half
                if self.vy < 0:
                    self.vy = 0.0
                if self.g == -1:
                    self.on_ground = True
            r = self.rect()

        # --- stick to downhill slopes instead of flying off them -------------
        if (was_ground and not self.on_ground and mode in ("cube", "robot", "ball", "spider")
                and self.vy * self.g >= 0):
            best = None
            for o in near:
                if o.kind not in RAMPS or r.right <= o.rect.left or r.left >= o.rect.right:
                    continue
                floor, y = ramp_span(o, r.left, r.right)
                if self.g == 1 and floor:
                    gap = y - r.bottom
                elif self.g == -1 and not floor:
                    gap = r.top - y
                else:
                    continue
                if (0 <= gap <= self.speed * ramp_steepness(o.kind) + 2
                        and (best is None or gap < best)):
                    best = gap
            if best is not None:
                self.y += best * self.g
                self.vy = 0.0
                self.on_ground = True
                r = self.rect()

        # --- floor / ceiling -----------------------------------------------
        if self.y + half >= FLOOR:
            self.y = FLOOR - half
            if self.vy > 0:
                self.vy = 0.0
            if self.g == 1:
                self.on_ground = True
        if mode in CEIL_MODES and self.y - half <= self.ceil:
            self.y = self.ceil + half
            if self.vy < 0:
                self.vy = 0.0
            if self.g == -1:
                self.on_ground = True

        # --- hazards & interactables ----------------------------------------
        r = self.rect()
        now_touching = set()
        for o in near:
            k = o.kind
            if k in SPIKES:
                if r.colliderect(o.rect) and not game.noclip:
                    game.kill()
                    return
            elif k in PADS:
                if not r.colliderect(o.rect):
                    continue
                key = (o.col, o.row)
                now_touching.add(key)
                fx, power = PAD_FX[pad_base(k)]
                if k in CLICK_KINDS:
                    # click pads only work when you click while touching them
                    fire = self.clicked
                    if fire:
                        self.buffer = 0
                elif fx in ("grav", "spider"):
                    fire = key not in self.touching       # once each time you land on it
                elif mode == "wave":
                    # pads fire whenever you touch them - but they ignore you if you're
                    # already going that way
                    fire = self.wave_dir != (-1 if fx == "up" else 1)
                elif fx == "up":
                    fire = self.vy * self.g >= 0
                else:
                    fire = self.vy * self.g < DPAD_V - 0.5
                if fire:
                    self.clicked = False
                    self.pad_orb(fx, power, lv)
                    obj_burst(game, o, PAD_ORB_COLOR[k], 10)
            elif k == "coin":
                key = (o.col, o.row)
                if key not in self.coins and r.colliderect(o.rect):
                    self.coins = self.coins | {key}
                    game.burst(o.rect.centerx, o.rect.centery, (255, 215, 60), 18)
            elif k == "grav":
                if r.colliderect(o.rect):
                    self.g = (-1 if o.up else 1) * (-1 if self.twin else 1)
            elif k in DUAL_PORTALS:
                if r.colliderect(o.rect) and not self.twin:
                    game.set_dual(k == "dual_on")
            elif k == "speed":
                if r.colliderect(o.rect):
                    self.speed_mult = o.val
            elif k in ORBS:
                # orbs fire automatically when you touch them (once per attempt - or, set
                # up as infinite, every time you touch them again)
                key = (o.col, o.row)
                multi = bool(o.opts and o.opts.get("multi"))
                close = math.hypot(self.x - o.rect.centerx,
                                   self.y - o.rect.centery) < ORB_RADIUS
                if close and multi:
                    now_touching.add(key)
                fresh = (key not in self.touching or k in CLICK_KINDS) if multi else \
                    key not in self.used_orbs
                if fresh and close and (k not in CLICK_KINDS or self.clicked):  # (click orbs)
                    if k in CLICK_KINDS:
                        self.buffer = 0
                        self.clicked = False
                    if not multi:
                        self.used_orbs = self.used_orbs | {key}
                    self.pad_orb(*ORB_FX[orb_base(k)], lv,
                                 angle=(o.opts or {}).get("angle", 0))
                    obj_burst(game, o, PAD_ORB_COLOR[k], 14)
        self.touching = frozenset(now_touching)

        # --- visuals ---------------------------------------------------------
        if mode == "cube":
            if self.on_ground:
                target = round(self.rot / 90.0) * 90.0
                self.rot += (target - self.rot) * 0.45
            else:
                self.rot -= 7.5 * self.g
        elif mode == "ball":
            self.rot -= 8.0 * self.g
        if self.dash and self.anim % 2 == 0:            # dash streak
            game.burst(self.x - self.w / 2, self.y,
                       PAD_ORB_COLOR["gdashorb" if self.g == -1 else "dashorb"], 2)
        if mode == "wave":
            self.trail.append((self.x, self.y))
            self.wave_turn(game)
        elif self.trail:
            self.trail.clear()
        if self.buffer > 0:
            self.buffer -= 1

    def wave_turn(self, game):
        """The wave animation setting: when the wave switches direction (by any control,
        pad, orb or portal) it turns smoothly and pops a little for WAVE_ANIM_FRAMES."""
        target = math.degrees(math.atan2(-self.vy, self.speed))
        sign = (self.vy > 0) - (self.vy < 0)
        if not getattr(game, "settings", {}).get("wave_anim", True):
            self.wave_t = 0
        elif sign and self.wave_sign and sign != self.wave_sign:
            self.wave_from = self.wave_shown
            self.wave_t = WAVE_ANIM_FRAMES
        if sign:
            self.wave_sign = sign
        if self.wave_t > 0:
            self.wave_t -= 1
            k = 1 - self.wave_t / WAVE_ANIM_FRAMES
            self.wave_shown = self.wave_from + (target - self.wave_from) * (1 - (1 - k) ** 3)
        else:
            self.wave_shown = target

    def zoom(self):
        """How big the icon is drawn (the wave's little pop while it turns)."""
        if self.mode == "wave" and self.wave_t > 0:
            return 1 + 0.25 * math.sin(math.pi * (1 - self.wave_t / WAVE_ANIM_FRAMES))
        return 1.0

    def angle(self):
        m = self.mode
        if m in ("cube", "ball"):
            return self.rot
        if m == "ship":
            return max(-40, min(40, -self.vy * 3.5))
        if m == "ufo":
            return max(-15, min(15, -self.vy * 1.5))
        if m == "swing":
            return max(-20, min(20, -self.vy * 2.0))
        if m == "wave":
            if self.wave_t > 0:
                return self.wave_shown
            return math.degrees(math.atan2(-self.vy, self.speed))
        return 0.0


# --------------------------------------------------------------------------
# Skins: every game mode has its own set.  A skin is a colour pair plus a
# drawing style; some are locked until you beat a certain level.
# --------------------------------------------------------------------------
PALETTES = {
    "classic": ((90, 245, 120), (60, 200, 255)),
    "inferno": ((255, 90, 60), (255, 210, 70)),
    "ocean": ((60, 140, 255), (120, 255, 240)),
    "royal": ((170, 90, 255), (255, 215, 90)),
    "bubblegum": ((255, 130, 200), (255, 240, 250)),
    "mono": ((235, 235, 235), (90, 90, 100)),
    "toxic": ((190, 255, 60), (40, 60, 40)),
    "axolotl": ((255, 150, 200), (255, 90, 150)),
    "dolphin": ((110, 165, 215), (225, 240, 250)),
    "bluelotl": ((70, 125, 245), (30, 55, 170)),
    "crown": ((120, 50, 200), (255, 205, 60)),
    "crystal": ((150, 90, 245), (110, 250, 240)),
    "puppy": ((222, 165, 90), (250, 232, 200)),
    "yellowlotl": ((255, 215, 70), (255, 150, 40)),
    "skylotl": ((110, 175, 255), (40, 95, 225)),
    "whitelotl": ((246, 244, 250), (255, 150, 185)),
    "purplelotl": ((180, 115, 250), (115, 55, 215)),
}
# Skins are grouped by TYPE (a drawing style) per game mode, and each type comes in one
# or more COLOURS.  A colour: (id, colour name, palette, unlock).  unlock: None = free,
# a level name = beat that level, "TOP1" = beat the Top 1 demon, "COINS_MAIN:n" /
# "COINS_USER:n" = collect n coins in main / user-made levels, or a task (see
# SKIN_TASKS): "BEATN:n", "ALL:<difficulty>", "DEMONS:n", "TOP:n", "UPLOADS:n".
# (The ids are the same as before skins had types, so equipped skins carry over.)
_DEFAULT = ("default", "Default", "classic",
            [("classic", "Classic", "classic", None), ("inferno", "Inferno", "inferno", None),
             ("ocean", "Ocean", "ocean", None), ("royal", "Royal", "royal", None),
             ("bubblegum", "Bubblegum", "bubblegum", None), ("mono", "Mono", "mono", None)])


def _striped(mode):
    """The Striped skin (the last six modes): red, orange, yellow and blue, each unlocked
    by a task."""
    t = SKIN_TASKS[mode]
    return ("striped", "Striped", "striped",
            [("striped_red", "Red", "red", t[0]), ("striped_orange", "Orange", "orange", t[1]),
             ("striped_yellow", "Yellow", "yellow", t[2]), ("striped_blue", "Blue", "blue", t[3])])


# the Striped colours' tasks, per mode: red, orange, yellow, blue
SKIN_TASKS = {
    "ball": ["BEATN:5", "ALL:HARD", "UPLOADS:1", "TOP:10"],
    "ufo": ["BEATN:10", "COINS_MAIN:25", "UPLOADS:2", "TOP:5"],
    "wave": ["BEATN:15", "ALL:INSANE", "DEMONS:1", "TOP:3"],
    "robot": ["BEATN:20", "UPLOADS:3", "DEMONS:2", "ALL:DEMON"],
    "spider": ["COINS_MAIN:35", "ALL:INSANE", "UPLOADS:5", "TOP:2"],
    "swing": ["BEATN:25", "COINS_USER:20", "DEMONS:3", "ALL:DEMON"],
}
PALETTES.update({"red": ((235, 60, 60), (255, 215, 120)),
                 "orange": ((255, 150, 40), (255, 240, 200)),
                 "yellow": ((255, 220, 60), (150, 90, 20)),
                 "blue": ((70, 140, 255), (210, 235, 255))})
SKIN_TYPES = {
    "cube": [_DEFAULT,
             ("grin", "Grin", "grin", [("grin", "Toxic", "toxic", "Warm Up")]),
             ("visor", "Visor", "visor", [("visor", "Inferno", "inferno", "Turbo Charge")]),
             ("crown", "Crown", "crown", [("crown", "Royal Gold", "crown", "TOP1")])],
    "ship": [_DEFAULT,
             ("jet", "Jet", "jet", [("jet", "Mono", "mono", "Sky High")]),
             ("axolotl", "Axolotl", "axolotl",
              [("axolotl", "Pink", "axolotl", "Axolotl Lagoon"),
               ("axo_yellow", "Yellow", "yellowlotl", "COINS_MAIN:5"),
               ("axo_blue", "Blue", "skylotl", "COINS_MAIN:15"),
               ("axo_white", "White", "whitelotl", "COINS_USER:5"),
               ("axo_purple", "Purple", "purplelotl", "COINS_USER:15")])],
    "ball": [_DEFAULT, ("swirl", "Swirl", "swirl", [("swirl", "Royal", "royal", "Flip Side")]),
             _striped("ball")],
    "ufo": [_DEFAULT, ("alien", "Alien", "alien", [("alien", "Toxic", "toxic", "Sky High")]),
            _striped("ufo")],
    "wave": [_DEFAULT,
             ("dart", "Neon Dart", "dart", [("dart", "Ocean", "ocean", "Neon Gauntlet")]),
             ("dolphin", "Dolphin", "dolphin", [("dolphin", "Grey", "dolphin", "Dolphin Bay")]),
             _striped("wave")],
    "robot": [_DEFAULT,
              ("antenna", "Antenna Bot", "antenna",
               [("antenna", "Inferno", "inferno", "Inferno Circuit")]),
              ("puppy", "Puppy Bot", "puppy", [("puppy", "Puppy", "puppy", "Backyard Pups")]),
              _striped("robot")],
    "spider": [_DEFAULT,
               ("eyes", "Many Eyes", "eyes", [("eyes", "Royal", "royal", "Robot Factory")]),
               ("crystal", "Crystal Monster", "crystal",
                [("crystal", "Crystal", "crystal", "Crystal Caverns")]),
               _striped("spider")],
    "swing": [_DEFAULT, ("heli", "Heli", "heli", [("heli", "Mono", "mono", "Abyss Drift")]),
              ("axocopter", "Axo-Copter", "axocopter",
               [("axocopter", "Blue", "bluelotl", "Chopper City")]),
              _striped("swing")],
}
# every colour of every type, per mode, in order (what gets equipped / saved)
SKINS = {m: [dict(id=i, name=(tn if len(cols) == 1 else "%s (%s)" % (tn, cn)), type=tid,
                  type_name=tn, color=cn, a=PALETTES[pal][0], b=PALETTES[pal][1], style=st,
                  unlock=u)
             for tid, tn, st, cols in SKIN_TYPES[m] for i, cn, pal, u in cols]
         for m in MODE_ORDER}


SKIN_TASK_KINDS = ("BEATN", "ALL", "DEMONS", "TOP", "UPLOADS", "ONLINE", "online")
# ("ONLINE:3" = beat 3 online levels (not yours); "online:<file or name>" = beat that
#  online level)


def skin_types(mode):
    """[(type id, type name, [its colours])] for a game mode, in order."""
    out = []
    for sk in SKINS[mode]:
        if not out or out[-1][0] != sk["type"]:
            out.append((sk["type"], sk["type_name"], []))
        out[-1][2].append(sk)
    return out


def coin_unlock(u):
    """"COINS_MAIN:15" -> ("main", 15); anything else -> None."""
    if isinstance(u, str) and u.startswith("COINS_") and ":" in u:
        kind, _, n = u[6:].partition(":")
        if kind in ("MAIN", "USER") and n.isdigit():
            return kind.lower(), int(n)
    return None


def find_skin(mode, sid):
    for sk in SKINS[mode]:
        if sk["id"] == sid:
            return sk
    return SKINS[mode][0]


# --------------------------------------------------------------------------
# Player-made skins: 16 x 16 pixel pictures kept in the repo's skins/ folder (one .json
# per skin, put there when AXO or AugmentedMagic approve a submitted skin).  A file:
#   {"name": "Snowman", "mode": "cube", "creator": "AXO", "unlock": null,
#    "colors": ["classic", "inferno"], "pixels": ["....OOOO....", ...16 rows of 16]}
# Pixels: "." = empty, P / S = the colour option's primary / secondary colour,
# O = outline (black ink), and fixed colours W white, K black, R red, Y yellow, B blue,
# G grey, N brown, E green.  "unlocks": {"inferno": "BEATN:10", "classic": null} gives
# single colours their own unlock (null = free); the rest use "unlock".
# skins/_skins.json can hide a skin or change its unlock(s) or creator:
# {"snowman.json": {"hidden": true}, "robot-cat.json": {"unlocks": {"royal": "EVENT"}}}.
# --------------------------------------------------------------------------
SKIN_GRID = 16
SKIN_PIXELS = {"P": None, "S": None, "O": INK, "W": (255, 255, 255), "K": (12, 12, 18),
               "R": (230, 50, 50), "Y": (255, 220, 60), "B": (60, 120, 255),
               "G": (150, 150, 165), "N": (130, 80, 40), "E": (40, 170, 70)}
SKIN_COLOR_CHOICES = ["classic", "inferno", "ocean", "royal", "bubblegum", "mono", "red",
                      "orange", "yellow", "blue", "toxic"]
SKIN_NAME_MAX, SKIN_CREATOR_MAX = 20, 16
REPO_SKINS_FOLDER = "skins"
REPO_SKINS_DIR = os.path.join(DATA_DIR, "repo_skins")
MY_SKINS_DIR = os.path.join(DATA_DIR, "my_skins")        # designer drafts


def palette_name(pal):
    return pal.capitalize()


def clean_skin(j):
    """A skin file made safe, or None if it isn't one."""
    if not isinstance(j, dict) or j.get("mode") not in MODE_ORDER:
        return None
    rows = j.get("pixels")
    if not isinstance(rows, list) or len(rows) != SKIN_GRID:
        return None
    rows = [str(r) for r in rows]
    if any(len(r) != SKIN_GRID or any(c != "." and c not in SKIN_PIXELS for c in r)
           for r in rows):
        return None
    if all(c == "." for r in rows for c in r):
        return None
    name = " ".join(str(j.get("name") or "").split())[:SKIN_NAME_MAX] or "Custom"
    cols = [c for c in (j.get("colors") or []) if c in SKIN_COLOR_CHOICES]
    cols = list(dict.fromkeys(cols)) or ["classic"]
    u = j.get("unlock")
    # "unlocks": {colour: unlock} - colours listed here have their own requirement
    # (null = free); the other colours use "unlock"
    per = j.get("unlocks") if isinstance(j.get("unlocks"), dict) else {}
    per = {pal: (v.strip() if isinstance(v, str) and v.strip() else None)
           for pal, v in per.items() if pal in cols}
    return {"name": name, "mode": j["mode"], "pixels": rows, "colors": cols,
            "creator": " ".join(str(j.get("creator") or "").split())[:SKIN_CREATOR_MAX],
            "unlock": u.strip() if isinstance(u, str) and u.strip() else None,
            "unlocks": per}


def custom_skin_entries(fn, sk):
    """A skin file as a skin type: one SKINS entry per colour option."""
    tid = "custom:" + fn
    return [dict(id=tid + ":" + pal, name=(sk["name"] if len(sk["colors"]) == 1 else
                                           "%s (%s)" % (sk["name"], palette_name(pal))),
                 type=tid, type_name=sk["name"], color=palette_name(pal),
                 a=PALETTES[pal][0], b=PALETTES[pal][1], style="custom",
                 unlock=sk.get("unlocks", {}).get(pal, sk["unlock"]), pixels=sk["pixels"],
                 creator=sk["creator"])
            for pal in sk["colors"]]


def custom_skin_types():
    """How many player-made skin types the game has (every mode)."""
    return len({sk["type"] for m in MODE_ORDER for sk in SKINS[m] if sk["style"] == "custom"})


def set_custom_skins(skins):
    """Put player-made skins ({file name: clean skin}) into SKINS, after the built-in ones
    (replacing any from before)."""
    for m in MODE_ORDER:
        SKINS[m] = [sk for sk in SKINS[m] if sk["style"] != "custom"]
    for fn in sorted(skins, key=lambda f: skins[f]["name"].lower()):
        SKINS[skins[fn]["mode"]] += custom_skin_entries(fn, skins[fn])
    _custom_body.clear()


def read_skin_folder(folder):
    """{file name: clean skin} for the skin files in a folder (and its _skins.json)."""
    out = {}
    try:
        names = sorted(os.listdir(folder))
    except OSError:
        return out
    try:
        with open(os.path.join(folder, "_skins.json")) as f:
            over = json.load(f)
        over = over if isinstance(over, dict) else {}
    except (OSError, ValueError):
        over = {}
    for fn in names:
        if not fn.endswith(".json") or fn.startswith("_"):
            continue
        try:
            with open(os.path.join(folder, fn)) as f:
                j = json.load(f)
        except (OSError, ValueError):
            continue
        o = over.get(fn) if isinstance(over.get(fn), dict) else {}
        if o.get("hidden"):
            continue
        if isinstance(j, dict):
            j = dict(j, **{k: o[k] for k in ("unlock", "creator", "name") if k in o})
            if isinstance(o.get("unlocks"), dict):        # (per colour, on top of the file's)
                j["unlocks"] = dict(j.get("unlocks") if isinstance(j.get("unlocks"), dict)
                                    else {}, **o["unlocks"])
        sk = clean_skin(j)
        if sk:
            out[fn] = sk
    return out


def fetch_repo_skins(out):
    """Download the repo's skins/ folder into REPO_SKINS_DIR (kept for offline use)."""
    try:
        files = repo_list(REPO_SKINS_FOLDER, (".json",))
        os.makedirs(REPO_SKINS_DIR, exist_ok=True)
        keep = set()
        for fn, url in files:
            fn = os.path.basename(fn)
            try:
                raw = http_get(url)
                j = json.loads(raw.decode("utf-8"))
                if not fn.startswith("_") and not clean_skin(j):
                    continue
            except Exception:
                continue
            keep.add(fn)
            with open(os.path.join(REPO_SKINS_DIR, fn), "wb") as f:
                f.write(raw)
        for fn in os.listdir(REPO_SKINS_DIR):          # removed from the repo
            if fn.endswith(".json") and fn not in keep:
                try:
                    os.remove(os.path.join(REPO_SKINS_DIR, fn))
                except OSError:
                    pass
        out["status"] = "ok"
    except Exception:
        out["status"] = "error"


_custom_body = {}           # (pixels, a, b, size) -> the drawn picture


def skin_picture(rows, a, b, px):
    """A 16 x 16 skin drawn with px-sized pixels."""
    key = (tuple(rows), tuple(a), tuple(b), px)
    img = _custom_body.get(key)
    if img is None:
        img = pygame.Surface((SKIN_GRID * px, SKIN_GRID * px), pygame.SRCALPHA)
        for y, row in enumerate(rows):
            for x, c in enumerate(row):
                if c == ".":
                    continue
                col = a if c == "P" else b if c == "S" else SKIN_PIXELS[c]
                img.fill(col, (x * px, y * px, px, px))
        _custom_body[key] = img
    return img


# where a player-made picture goes on the 64 x 64 sprite: modes with legs or a
# propeller keep them (drawn by the game) and the picture is their body
CUSTOM_BODY_AT = {"robot": (2, 16, 10), "spider": (2, 16, 8), "swing": (2, 17, 20)}


def draw_axolotl(s, x, y, size=1.0, body=(255, 150, 200), gill=(255, 80, 150), t=0,
                 flip=False):
    """A little axolotl facing right (left with flip=True), centred on (x, y).
    `size` 1.0 is about 56 px long.  Used for the ship skin and the underwater theme."""
    def P(px, py):
        px = -px if flip else px
        return int(x + px * size), int(y + py * size)

    def R(v):
        return max(1, int(v * size))

    sway = math.sin(t * 0.15) * 3
    dark = tuple(max(0, c - 70) for c in body)
    # tail fin
    pygame.draw.polygon(s, dark, [P(-14, -4), P(-30, -9 + sway), P(-34, 0 + sway),
                                  P(-30, 8 + sway), P(-14, 5)])
    pygame.draw.polygon(s, body, [P(-14, -3), P(-28, -7 + sway), P(-31, 0 + sway),
                                  P(-28, 6 + sway), P(-14, 4)])
    # legs
    for lx, ph in ((-8, 0.0), (6, 1.7)):
        ly = math.sin(t * 0.25 + ph) * 2
        pygame.draw.line(s, dark, P(lx, 6), P(lx - 3, 13 + ly), R(4))
    # gills: three feathery fronds on each side, sweeping back from the head
    # (drawn before the head so their roots are hidden behind it)
    for k, (root, tip) in enumerate((((12, -7), (11, -24)), ((9, -5), (0, -21)),
                                     ((8, -2), (-9, -14)))):
        w = math.sin(t * 0.2 + k) * 1.5
        tx, ty = tip[0] + w, tip[1]
        pygame.draw.line(s, gill, P(*root), P(tx, ty), R(3))
        for f in (0.5, 0.75, 1.0):                       # feathery side tufts
            fx = root[0] + (tx - root[0]) * f
            fy = root[1] + (ty - root[1]) * f
            pygame.draw.line(s, gill, P(fx, fy), P(fx - 4, fy + 1), R(2))
            pygame.draw.line(s, gill, P(fx, fy), P(fx + 4, fy + 1), R(2))
    # body + head
    bx0, by0 = P(-18, -8)
    bx1, by1 = P(10, 8)
    pygame.draw.ellipse(s, body, (min(bx0, bx1), min(by0, by1), abs(bx1 - bx0), abs(by1 - by0)))
    hx, hy = P(14, -1)
    pygame.draw.circle(s, body, (hx, hy), R(11))
    # face
    pygame.draw.circle(s, (20, 10, 30), P(18, -4), R(2.5))
    pygame.draw.circle(s, (255, 255, 255), P(18.8, -4.8), R(0.9))
    pygame.draw.lines(s, (120, 40, 90), False, [P(15, 3), P(19, 5), P(23, 3)], R(1.5))
    pygame.draw.circle(s, (255, 190, 220), P(21, 2), R(2))          # rosy cheek


def draw_dolphin(s, x, y, size=1.0, body=(110, 165, 215), belly=(225, 240, 250), t=0,
                 flip=False, outline=None):
    """A dolphin facing right (left with flip=True), centred on (x, y).
    size 1.0 is about 66 px from snout to tail.  Used for the wave skin and the ocean theme."""
    def P(px, py):
        px = -px if flip else px
        return int(x + px * size), int(y + py * size)

    wag = math.sin(t * 0.3) * 3                    # tail beats up and down
    hull = [P(35, 2.5), P(29, 1.2), P(26, -0.5), P(25, -4), P(22, -8), P(17, -10.5),
            P(10, -11.5), P(0, -11), P(-10, -9), P(-19, -5.5), P(-26, -2 + wag * 0.4),
            P(-29, wag * 0.5),                                       # back, to the tail
            P(-27, 2 + wag * 0.4), P(-19, 3.5), P(-8, 7), P(5, 9), P(17, 8), P(25, 5.5),
            P(29, 5.8), P(35, 5.2)]                                  # belly, back to the beak
    fin = [P(3, -10), P(-2, -16), P(-8, -20), P(-11, -20.5), P(-9, -17), P(-9, -9)]
    flukes = [P(-27, wag * 0.5), P(-33, -3 + wag), P(-39, -6 + wag * 1.3), P(-36, wag),
              P(-39, 5 + wag * 1.3), P(-33, 3 + wag)]
    flipper = [P(10, 6), P(4, 14), P(1, 13.5), P(3, 6)]
    if outline:                                    # a dark rim keeps a small sprite readable
        for poly in (fin, flukes, flipper, hull):
            pygame.draw.polygon(s, outline, poly)
            pygame.draw.polygon(s, outline, poly, max(2, int(3 * size)))
    shade = tuple(max(0, c - 35) for c in body)
    pygame.draw.polygon(s, body, fin)
    pygame.draw.polygon(s, shade, flukes)
    pygame.draw.polygon(s, body, hull)
    pygame.draw.polygon(s, belly, [P(34, 4), P(28, 3.5), P(22, 2), P(12, 2.5), P(0, 3),
                                   P(-12, 2.5), P(-8, 7), P(5, 9), P(17, 8), P(25, 5.5),
                                   P(29, 5.8), P(35, 5.2)])         # pale belly + chin
    pygame.draw.polygon(s, shade, flipper)
    pygame.draw.circle(s, (15, 20, 35), P(20, -3.5), max(1, int(2.2 * size)))
    if size > 0.9:
        pygame.draw.circle(s, (255, 255, 255), P(20.6, -4.2), max(1, int(0.8 * size)))
    pygame.draw.lines(s, tuple(max(0, c - 70) for c in body), False,
                      [P(34, 4), P(28, 3.6), P(24, 2)], max(1, int(1.4 * size)))   # smile


def draw_axocopter(s, a, b, k, t):
    """A little rescue helicopter with a blue axolotl at the controls (64x64 sprite)."""
    hull, trim = (235, 70, 70), (255, 235, 235)
    # tail boom + tail rotor
    pygame.draw.polygon(s, k, [(4, 24), (20, 28), (20, 36), (4, 30)])
    pygame.draw.polygon(s, hull, [(6, 26), (20, 30), (20, 34), (6, 29)])
    tr = max(2, int(7 * abs(math.cos(t * 1.1))))
    pygame.draw.line(s, k, (5, 27 - tr), (5, 27 + tr), 3)
    # skids
    pygame.draw.line(s, k, (22, 44), (24, 50), 3)
    pygame.draw.line(s, k, (42, 44), (40, 50), 3)
    pygame.draw.line(s, k, (14, 51), (52, 51), 3)
    # cabin
    pygame.draw.ellipse(s, k, (13, 18, 42, 30))
    pygame.draw.ellipse(s, hull, (15, 20, 38, 26))
    pygame.draw.rect(s, trim, (17, 36, 26, 4))                 # stripe
    # glass bubble with the axolotl inside
    pygame.draw.ellipse(s, k, (29, 17, 28, 25))
    pygame.draw.ellipse(s, (226, 242, 255), (31, 19, 24, 21))
    pygame.draw.ellipse(s, a, (34, 34, 14, 8))                 # shoulders
    for i, (dx, dy) in enumerate(((-3, -10), (-7, -8), (-10, -4))):   # gills
        w = math.sin(t * 0.25 + i) * 1.2
        tip = (int(39 + dx + w), 28 + dy)
        pygame.draw.line(s, b, (39, 29), tip, 3)
        pygame.draw.circle(s, b, tip, 2)
    pygame.draw.circle(s, k, (43, 30), 8)                      # head (with a dark rim)
    pygame.draw.circle(s, a, (43, 30), 7)
    pygame.draw.circle(s, (255, 255, 255), (46, 28), 3)        # eye
    pygame.draw.circle(s, (10, 15, 35), (47, 28), 2)
    pygame.draw.line(s, (20, 35, 110), (43, 33), (48, 33), 1)  # smile
    pygame.draw.ellipse(s, (255, 255, 255), (48, 21, 5, 3))    # glint on the glass
    # rotor mast + spinning blades
    pygame.draw.line(s, k, (33, 18), (33, 11), 3)
    bw = max(6, int(52 * abs(math.cos(t * 0.9))))
    pygame.draw.rect(s, k, (33 - bw // 2 - 1, 8, bw + 2, 5))
    pygame.draw.rect(s, (220, 225, 235), (33 - bw // 2, 9, bw, 3))
    pygame.draw.circle(s, k, (33, 10), 3)


def draw_crown_cube(s, a, b, k, t):
    """A royal cube wearing a golden crown (64x64 sprite).  The cube body is drawn in the
    same place as the classic cube so it lines up exactly with the hitbox; the crown
    just sits on top."""
    pygame.draw.rect(s, k, (11, 11, 42, 42))
    pygame.draw.rect(s, a, (14, 14, 36, 36))
    pygame.draw.rect(s, b, (14, 14, 36, 4))                    # gold trim
    pygame.draw.rect(s, b, (14, 46, 36, 4))
    pygame.draw.rect(s, k, (21, 24, 7, 8))                     # eyes
    pygame.draw.rect(s, k, (36, 24, 7, 8))
    pygame.draw.rect(s, (255, 255, 255), (22, 25, 3, 3))
    pygame.draw.rect(s, (255, 255, 255), (37, 25, 3, 3))
    pygame.draw.rect(s, k, (25, 38, 14, 3))                    # a confident smile
    pygame.draw.rect(s, k, (22, 35, 4, 3))
    pygame.draw.rect(s, k, (38, 35, 4, 3))
    # the crown, resting on the top edge
    pygame.draw.polygon(s, k, [(14, 13), (14, 2), (21, 7), (27, 0), (32, 6), (37, 0),
                               (43, 7), (50, 2), (50, 13)])
    pygame.draw.polygon(s, b, [(16, 11), (16, 5), (21, 9), (27, 3), (32, 8), (37, 3),
                               (43, 9), (48, 5), (48, 11)])
    pygame.draw.rect(s, (200, 150, 30), (16, 9, 32, 3))
    for x_, c_ in ((22, (255, 60, 80)), (32, (80, 200, 255)), (42, (255, 60, 80))):
        pygame.draw.circle(s, c_, (x_, 10), 2)                   # jewels
    for px_, py_ in ((14, 2), (27, 1), (37, 1), (50, 2)):
        pygame.draw.circle(s, b, (px_, py_), 2)
    if (t // 8) % 6 == 0:                                        # a little sparkle
        pygame.draw.line(s, (255, 255, 255), (32, 0), (32, 4), 1)
        pygame.draw.line(s, (255, 255, 255), (30, 2), (34, 2), 1)


def shade(c, d):
    return tuple(max(0, min(255, v + d)) for v in c)


def draw_crystal_monster(s, a, b, k, t):
    """A spider made of crystal: a faceted gem body, crystal legs and glowing eyes."""
    # crystal legs (two segments each), scuttling
    for i, hx in enumerate((22, 27, 37, 42)):
        ph = t * 0.5 + i * 1.7
        side = -1 if i < 2 else 1
        knee = (hx + side * 16, 25 - max(0.0, math.sin(ph)) * 3)
        foot = (hx + side * 17 + math.sin(ph) * 3, 55 - max(0.0, math.sin(ph)) * 6)
        for p0, p1 in (((hx, 37), knee), (knee, foot)):
            pygame.draw.line(s, k, p0, p1, 6)
            pygame.draw.line(s, b, p0, p1, 3)
        pygame.draw.circle(s, (255, 255, 255), (int(knee[0]), int(knee[1])), 2)
    # crystal shards growing from its back
    for base, tip, base2 in (((20, 24), (15, 5), (26, 20)), ((28, 18), (31, 1), (35, 17)),
                             ((38, 18), (46, 4), (44, 23))):
        pygame.draw.polygon(s, k, [base, tip, base2])
        inner = [(base[0] + 1, base[1]), (tip[0], tip[1] + 3), (base2[0] - 1, base2[1])]
        pygame.draw.polygon(s, b, inner)
        pygame.draw.line(s, (255, 255, 255), (tip[0], tip[1] + 4),
                         ((base[0] + base2[0]) // 2, (base[1] + base2[1]) // 2), 1)
    # faceted gem body
    rim = [(14, 31), (19, 19), (31, 14), (44, 16), (50, 27), (47, 39), (32, 44), (18, 41)]
    pygame.draw.polygon(s, k, [(x + (1 if x > 32 else -1), y + (1 if y > 29 else -1))
                               for x, y in rim])
    c = (32, 29)
    for j in range(len(rim)):
        tri = [c, rim[j], rim[(j + 1) % len(rim)]]
        pygame.draw.polygon(s, shade(a, (35, -10, 15, -25, 25, -5, 10, -30)[j]), tri)
    for v in rim:
        pygame.draw.line(s, shade(a, 60), c, v, 1)                 # facet edges
    # glowing eyes and a jagged grin
    glow = 1 + (t // 6) % 2
    for ex, ey in ((37, 25), (44, 28)):
        pygame.draw.circle(s, (255, 90, 200), (ex, ey), 4 + glow)
        pygame.draw.circle(s, (255, 230, 250), (ex, ey), 2)
    pygame.draw.lines(s, (255, 255, 255), False,
                      [(33, 35), (35, 38), (37, 35), (39, 38), (41, 35), (43, 38), (45, 34)], 2)


def draw_puppy_bot(s, a, b, k, t, running):
    """A golden puppy standing up tall on its hind legs (fills the robot's shape)."""
    dark = shade(a, -55)
    sw = math.sin(t * 0.45) * 7 if running else 0
    lift = 0 if running else 5
    # wagging tail
    wag = math.sin(t * 0.6) * 6
    pygame.draw.lines(s, k, False, [(21, 40), (14, 36), (11 + wag * 0.3, 28 + wag)], 6)
    pygame.draw.lines(s, a, False, [(21, 40), (14, 36), (11 + wag * 0.3, 28 + wag)], 3)
    # hind legs + paws (walk like the robot's legs)
    for hip, fx in (((27, 42), 24 + sw), ((37, 42), 40 - sw)):
        foot = (fx, 49 - lift)
        pygame.draw.line(s, k, hip, foot, 9)
        pygame.draw.line(s, a, hip, foot, 5)
        pygame.draw.ellipse(s, k, (foot[0] - 6, foot[1] - 1, 13, 7))
        pygame.draw.ellipse(s, b, (foot[0] - 5, foot[1], 11, 5))
    # body standing upright, cream belly
    pygame.draw.ellipse(s, k, (18, 20, 28, 28))
    pygame.draw.ellipse(s, a, (20, 22, 24, 24))
    pygame.draw.ellipse(s, b, (26, 26, 14, 18))
    # front paws held up (begging)
    for px, py in ((24, 29), (39, 28)):
        pygame.draw.ellipse(s, k, (px - 4, py - 3, 10, 9))
        pygame.draw.ellipse(s, b, (px - 3, py - 2, 8, 7))
    # collar with a tag
    pygame.draw.rect(s, k, (22, 19, 22, 6), border_radius=3)
    pygame.draw.rect(s, (225, 45, 55), (23, 20, 20, 4), border_radius=2)
    pygame.draw.circle(s, (255, 215, 60), (33, 26), 2)
    # floppy ears hang behind the head, then the head
    flop = math.sin(t * 0.3) * 2 if running else 0
    for ex in (18, 41):
        pygame.draw.ellipse(s, k, (ex - 1, 4 + flop, 11, 18))
        pygame.draw.ellipse(s, dark, (ex, 5 + flop, 9, 16))
    pygame.draw.circle(s, k, (33, 12), 11)
    pygame.draw.circle(s, a, (33, 12), 9)
    pygame.draw.ellipse(s, k, (32, 12, 16, 11))           # snout
    pygame.draw.ellipse(s, b, (33, 13, 14, 9))
    pygame.draw.circle(s, (20, 15, 15), (46, 15), 3)       # nose
    pygame.draw.circle(s, (20, 15, 15), (31, 9), 2)        # eyes
    pygame.draw.circle(s, (20, 15, 15), (38, 8), 2)
    pygame.draw.circle(s, (255, 255, 255), (31, 8), 1)
    pygame.draw.circle(s, (255, 255, 255), (38, 7), 1)
    if running and (t // 8) % 2 == 0:                       # tongue out, panting
        pygame.draw.ellipse(s, (240, 100, 120), (39, 20, 6, 7))


def draw_dog(s, x, y, size=1.0, coat=(200, 150, 90), t=0, flip=False, spots=None):
    """A little puppy running on all fours, side view (for the backyard theme)."""
    def P(px, py):
        return int(x + (-px if flip else px) * size), int(y + py * size)

    def R(v):
        return max(1, int(v * size))
    dark = tuple(max(0, c - 60) for c in coat)
    gallop = math.sin(t * 0.5)
    for lx, ph in ((-10, 0), (-6, 2.4), (8, 1.2), (12, 3.6)):           # legs
        sw = math.sin(t * 0.5 + ph) * 5
        pygame.draw.line(s, dark, P(lx, 3), P(lx + sw, 12), R(3))
    wag = math.sin(t * 0.7) * 4
    pygame.draw.line(s, coat, P(-14, -2), P(-21, -9 + wag), R(3))       # tail
    bx0, by0 = P(-15, -6 + gallop)
    bx1, by1 = P(14, 6 + gallop)
    pygame.draw.ellipse(s, coat, (min(bx0, bx1), min(by0, by1), abs(bx1 - bx0), abs(by1 - by0)))
    if spots:
        pygame.draw.circle(s, spots, P(-4, -2 + gallop), R(4))
    hx, hy = P(16, -7 + gallop)
    pygame.draw.circle(s, coat, (hx, hy), R(7))                          # head
    pygame.draw.ellipse(s, coat, (min(P(18, -6)[0], P(26, -1)[0]), P(18, -6 + gallop)[1],
                                  R(8), R(5)))                           # snout
    pygame.draw.circle(s, (20, 15, 15), P(26, -4 + gallop), R(1.6))      # nose
    pygame.draw.circle(s, (20, 15, 15), P(17, -9 + gallop), R(1.3))      # eye
    ex, ey = P(11, -11 + gallop)
    pygame.draw.ellipse(s, dark, (min(ex, P(16, 0)[0]), ey, R(5), R(9)))  # ear


def special_sprite(s, m, style, a, b, k, t, p):
    """Draw a non-classic skin design.  Returns False if `style` isn't special."""
    if style == "axolotl":                         # the Pink Axolotl ship
        draw_axolotl(s, 33, 35, 0.95, a, b, t)
        return True
    if style == "jet":
        pygame.draw.polygon(s, k, [(4, 34), (16, 16), (60, 26), (16, 40)])
        pygame.draw.polygon(s, a, [(8, 33), (18, 20), (54, 26), (18, 37)])
        pygame.draw.polygon(s, b, [(26, 24), (40, 25), (26, 29)])
        pygame.draw.polygon(s, k, [(10, 34), (2, 46), (16, 38)])
        pygame.draw.circle(s, (255, 180, 60), (5, 31), 3 + (t // 3) % 2)
        return True
    if style == "grin":
        pygame.draw.rect(s, k, (11, 11, 42, 42))
        pygame.draw.rect(s, a, (14, 14, 36, 36))
        pygame.draw.rect(s, k, (21, 21, 6, 6))
        pygame.draw.rect(s, k, (37, 21, 6, 6))
        pygame.draw.rect(s, k, (19, 33, 26, 9))
        pygame.draw.rect(s, (255, 255, 255), (22, 34, 20, 4))
        return True
    if style == "visor":
        pygame.draw.rect(s, k, (11, 11, 42, 42))
        pygame.draw.rect(s, a, (14, 14, 36, 36))
        pygame.draw.rect(s, k, (16, 22, 32, 10))
        pygame.draw.rect(s, b, (18, 24, 28, 6))
        pygame.draw.rect(s, (255, 255, 255), (36, 25, 6, 3))
        pygame.draw.rect(s, b, (20, 40, 24, 5))
        return True
    if style == "swirl":
        pygame.draw.circle(s, k, (32, 32), 19)
        pygame.draw.circle(s, a, (32, 32), 16)
        for r_, c_ in ((13, b), (9, k), (5, b)):
            pygame.draw.arc(s, c_, (32 - r_, 32 - r_, 2 * r_, 2 * r_), 0.4, 4.6, 3)
        return True
    if style == "alien":
        pygame.draw.ellipse(s, k, (18, 8, 28, 30))
        pygame.draw.ellipse(s, (180, 230, 255), (21, 11, 22, 24))
        pygame.draw.ellipse(s, a, (25, 15, 14, 16))
        pygame.draw.ellipse(s, k, (27, 19, 4, 6))
        pygame.draw.ellipse(s, k, (33, 19, 4, 6))
        pygame.draw.ellipse(s, k, (4, 28, 56, 22))
        pygame.draw.ellipse(s, b, (7, 30, 50, 18))
        for i in range(4):
            on = (t // 6 + i) % 2 == 0
            pygame.draw.circle(s, (255, 240, 120) if on else k, (14 + i * 12, 40), 3)
        return True
    if style == "puppy":
        draw_puppy_bot(s, a, b, k, t, getattr(p, "on_ground", True))
        return True
    if style == "crystal":                         # (a bit smaller, like the other spiders)
        _shrunk(s, 0.9, lambda c: draw_crystal_monster(c, a, b, k, t))
        return True
    if style == "crown":
        draw_crown_cube(s, a, b, k, t)
        return True
    if style == "axocopter":                       # (a bit smaller, like the other swings)
        _shrunk(s, 0.9, lambda c: draw_axocopter(c, a, b, k, t))
        return True
    if style == "dolphin":                         # small dolphin wave
        draw_dolphin(s, 32, 32, 0.62, a, b, t, outline=k)
        return True
    if style == "dart":                            # (a bit smaller, like the other waves)
        def dart(c):
            pygame.draw.polygon(c, k, [(58, 32), (10, 16), (22, 32), (10, 48)])
            pygame.draw.polygon(c, a, [(52, 32), (15, 20), (25, 32), (15, 44)])
            pygame.draw.line(c, b, (24, 32), (50, 32), 3)
        _shrunk(s, 0.92, dart)
        return True
    if style == "antenna":
        run = p.on_ground
        sw = math.sin(t * 0.45) * 9 if run else 0
        lift = 0 if run else 6
        for hip, foot in (((27, 40), (24 + sw, 54 - lift)), ((37, 40), (40 - sw, 54 - lift))):
            pygame.draw.line(s, k, hip, foot, 8)
            pygame.draw.line(s, b, hip, foot, 4)
        pygame.draw.rect(s, k, (16, 14, 32, 30), border_radius=6)
        pygame.draw.rect(s, a, (18, 16, 28, 26), border_radius=5)
        pygame.draw.line(s, k, (32, 14), (32, 4), 3)
        pygame.draw.circle(s, b if (t // 10) % 2 else (255, 255, 255), (32, 4), 4)
        pygame.draw.rect(s, k, (24, 22, 18, 9))
        pygame.draw.rect(s, b, (26, 24, 14, 5))
        return True
    if style == "eyes":
        for i, hx in enumerate((24, 29, 35, 40)):
            ph = t * 0.5 + i * 1.7
            fx = hx + (-12 if i < 2 else 12) + math.sin(ph) * 5
            fy = 55 - max(0.0, math.sin(ph)) * 7
            pygame.draw.line(s, k, (hx, 38), (fx, fy), 6)
            pygame.draw.line(s, b, (hx, 38), (fx, fy), 3)
        pygame.draw.ellipse(s, k, (15, 15, 34, 28))
        pygame.draw.ellipse(s, a, (17, 17, 30, 24))
        for ex, ey, r_ in ((25, 25, 4), (38, 25, 4), (31, 20, 3), (31, 31, 3)):
            pygame.draw.circle(s, (255, 255, 255), (ex, ey), r_)
            pygame.draw.circle(s, k, (ex + 1, ey), max(1, r_ - 2))
        return True
    if style == "heli":
        pygame.draw.ellipse(s, k, (16, 24, 34, 24))
        pygame.draw.ellipse(s, a, (18, 26, 30, 20))
        pygame.draw.ellipse(s, (200, 240, 255), (32, 29, 12, 10))
        pygame.draw.line(s, k, (18, 36), (4, 30), 4)
        pygame.draw.line(s, k, (33, 24), (33, 14), 4)
        for ph in (0.0, 1.57):
            bw = max(4, int(44 * abs(math.cos(t * 0.8 + ph))))
            pygame.draw.rect(s, k, (33 - bw // 2 - 1, 10, bw + 2, 6))
            pygame.draw.rect(s, b, (33 - bw // 2, 11, bw, 4))
        return True
    return False


# --------------------------------------------------------------------------
# Sprites (drawn procedurally so there are no asset files)
# --------------------------------------------------------------------------
def _shrunk(s, f, draw):
    """Run draw(surface) on a blank 64x64 sprite, then put it on s scaled by f
    (centred).  Only changes how a skin looks - the hitbox stays the same."""
    tmp = pygame.Surface((64, 64), pygame.SRCALPHA)
    draw(tmp)
    sz = int(64 * f + 0.5)
    small = pygame.transform.smoothscale(tmp, (sz, sz))
    s.blit(small, small.get_rect(center=(32, 32)))


# Every ship carries the player's cube icon on top (set each frame by Game.draw).
SHIP_RIDER = None
RIDER_AT = {"jet": (31, 15), "axolotl": (19, 20), "custom": (32, 13)}   # (else 33, 20)
RIDER_SIZE = 36                  # the 64 px cube sprite is drawn this big on a ship


class _AsCube:
    """A player stand-in drawn as a cube (for the ship's rider)."""
    mode = "cube"

    def __init__(self, p):
        self._p = p

    def __getattr__(self, name):
        return getattr(self._p, name)


def make_sprite(p, skin=None):
    rider = (skin or {}).get("rider", SHIP_RIDER)
    if p.mode == "ship" and rider:
        hull = make_sprite(p, dict(skin or SKINS["ship"][0], rider=None, no_cube=True))
        cube = pygame.transform.smoothscale(make_sprite(_AsCube(p), rider),
                                            (RIDER_SIZE, RIDER_SIZE))
        cx, cy = RIDER_AT.get((skin or {}).get("style"), (33, 20))
        s = pygame.Surface((64, 64), pygame.SRCALPHA)
        s.blit(cube, (cx - RIDER_SIZE // 2, cy - RIDER_SIZE // 2))
        s.blit(hull, (0, 0))                       # the hull covers the cube's bottom
        return s
    if skin and skin["style"] == "custom":           # a player-made pixel skin
        m = p.mode
        if m in CUSTOM_BODY_AT:
            px, x, y = CUSTOM_BODY_AT[m]
            s = make_sprite(p, dict(skin, style="classic"))
            if m == "robot":
                s.fill((0, 0, 0, 0), (17, 8, 31, 34))      # (legs stay, body goes)
            elif m == "spider":
                s.fill((0, 0, 0, 0), (17, 17, 30, 21))
            else:
                s.fill((0, 0, 0, 0), (20, 24, 26, 24))
            s.blit(skin_picture(skin["pixels"], skin["a"], skin["b"], px), (x, y))
            return s
        s = pygame.Surface((64, 64), pygame.SRCALPHA)
        s.blit(skin_picture(skin["pixels"], skin["a"], skin["b"], 4), (0, 0))
        return s
    if skin and skin["style"] == "striped":         # the classic look, with stripes
        base = make_sprite(p, dict(skin, style="classic"))
        a = tuple(skin["a"])
        mask = pygame.mask.from_threshold(base, a + (255,), (6, 6, 6, 255))
        stripes = pygame.Surface((64, 64), pygame.SRCALPHA)
        dark = tuple(int(v * 0.55) for v in a)
        for x in range(-64, 128, 11):
            pygame.draw.line(stripes, dark, (x, 0), (x + 64, 64), 4)
        stripes.blit(mask.to_surface(setcolor=(255, 255, 255, 255), unsetcolor=(0, 0, 0, 0)),
                     (0, 0), special_flags=pygame.BLEND_RGBA_MIN)
        base.blit(stripes, (0, 0))
        return base
    s = pygame.Surface((64, 64), pygame.SRCALPHA)
    m, k = p.mode, INK
    a, b = (skin["a"], skin["b"]) if skin else (PRIMARY, SECONDARY)
    t = p.anim
    if skin and skin["style"] != "classic" and special_sprite(s, m, skin["style"], a, b, k, t, p):
        return s

    if m == "cube":
        pygame.draw.rect(s, k, (11, 11, 42, 42))
        pygame.draw.rect(s, a, (14, 14, 36, 36))
        pygame.draw.rect(s, b, (20, 20, 24, 24))
        pygame.draw.rect(s, k, (23, 25, 5, 7))
        pygame.draw.rect(s, k, (36, 25, 5, 7))
        pygame.draw.rect(s, k, (26, 36, 12, 3))

    elif m == "ball":
        pygame.draw.circle(s, k, (32, 32), 19)
        pygame.draw.circle(s, a, (32, 32), 16)
        pygame.draw.circle(s, b, (32, 32), 9)
        pygame.draw.line(s, k, (16, 32), (48, 32), 3)
        pygame.draw.line(s, k, (32, 16), (32, 48), 3)
        pygame.draw.circle(s, k, (32, 32), 9, 2)

    elif m == "ship":
        pygame.draw.polygon(s, k, [(4, 38), (0, 22), (18, 28)])
        pygame.draw.polygon(s, a, [(6, 37), (3, 26), (15, 29)])
        if not (skin and skin.get("no_cube")):     # (the player's own cube rides instead)
            pygame.draw.rect(s, k, (22, 10, 22, 22))
            pygame.draw.rect(s, b, (24, 12, 18, 18))
            pygame.draw.rect(s, k, (34, 17, 4, 6))
        pygame.draw.polygon(s, k, [(6, 38), (12, 27), (46, 27), (62, 37), (50, 49), (12, 49)])
        pygame.draw.polygon(s, a, [(9, 38), (14, 30), (45, 30), (57, 37), (48, 46), (14, 46)])

    elif m == "ufo":
        pygame.draw.ellipse(s, k, (20, 12, 24, 26))
        pygame.draw.ellipse(s, b, (23, 15, 18, 20))
        pygame.draw.ellipse(s, k, (6, 28, 52, 22))
        pygame.draw.ellipse(s, a, (9, 30, 46, 18))
        for i in range(3):
            pygame.draw.circle(s, k, (20 + i * 12, 40), 3)

    elif m == "wave":
        pts = [(52, 32), (16, 14), (27, 32), (16, 50)]
        pygame.draw.polygon(s, k, pts)
        pygame.draw.polygon(s, a, [(46, 32), (21, 19), (29, 32), (21, 45)])

    elif m == "robot":
        run = p.on_ground
        sw = math.sin(t * 0.45) * 9 if run else 0
        lift = 0 if run else 6
        for hip, foot in (((27, 40), (24 + sw, 54 - lift)), ((37, 40), (40 - sw, 54 - lift))):
            pygame.draw.line(s, k, hip, foot, 8)
            pygame.draw.line(s, b, hip, foot, 4)
        pygame.draw.rect(s, k, (17, 22, 30, 22))
        pygame.draw.rect(s, a, (19, 24, 26, 18))
        pygame.draw.rect(s, k, (20, 8, 28, 18))
        pygame.draw.rect(s, b, (22, 10, 24, 14))
        pygame.draw.rect(s, (255, 255, 255), (35, 13, 9, 7))
        pygame.draw.rect(s, k, (40, 14, 4, 5))

    elif m == "spider":
        for i, hx in enumerate((24, 29, 35, 40)):
            ph = t * 0.5 + i * 1.7
            fx = hx + (-12 if i < 2 else 12) + math.sin(ph) * 5
            fy = 55 - max(0.0, math.sin(ph)) * 7
            pygame.draw.line(s, k, (hx, 38), (fx, fy), 6)
            pygame.draw.line(s, b, (hx, 38), (fx, fy), 3)
        pygame.draw.rect(s, k, (17, 17, 30, 26))
        pygame.draw.rect(s, a, (19, 19, 26, 22))
        pygame.draw.rect(s, (255, 255, 255), (24, 24, 7, 7))
        pygame.draw.rect(s, (255, 255, 255), (35, 24, 7, 7))
        pygame.draw.rect(s, k, (27, 26, 3, 4))
        pygame.draw.rect(s, k, (38, 26, 3, 4))

    elif m == "swing":
        pygame.draw.rect(s, k, (20, 24, 26, 24))
        pygame.draw.rect(s, a, (22, 26, 22, 20))
        pygame.draw.rect(s, k, (26, 31, 4, 6))
        pygame.draw.rect(s, k, (36, 31, 4, 6))
        pygame.draw.line(s, k, (33, 24), (33, 15), 4)
        bw = max(4, int(34 * abs(math.cos(t * 0.8))))
        pygame.draw.rect(s, k, (33 - bw // 2 - 1, 11, bw + 2, 7))
        pygame.draw.rect(s, b, (33 - bw // 2, 12, bw, 5))
    return s


# --------------------------------------------------------------------------
# Save data
# --------------------------------------------------------------------------
# Save files carry a signature ("__sig__") so progress can only change through the
# game: a save edited by hand no longer matches it, and the game goes back to the last
# good copy (kept next to it as .bak).  The edited file is kept as .edited.
# (Anyone who reads this code could still sign a fake save - it stops casual editing.)
SAVE_SEAL = bytes.fromhex("233c5748bca881ac1e250647c2b836384e29418bb6fa553f")
save_notes = []         # messages for the player about a save that was edited


def save_seal(data):
    body = {k: v for k, v in data.items() if k != "__sig__"}
    raw = json.dumps(body, sort_keys=True, separators=(",", ":")).encode("utf-8")
    return hmac.new(SAVE_SEAL, raw, hashlib.sha256).hexdigest()


def read_save_file(path):
    """(data, status): status "ok" (signed by the game), "unsigned" (from before saves
    were signed), "edited" (signature doesn't match), or "missing" (no file / unreadable)."""
    try:
        with open(path) as f:
            data = json.load(f)
    except Exception:
        return None, "missing"
    if not isinstance(data, dict):
        return None, "edited"
    sig = data.pop("__sig__", None)
    if sig is None:
        return data, "unsigned"
    ok = isinstance(sig, str) and hmac.compare_digest(sig, save_seal(data))
    return data, "ok" if ok else "edited"


def load_save_file(path):
    """A save file's progress, or None if there isn't one.  A file that was changed
    outside the game is set aside (.edited) and the last good copy (.bak) used instead."""
    data, status = read_save_file(path)
    if status == "ok":
        return migrate_moved_levels(data)
    backup, bstatus = read_save_file(path + ".bak")
    if status == "missing":
        return backup if bstatus == "ok" else None
    if status == "unsigned" and bstatus != "ok":
        return migrate_moved_levels(data)   # a save from before signing: accepted, once
    try:                                # edited (or unsigned next to a signed backup)
        os.replace(path, path + ".edited")
    except OSError:
        pass
    if bstatus == "ok":
        write_save_file(path, backup)
        save_notes.append("Your save file was changed outside the game, so your last good "
                          "save was loaded")
        return backup
    save_notes.append("Your save file was changed outside the game, so it couldn't be used "
                      "(it was kept as save.json.edited)")
    return {}


def write_save_file(path, data):
    """Write progress with its signature, and keep the same copy as the last good one."""
    body = {k: v for k, v in data.items() if k != "__sig__"}
    body["__sig__"] = save_seal(body)
    try:
        os.makedirs(os.path.dirname(path), exist_ok=True)
        for target in (path, path + ".bak"):
            tmp = target + ".tmp"
            with open(tmp, "w") as f:
                json.dump(body, f)
            os.replace(tmp, target)
        return True
    except OSError:
        return False


def load_save():
    data = load_save_file(SAVE_PATH)
    if data is not None:
        return data
    try:                                # (a very old save from before the data folder)
        with open(OLD_SAVE_PATH) as f:
            data = json.load(f)
        if isinstance(data, dict):
            data.pop("__sig__", None)
            return data
    except Exception:
        pass
    return {}


_save_target = [SAVE_PATH]      # where progress is written (changes with the account)


def migrate_moved_levels(data):
    """Move progress saved under a level's old key (MOVED_LEVELS) to its new one,
    keeping the best of both.  Changes *data* in place and returns it."""
    for old, new in MOVED_LEVELS.items():
        if old in data:
            v = data.pop(old)
            if isinstance(v, (int, float)) and v > data.get(new, 0):
                data[new] = v
        if old + "#coins" in data:
            v = data.pop(old + "#coins")
            if isinstance(v, list):
                have = {tuple(c) for c in data.get(new + "#coins", []) if isinstance(c, list)}
                have |= {tuple(c) for c in v if isinstance(c, list)}
                data[new + "#coins"] = sorted(list(c) for c in have)
    return data


def merge_progress(base, incoming):
    """Merge *incoming* progress into *base*, keeping the best of each.

    Progress only ever grows: a level's best % is the larger of the two, coins and
    unlocks are unioned.  If the two are equal, nothing changes.  Settings and the
    current skin choice are "current state", not progress, so *incoming* wins there.
    *base* is mutated in place and returned.
    """
    incoming = migrate_moved_levels(dict(incoming))
    for k, v in incoming.items():
        if k == "__settings__" or (k == "__skins__" and isinstance(v, dict)):
            base[k] = v                                   # current state wins
        elif k == "__unlocks__" and isinstance(v, dict):
            u = dict(base.get("__unlocks__") or {})
            for name, on in v.items():
                u[name] = bool(u.get(name)) or bool(on)   # unlocked anywhere -> unlocked
            base[k] = u
        elif k.endswith("#coins") and isinstance(v, list):
            have = {tuple(c) for c in base.get(k, []) if isinstance(c, (list, tuple))}
            have |= {tuple(c) for c in v if isinstance(c, (list, tuple))}
            base[k] = sorted(list(c) for c in have)
        elif isinstance(v, (int, float)) and not k.startswith("__"):
            if v > base.get(k, 0):                        # keep the higher best %
                base[k] = v
        else:
            base.setdefault(k, v)
    return base


def write_save(data):
    try:
        path = _save_target[0]
        os.makedirs(os.path.dirname(path), exist_ok=True)
        # A shared (cloud-synced) file may have a better run from another computer.
        # Merge it in first so a save never replaces a higher best with a lower one,
        # then mirror the merged result back into memory.
        merged = data
        disk = load_save_file(path)             # (only progress the game itself saved)
        if disk:
            merged = merge_progress(disk, data)
        write_save_file(path, merged)
        if merged is not data:
            data.clear()
            data.update(merged)
        if path != SAVE_PATH:
            _sync.push(data)            # signed in to a server account: sync it
    except Exception:
        pass


def write_json(path, data):
    try:
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w") as f:
            json.dump(data, f)
        return True
    except Exception:
        return False


# --------------------------------------------------------------------------
# Accounts (stored on this computer).  Passwords are never saved - only a salted,
# slow hash of them, so nobody can read them back out of the file.
# --------------------------------------------------------------------------
def account_key(name):
    return " ".join(name.split()).lower()


ONLINE_SUBDIR = "PythonDashAccounts"     # made inside the shared online folder


def online_root(folder):
    """Where accounts live inside a shared (Google Drive / Dropbox / OneDrive) folder."""
    return os.path.join(folder, ONLINE_SUBDIR) if folder else None


def _read_local_accounts():
    try:
        with open(ACCOUNTS_PATH) as f:
            a = json.load(f)
        if isinstance(a, dict) and isinstance(a.get("users"), dict):
            a.setdefault("current", None)
            return a
    except Exception:
        pass
    return {"users": {}, "current": None}


def _user_ok(u):
    return isinstance(u, dict) and all(isinstance(u.get(k), str) for k in
                                       ("name", "salt", "hash", "file"))


def user_file_name(key):
    """One file per account in the online folder.  Named from the (lower-case) name in
    hex, so two different names can never end up as the same file."""
    return key.encode("utf-8").hex() + ".json"


def load_accounts(root=None):
    """Accounts on this computer (root=None) or in the shared online folder."""
    local = _read_local_accounts()
    if not root:
        return local
    users = {}
    try:
        names = os.listdir(os.path.join(root, "users"))
    except OSError:
        names = []
    for fn in names:
        if not fn.endswith(".json"):
            continue
        try:
            with open(os.path.join(root, "users", fn)) as f:
                u = json.load(f)
        except Exception:
            continue
        if _user_ok(u):
            users[account_key(u["name"])] = u
    return {"users": users, "current": local.get("current"), "online": True}


def store_current(key):
    """Who is signed in is remembered per computer, never in the shared folder."""
    local = _read_local_accounts()
    local["current"] = key
    write_json(ACCOUNTS_PATH, local)


def save_new_account(accounts, key, root=None):
    """Write a just-created account.  In the online folder the file is created only if it
    doesn't exist yet, so two people can't grab the same name.  Error message or None."""
    user = accounts["users"][key]
    if not root:
        local = _read_local_accounts()
        local["users"][key] = user
        return None if write_json(ACCOUNTS_PATH, local) else "Couldn't save the account"
    path = os.path.join(root, "users", user_file_name(key))
    try:
        os.makedirs(os.path.dirname(path), exist_ok=True)
        fd = os.open(path, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
    except FileExistsError:
        return "That name is taken - pick another one"
    except OSError:
        return "Can't reach the accounts folder"
    with os.fdopen(fd, "w") as f:
        json.dump(user, f)
    return None


def change_account_password(accounts, key, new_password, root=None):
    """Give an account (on this computer, or in the shared online folder) a new password.
    Error message or None.  (Its progress stays where it is.)"""
    u = dict(accounts["users"][key])
    salt = os.urandom(16)
    u["salt"], u["hash"] = salt.hex(), hash_password(new_password, salt)
    if not root:
        local = _read_local_accounts()
        local["users"][key] = u
        ok = write_json(ACCOUNTS_PATH, local)
    else:
        ok = write_json(os.path.join(root, "users", user_file_name(key)), u)
    if not ok:
        return "Couldn't save the new password"
    accounts["users"][key] = u
    return None


def hash_password(password, salt):
    return hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt, 120000).hex()


def account_name_problem(name):
    """Why a new account name isn't allowed (or None if it's fine)."""
    name = " ".join(name.split())
    if len(name) < ACCOUNT_NAME_MIN:
        return "Names need at least %d characters" % ACCOUNT_NAME_MIN
    if len(name) > ACCOUNT_NAME_MAX:
        return "Names can be at most %d characters" % ACCOUNT_NAME_MAX
    if not all(ch.isalnum() or ch in " -_" for ch in name):
        return "Names can only use letters, numbers, spaces, - and _"
    return None


def create_account(accounts, name, password):
    """Add an account.  Returns an error message, or None on success."""
    name = " ".join(name.split())
    problem = account_name_problem(name)
    if problem:
        return problem
    if account_key(name) in accounts["users"]:
        return "That name is taken - pick another one"
    if len(password) < PASSWORD_MIN:
        return "Passwords need at least %d characters" % PASSWORD_MIN
    salt = os.urandom(16)
    accounts["users"][account_key(name)] = {
        "name": name, "salt": salt.hex(), "hash": hash_password(password, salt),
        "file": slugify(name) + "-" + salt.hex()[:6] + ".json"}
    return None


def check_login(accounts, name, password):
    """The account if the name and password match, else None."""
    u = accounts["users"].get(account_key(name))
    if not u:
        hash_password(password, b"0" * 16)        # same delay either way
        return None
    try:
        good = hmac.compare_digest(hash_password(password, bytes.fromhex(u["salt"])), u["hash"])
    except (ValueError, KeyError):
        return None
    return u if good else None


def store_server_session(user):
    """Remember (on this computer) which server account is signed in, or forget it."""
    local = _read_local_accounts()
    if user:
        local["server_session"] = {"url": user.get("url") or SERVER_URLS[0],
                                   "name": user["name"], "token": user["token"]}
    else:
        local.pop("server_session", None)
    write_json(ACCOUNTS_PATH, local)


def saved_server_session():
    sess = _read_local_accounts().get("server_session")
    if (isinstance(sess, dict) and sess.get("url") in SERVER_URLS
            and isinstance(sess.get("name"), str) and isinstance(sess.get("token"), str)):
        return {"name": sess["name"], "token": sess["token"], "server": True,
                "url": sess["url"]}
    return None


def account_save_path(user, root=None):
    if user.get("server"):          # server account: a copy of its progress lives here too
        return os.path.join(ACCOUNT_DIR, "server-" + user_file_name(account_key(user["name"])))
    base = os.path.join(root, "progress") if root else ACCOUNT_DIR
    return os.path.join(base, os.path.basename(user["file"]))




# --------------------------------------------------------------------------
# Talking to the Python Dash server (SERVER_URL)
# --------------------------------------------------------------------------
class ServerError(Exception):
    def __init__(self, msg, status=0, server=None):
        super().__init__(msg)
        self.status = status        # 0 = no server could be reached
        self.server = server        # which server said no


_server_down = {}               # server url -> time it can be tried again
SERVER_RETRY_SECONDS = 60


def server_call(method, path, body=None, token=None, timeout=12):
    """One JSON request to the server.  If SERVER_URL is off it is redirected to the
    backup servers, in order.  Returns the reply (a dict, with "_server" = the address
    that answered) or raises ServerError with a message to show the player."""
    if not SERVER_URLS:
        raise ServerError("No server is set up")
    data = json.dumps(body).encode("utf-8") if body is not None else None
    headers = {"User-Agent": "PythonDash", "Content-Type": "application/json"}
    if token:
        headers["Authorization"] = "Bearer " + token
    now = __import__("time").time()
    order = ([u for u in SERVER_URLS if _server_down.get(u, 0) <= now]
             + [u for u in SERVER_URLS if _server_down.get(u, 0) > now])  # down ones last
    for url in order:
        try:
            status, raw = net_request(method, url + path, data, headers, timeout)
        except Exception:
            _server_down[url] = now + SERVER_RETRY_SECONDS    # off: try the next one
            continue
        if status == 503:                           # switched OFF on its review page:
            _server_down[url] = now + SERVER_RETRY_SECONDS    # try the next one
            continue
        if status >= 400:
            _server_down.pop(url, None)             # it's on - and it answered "no"
            try:
                msg = json.loads(raw.decode("utf-8")).get("error")
            except Exception:
                msg = None
            raise ServerError(msg or "The server said no (%d)" % status, status, url)
        try:
            reply = json.loads(raw.decode("utf-8") or "{}")
        except ValueError:
            raise ServerError("The server sent something odd back", 0, url)
        _server_down.pop(url, None)
        if not isinstance(reply, dict):
            raise ServerError("The server sent something odd back", 0, url)
        reply["_server"] = url
        return reply
    raise ServerError("Can't reach the Python Dash server" + (
        "s" if len(SERVER_URLS) > 1 else ""))


def progress_only(data):
    """What gets synced: everything but this computer's settings."""
    return {k: v for k, v in data.items() if k != "__settings__"}


class ProgressSync:
    """Sends progress to the server in the background, automatically, every time the
    game saves.  Only the newest copy is sent; if the server can't be reached it tries
    again a little later (and the server merges, so nothing is ever lost)."""

    def __init__(self):
        self.token = None
        self.pending = None
        self.lock = threading.Lock()
        self.wake = threading.Event()
        self.merged = None          # progress the server sent back (merged), for the game
        self.thread = None

    def start(self, token):
        self.token = token
        if not self.thread:
            self.thread = threading.Thread(target=self.run, daemon=True)
            self.thread.start()

    def stop(self):
        with self.lock:
            self.token, self.pending = None, None

    def push(self, data):
        if not self.token:
            return
        with self.lock:
            self.pending = copy.deepcopy(progress_only(data))
        self.wake.set()

    def run(self):
        while True:
            self.wake.wait(30)
            self.wake.clear()
            self.send_once()

    def send_once(self):
        """Send the newest progress (if any) to the server, once."""
        if True:
            with self.lock:
                data, token = self.pending, self.token
            if data is None or not token:
                return
            try:
                reply = server_call("PUT", "/api/progress", {"progress": data}, token)
                with self.lock:
                    if self.pending is data:
                        self.pending = None
                    if isinstance(reply.get("progress"), dict):
                        self.merged = reply["progress"]
            except ServerError:
                pass                    # offline: try again on the next save (or in 30 s)


_sync = ProgressSync()


# --------------------------------------------------------------------------
# Online levels + music, from the GitHub repo (REPO).  Everything here runs on a
# background thread so the game never freezes while it downloads.
# --------------------------------------------------------------------------
def http_get(url, timeout=15):
    status, body = net_request("GET", url, headers={"User-Agent": "PythonDash"},
                               timeout=timeout)
    if status != 200:
        raise OSError("HTTP %d" % status)
    return body


def raw_url(path, name):
    return "https://raw.githubusercontent.com/%s/%s/%s/%s" % (
        REPO, REPO_BRANCH, path, urllib.parse.quote(name))


def repo_list(path, exts):
    """[(file name, download url)] of the files in a folder of the repo.  Uses GitHub's
    API, and if that's unavailable (it allows 60 lookups an hour) reads the repo page."""
    try:
        data = json.loads(http_get("https://api.github.com/repos/%s/contents/%s?ref=%s"
                                   % (REPO, path, REPO_BRANCH)))
        if isinstance(data, list):
            return sorted(((f["name"], f.get("download_url") or raw_url(path, f["name"]))
                           for f in data if f.get("type") == "file"
                           and f["name"].lower().endswith(exts)), key=lambda t: t[0].lower())
    except Exception:
        pass
    html = http_get("https://github.com/%s/tree/%s/%s" % (REPO, REPO_BRANCH, path)).decode(
        "utf-8", "ignore")
    names = set()
    for m in __import__("re").finditer(r'"name":"([^"\\]+)"', html):
        n = m.group(1)
        if n.lower().endswith(exts):
            names.add(n)
    return sorted(((n, raw_url(path, n)) for n in names), key=lambda t: t[0].lower())


HARDEST_FILE = "hardest_levels.json"   # the curated hardest-levels list (admins edit it)
# Main levels kept in the repo's main_levels/ folder (only AXO and AugmentedMagic can
# change it - see .github/CODEOWNERS).  A copy is kept here so they work offline too.
REPO_MAIN_FOLDER = "main_levels"
REPO_MAIN_DIR = os.path.join(DATA_DIR, "repo_main_levels")
REPO_MAIN_META = os.path.join(REPO_MAIN_DIR, "_main_levels.json")


def fetch_repo_main_levels(out):
    """Download the main levels in the repo's main_levels/ folder into REPO_MAIN_DIR.
    Each level needs a difficulty: from main_levels/_main_levels.json
    ({"file.json": {"name": ..., "difficulty": "HARD"}}) or a "difficulty" in the file."""
    try:
        files = repo_list(REPO_MAIN_FOLDER, (".json",))
        meta = {}
        for fn, url in files:
            if fn == "_main_levels.json":
                try:
                    m = json.loads(http_get(url).decode("utf-8"))
                    meta.update(m if isinstance(m, dict) else {})
                except Exception:
                    pass
        os.makedirs(REPO_MAIN_DIR, exist_ok=True)
        keep = {"_main_levels.json"}
        for fn, url in files:
            if fn.startswith("_"):
                continue
            try:
                raw = http_get(url)
                j = json.loads(raw.decode("utf-8"))
                LevelData.from_json(dict(j, music_data=None))      # a real level?
            except Exception:
                continue
            info = dict(meta.get(fn) or {}) if isinstance(meta.get(fn), dict) else {}
            if parse_difficulty(info.get("difficulty"))[0] not in MAIN_DIFFICULTIES:
                d = parse_difficulty(j.get("difficulty"))
                info["difficulty"] = (difficulty_text(*d) if d[0] in MAIN_DIFFICULTIES
                                      else "HARD")
            meta[fn] = info
            keep.add(fn)
            with open(os.path.join(REPO_MAIN_DIR, os.path.basename(fn)), "wb") as f:
                f.write(raw)
        for fn in os.listdir(REPO_MAIN_DIR):           # removed from the repo: remove here
            if fn not in keep and fn.endswith(".json"):
                try:
                    os.remove(os.path.join(REPO_MAIN_DIR, fn))
                except OSError:
                    pass
        write_json(REPO_MAIN_META, {k: v for k, v in meta.items() if k in keep})
        out["status"] = "ok"
    except Exception as ex:
        out["status"] = "error"
        out["err"] = str(ex)


def fetch_hardest(out, fresh=False):
    """Download the curated hardest-levels list from the repo (read-only).  Fills *out*
    with {"status": "ok", "ranks": <the list>} or {"status": "error", ...}.  The list is
    the {"first": ..., "second": ...} file (or the older {"ranks": [...]}) - set_ranks
    reads either.  fresh=True skips GitHub's copy that can be a few minutes old."""
    try:
        url = "https://raw.githubusercontent.com/%s/%s/%s" % (REPO, REPO_BRANCH, HARDEST_FILE)
        if fresh:
            url += "?t=%d" % int(time.time())
        data = json.loads(http_get(url).decode("utf-8"))
        if isinstance(data, dict) and any(k in data for k in RANK_SLOTS):
            ranks = data                                  # the {"first": ...} list
        else:
            ranks = data.get("ranks") if isinstance(data, dict) else data
            if not isinstance(ranks, list):
                raise ValueError("hardest_levels.json has no ranks in it")
        out["ranks"] = ranks
        out["status"] = "ok"
    except Exception as e:
        out["err"] = str(e)
        out["status"] = "error"


# --------------------------------------------------------------------------
# Events: events.json in the repo (AXO and AugmentedMagic plan them on the server's review
# page).  An event runs from its start date to its end date (both included, the
# player's own calendar).  Beating its levels while it runs earns its rewards - skins.
#   {"events": [{"id": "holiday-2026", "name": "Holiday Event", "description": "...",
#     "start": "2026-12-18", "end": "2027-01-05",
#     "levels": ["ingame:Snowy Start", "online:candy-cane"],
#     "rewards": [{"need": 1, "skin": "custom:santa-hat-axo.json"},
#                 {"need": 0, "skin": "striped_red"},          (need 0 = all its levels)
#                 {"levels": ["ingame:Snowy Start"], "skin": "custom:snowflake.json"}],
#     "only_during": true, "yearly": false}]}
# "skin" is a skin type (every colour of it) or one colour's id.  A reward with "levels"
# needs those exact levels beaten (instead of any "need" of them).  A main level whose
# _main_levels.json entry has "event": "<id>" stays hidden until its event starts.
# "only_during": the event's levels (main and online - built-in ones can't be hidden)
# can only be played while it's on: hidden before and after.
# "yearly": it comes back every year on the same dates (beats count again each year;
# rewards once earned stay).  The EVENTS screen lists events on now, upcoming ones
# starting within EVENT_SOON_DAYS, and past ones.
# --------------------------------------------------------------------------
EVENTS_FILE = "events.json"
EVENTS_CACHE = os.path.join(DATA_DIR, "events.json")
EVENTS = []


def event_today():
    """Today's date (the player's computer), as "YYYY-MM-DD"."""
    return time.strftime("%Y-%m-%d")


def _event_date(v):
    v = str(v or "").strip()
    try:
        time.strptime(v, "%Y-%m-%d")
        return v
    except ValueError:
        return None


def clean_events(data):
    """The events in an events.json, made safe (bad ones are skipped)."""
    out = []
    evs = data.get("events") if isinstance(data, dict) else None
    for ev in evs if isinstance(evs, list) else []:
        if not isinstance(ev, dict):
            continue
        start, end = _event_date(ev.get("start")), _event_date(ev.get("end"))
        levels = [str(r).strip() for r in (ev.get("levels") or [])
                  if isinstance(r, str) and r.partition(":")[0] in ("ingame", "online")
                  and r.partition(":")[2].strip()]
        if not (start and end and start <= end and levels):
            continue
        rewards = []
        for rw in ev.get("rewards") or []:
            if not isinstance(rw, dict) or not str(rw.get("skin") or "").strip():
                continue
            # "levels": beat these exact levels (they must be in the event's list)
            # instead of any "need" of them
            only = [str(r).strip() for r in (rw.get("levels") or [])
                    if isinstance(r, str) and str(r).strip() in levels]
            try:
                need = max(0, int(rw.get("need") or 0))
            except (TypeError, ValueError):
                continue
            rw_out = {"need": len(only) if only else (min(need, len(levels)) or len(levels)),
                      "skin": str(rw["skin"]).strip()}
            if only:
                rw_out["levels"] = list(dict.fromkeys(only))
                rw_out["need"] = len(rw_out["levels"])
            rewards.append(rw_out)
        name = " ".join(str(ev.get("name") or "Event").split())[:40]
        out.append({"id": slugify(str(ev.get("id") or name))[:40], "name": name,
                    "description": str(ev.get("description") or "")[:200],
                    "start": start, "end": end, "levels": levels[:20],
                    "rewards": rewards[:10],
                    # true: its levels can only be played while the event is on
                    "only_during": bool(ev.get("only_during")),
                    # true: it comes back every year on the same dates
                    "yearly": bool(ev.get("yearly"))})
    return out


EVENT_SOON_DAYS = 30          # upcoming events show on the EVENTS screen this close


def _ev_date(v):
    return datetime.date(*(int(x) for x in v.split("-")))


def event_runs(ev, day=None):
    """Every time the event runs, up to a year after *day*: [(start, end)] as
    "YYYY-MM-DD".  A yearly event runs on the same dates each year (Feb 29 -> Feb 28)."""
    day = day or event_today()
    if not ev.get("yearly"):
        return [(ev["start"], ev["end"])]
    s0, e0 = _ev_date(ev["start"]), _ev_date(ev["end"])
    length, out = e0 - s0, []
    for y in range(s0.year, _ev_date(day).year + 2):
        try:
            st = s0.replace(year=y)
        except ValueError:                                   # (Feb 29 in a normal year)
            st = s0.replace(year=y, day=28)
        out.append((st.isoformat(), (st + length).isoformat()))
    return out


def event_span(ev, day=None):
    """(start, end) of the run that matters on *day*: the one that's on, else the next one
    if it starts within EVENT_SOON_DAYS, else the last one that ended, else the first."""
    day = day or event_today()
    runs = event_runs(ev, day)
    for a, b in runs:
        if a <= day <= b:
            return a, b
    nxt = [r for r in runs if r[0] > day]
    past = [r for r in runs if r[1] < day]
    if nxt and (event_days(day, nxt[0][0]) <= EVENT_SOON_DAYS or not past):
        return nxt[0]
    return past[-1] if past else runs[0]


def event_state(ev, day=None):
    """"active" while it runs, "upcoming" before it first starts, "ended" after a run
    (a yearly event between two runs is "ended" - its last run is over)."""
    day = day or event_today()
    runs = event_runs(ev, day)
    if any(a <= day <= b for a, b in runs):
        return "active"
    return "ended" if any(b < day for a, b in runs) else "upcoming"


def event_section(ev, day=None):
    """Where the EVENTS screen lists it: "now", "upcoming" (starts within
    EVENT_SOON_DAYS), "past", or None (not shown yet)."""
    day = day or event_today()
    st = event_state(ev, day)
    if st == "active":
        return "now"
    a, _ = event_span(ev, day)
    if a > day and event_days(day, a) <= EVENT_SOON_DAYS:
        return "upcoming"
    return "past" if st == "ended" else None


def event_run_id(ev, day=None):
    """Which run beats are saved under: the event's id (a yearly event: id@year)."""
    if not ev.get("yearly"):
        return ev["id"]
    return "%s@%s" % (ev["id"], event_span(ev, day)[0][:4])


def reward_text(ev, rw):
    """What a reward asks for: "Beat Snowy Start", "Beat all 3 levels", "Beat 2 levels"."""
    if rw.get("levels"):
        return "Beat " + " + ".join(r.partition(":")[2] for r in rw["levels"])
    if rw["need"] == len(ev["levels"]) and rw["need"] > 1:
        return "Beat all %d levels" % rw["need"]
    return "Beat %d level%s" % (rw["need"], "" if rw["need"] == 1 else "s")


def reward_earned(ev, rw, beaten):
    """beaten(ref) -> was that event level beaten during the event?"""
    if rw.get("levels"):
        return all(beaten(r) for r in rw["levels"])
    return sum(1 for r in ev["levels"] if beaten(r)) >= rw["need"]


def reward_count(ev, rw, beaten):
    """(done, needed) for a reward's progress."""
    refs = rw.get("levels") or ev["levels"]
    return min(rw["need"], sum(1 for r in refs if beaten(r))), rw["need"]


def closed_event_levels(day=None):
    """("ingame" names, "online" names) of levels in events that only open during the
    event and aren't on right now (unless another event that's on has them too)."""
    shut, open_ = set(), set()
    for ev in EVENTS:
        on = event_state(ev, day) == "active"
        for ref in ev["levels"]:
            key = (ref.partition(":")[0], ref.partition(":")[2].strip().lower())
            if on:
                open_.add(key)
            elif ev.get("only_during"):
                shut.add(key)
    shut -= open_
    return ({n for k, n in shut if k == "ingame"}, {n for k, n in shut if k == "online"})


def event_days(a, b):
    """Days from date a to date b ("YYYY-MM-DD")."""
    ta = time.mktime(time.strptime(a, "%Y-%m-%d"))
    tb = time.mktime(time.strptime(b, "%Y-%m-%d"))
    return int(round((tb - ta) / 86400))


def set_events(data):
    EVENTS[:] = clean_events(data)


def load_cached_events():
    try:
        with open(EVENTS_CACHE) as f:
            set_events(json.load(f))
    except (OSError, ValueError):
        pass


def fetch_events(out):
    """Download events.json from the repo (and keep a copy for offline play)."""
    try:
        url = "https://raw.githubusercontent.com/%s/%s/%s?t=%d" % (
            REPO, REPO_BRANCH, EVENTS_FILE, int(time.time()))
        raw = http_get(url)
        data = json.loads(raw.decode("utf-8"))
        clean_events(data)
        os.makedirs(DATA_DIR, exist_ok=True)
        with open(EVENTS_CACHE, "wb") as f:
            f.write(raw)
        out["data"] = data
        out["status"] = "ok"
    except Exception as e:
        out["err"] = str(e)
        out["status"] = "error"


def parse_version(v):
    """A level's version "1.4" as (1, 4).  Levels without one are 1.0."""
    try:
        a, b = str(v or "1.0").split(".")[:2]
        return max(1, int(a)), max(0, int(b))
    except (ValueError, TypeError):
        return 1, 0


def version_str(v):
    return "%d.%d" % parse_version(v)


_local_versions = {}            # path -> (file time, version)


def local_version(path):
    """The version of a downloaded level file (cached until the file changes)."""
    try:
        mtime = os.path.getmtime(path)
    except OSError:
        return None
    hit = _local_versions.get(path)
    if hit and hit[0] == mtime:
        return hit[1]
    try:
        with open(path) as f:
            v = version_str(json.load(f).get("version"))
    except (OSError, ValueError, AttributeError):
        v = None
    _local_versions[path] = (mtime, v)
    return v


def sync_downloaded_rating(fn, rating):
    """A level rated (or re-rated) after you downloaded it: give your copy that rating
    too, so the Downloaded Levels tab shows it.  Nothing else in your copy changes."""
    path = os.path.join(OTHER_DIR, os.path.basename(fn))
    try:
        with open(path) as f:
            j = json.load(f)
    except (OSError, ValueError):
        return                                        # (not downloaded)
    if not isinstance(j, dict) or str(j.get("difficulty") or "").upper() == rating:
        return
    if rating:
        j["difficulty"] = rating
    else:
        j.pop("difficulty", None)
    write_json(path, j)


def fetch_online_levels(out):
    """Fill out["levels"] with what's online: name, author, modes and the raw file."""
    try:
        found = []
        for fn, url in repo_list("levels", (".json",))[:150]:
            try:
                raw = http_get(url)
                j = json.loads(raw.decode("utf-8"))
                j.pop("music_data", None)                 # (just a preview for now)
                d = LevelData.from_json(j)
                found.append({"file": fn, "raw": raw, "name": d.name, "author": d.author,
                              "modes": d.mode_list(), "objects": d.object_count(),
                              "coins": min(MAX_COINS, d.coin_count()),
                              "music": j.get("music") or "", "description": d.description,
                              "uploaded": str(j.get("uploaded_at") or ""),
                              "version": version_str(j.get("version")),
                              "rating": level_rating(d), "demon": d.demon})
                sync_downloaded_rating(fn, d.difficulty)
            except Exception:
                continue
        out["levels"] = found
        out["status"] = "ok"
    except Exception as ex:
        out["status"] = "error"
        out["err"] = "Couldn't reach GitHub (%s)" % (getattr(ex, "reason", None) or ex)


def fetch_online_music(out):
    try:
        out["songs"] = repo_list("music", MUSIC_EXTS)
        # each song's fingerprint (GitHub's file sha), to spot a song you have under
        # another name (the game names its copies of songs by their content)
        out["index"] = {}
        try:
            data = json.loads(http_get("https://api.github.com/repos/%s/contents/music?ref=%s"
                                       % (REPO, REPO_BRANCH)))
            out["index"] = {f["sha"]: f["name"] for f in data
                            if isinstance(f, dict) and f.get("sha") and f.get("name")}
        except Exception:
            pass
        out["status"] = "ok"
    except Exception as ex:
        out["status"] = "error"
        out["err"] = "Couldn't reach GitHub (%s)" % (getattr(ex, "reason", None) or ex)


def download_song(name, url=None):
    """Download a song from the repo into the music folder (kept under its own name)."""
    dest = os.path.join(MUSIC_DIR, os.path.basename(name))
    if os.path.isfile(dest):
        return dest
    data = http_get(url or raw_url("music", name), timeout=60)
    os.makedirs(MUSIC_DIR, exist_ok=True)
    with open(dest, "wb") as f:
        f.write(data)
    return dest
# --------------------------------------------------------------------------
# Level editor
# --------------------------------------------------------------------------
_DIRS = ("tl", "tr", "bl", "br")
SLOPE_ROWS = [[("ramp_" + d, "1:1 " + d.upper()) for d in _DIRS]
              + [("gramp_" + d, "1:2 " + d.upper()) for d in _DIRS],
              [("sramp_" + d, "2:1 " + d.upper()) for d in _DIRS]]
# pads and orbs in the palette: (kind, label).  "I-" = invisible, "C-" = click pad.
_PAD_LABELS = [("pad", "PAD"), ("ppad", "PAD -"), ("rpad", "PAD +"), ("dpad", "PAD v"),
               ("gpad", "PAD G"), ("spad", "PAD S")]
_ORB_LABELS = [("orb", "ORB"), ("porb", "ORB -"), ("rorb", "ORB +"), ("dorb", "ORB v"),
               ("gorb", "ORB G"), ("sorb", "ORB S"), ("dashorb", "DASH"),
               ("gdashorb", "DASH G"), ("grorb", "GREEN")]
TAB_DEFS = {
    # layer -> [(tab name, [row 1 tools, row 2 tools]), ...]   tool = (id, label)
    "main": [
        ("OBJECTS", [[("block", "BLOCK"), ("spike", "SPIKE ^"), ("spike_d", "SPIKE v"),
                      ("spike_l", "SPIKE <"), ("spike_r", "SPIKE >"), ("coin", "COIN"),
                      ("text", "TEXT"), ("dmark", "D BLOCK"), ("setup", "SETUP")], []]),
        ("SLOPES", SLOPE_ROWS),
        ("PADS", [[(k, l) for k, l in _PAD_LABELS],
                  [("i" + k, "I-" + l) for k, l in _PAD_LABELS]]),
        ("ORBS", [[(k, l) for k, l in _ORB_LABELS],
                  [("i" + k, "I-" + l) for k, l in _ORB_LABELS]]),
        ("CLICK PADS", [[("c" + k, "C-" + l) for k, l in _PAD_LABELS],
                        [("ic" + k, "IC-" + l) for k, l in _PAD_LABELS]]),
        # upside-down pads (INVIS makes them invisible too)
        ("UPSIDE PADS", [[(k + "_u", "U-" + l) for k, l in _PAD_LABELS],
                         [("c" + k + "_u", "UC-" + l) for k, l in _PAD_LABELS]]),
        ("CLICK ORBS", [[("c" + k, "C-" + l) for k, l in _ORB_LABELS],
                        [("ic" + k, "IC-" + l) for k, l in _ORB_LABELS]]),
        ("PORTALS", [[("portal:" + m, m.upper()) for m in MODE_ORDER],
                     [("portal:miniwave", "MINI WAVE"), ("finish", "FINISH"),
                      ("grav_d", "GRAV v"), ("grav_u", "GRAV ^"), ("dual_on", "SYMMETRY"),
                      ("dual_off", "UNSYM"), ("checkpoint", "CHECKPT"), ("start", "START")]]),
        ("SPEED", [[("speed:%g" % v, "%gx" % v) for v in SPEED_VALUES], []]),
        ("TRIGGERS", [[("trig:move", "MOVE"), ("trig:reveal", "REVEAL"),
                       ("light:flicker_on", "FLICK ON"), ("light:flicker_off", "FLICK OFF"),
                       ("light:close_circle", "CLOSE"),
                       ("light:open_circle", "OPEN")],
                      [("trig:particle", "PARTICLE"), ("trig:pulse", "PULSE"),
                       ("trig:rotate", "ROTATE"), ("trig:count", "COUNT"),
                       ("trig:camera", "CAMERA"), ("trig:scale", "GROW"),
                       ("trig:follow", "LOCK"), ("trig:shake", "SHAKE")]]),
    ],
    "bg": [
        ("BACKGROUND", [[("block", "BLOCK"), ("spike", "SPIKE ^"), ("spike_d", "SPIKE v"),
                         ("spike_l", "SPIKE <"), ("spike_r", "SPIKE >")], []]),
        ("BG SLOPES", SLOPE_ROWS),
    ],
    "fg": [
        ("FOREGROUND", [[("block", "BLOCK"), ("spike", "SPIKE ^"), ("spike_d", "SPIKE v"),
                         ("spike_l", "SPIKE <"), ("spike_r", "SPIKE >"), ("text", "TEXT")],
                        []]),
        ("FG SLOPES", SLOPE_ROWS),
    ],
}
TOOL_HELP = {
    "block": "Solid block", "spike": "Spike", "spike_d": "Upside-down spike",
    "spike_l": "Spike pointing left", "spike_r": "Spike pointing right",
    "portal:miniwave": "Mini wave portal: a smaller wave that moves twice as steeply",
    "ramp_tl": "Ramp: top-left half", "ramp_tr": "Ramp: top-right half",
    "ramp_bl": "Ramp: bottom-left half (downhill)", "ramp_br": "Ramp: bottom-right half (uphill)",
    "setup": "Setup - click a pad or orb to set it up: infinite orb, no / custom particles "
             " (or select some and press O)",
    "trig:follow": "Lock to player trigger - a group moves along with you",
    "trig:shake": "Shake trigger - shakes the camera, the whole screen or a group",
    "dmark": "D block - put it on a block or slope: the wave slides along it instead of "
             "dying  (spikes still kill; invisible in play; right click removes it)",
    "coin": "Coin - collect them all in normal mode", "text": "Text box - click to type  (in the box: UP/DOWN size, TAB in front / behind)",
    "trig:move": "Move trigger - moves a group when you pass it",
    "trig:reveal": "Reveal trigger - makes a group appear (or disappear)",
    "light:flicker_on": "Light trigger - lights flicker back on",
    "light:flicker_off": "Light trigger - lights flicker off",
    "light:close_circle": "Light trigger - darkness closes in to a circle around you",
    "light:open_circle": "Light trigger - the circle of light opens back up",
    "dual_on": "Symmetry portal - a second you on the other side, same game mode, "
               "inverse gravity",
    "dual_off": "Unsymmetry portal - back to just one of you",
    "start": "Start - where the player begins (one per level; erase it for the usual spot)",
    "checkpoint": "Checkpoint - put it in a mode portal: practice mode and warping put you "
                  "here instead of the portal's usual spot (invisible in play)",
    "trig:particle": "Particle trigger - a burst (or a stream) of particles",
    "trig:pulse": "Pulse trigger - flashes the screen, or a group, a colour",
    "trig:rotate": "Rotate trigger - spins a group (around itself or another group)",
    "trig:count": "Count trigger - adds to a counter; at the target it reveals / hides a group",
    "trig:camera": "Camera trigger - zooms in or out (0.1 - 2) and / or shifts the view",
    "trig:scale": "Grow / shrink trigger - makes everything in a group bigger or smaller  "
                  "(hitboxes too; portals keep their size)",
    "pad": "Yellow pad - bounces you up", "dpad": "Blue pad - slams you down",
    "ppad": "Pink pad - a weaker jump pad", "rpad": "Red pad - a stronger jump pad",
    "gpad": "Gravity pad - flips gravity and sends you to the other side",
    "spad": "Spider pad - teleports you to the opposite surface, like a spider click",
    "orb": "Yellow orb - bounces you up", "dorb": "Blue orb - slams you down",
    "porb": "Pink orb - a weaker jump orb", "rorb": "Red orb - a stronger jump orb",
    "gorb": "Gravity orb - flips gravity and sends you to the other side",
    "grorb": "Green orb - flips gravity only: you keep your momentum, no jump or push",
    "sorb": "Spider orb - teleports you to the opposite surface, like a spider click",
    "dashorb": "Dash orb - fly straight ahead while you hold",
    "gdashorb": "Gravity dash orb - flips gravity, then dashes straight ahead",
    "select": "Select: drag an area, then Ctrl+C / X / V, DELETE, G = set group",
    "color": "Colour for new background blocks (with a selection: recolours it)."
             "  Right-click to edit",
    "objcolor": "Colour for blocks, spikes and ramps (with a selection: recolours it)."
                "  Right-click to edit",
    "editcolor": "Change the selected colour - everything using it updates",
    "theme": "Background theme for the whole level - or select an area first to give just "
             "that part its own (right-click: back)",
    "area": "This area's own background (click again for the next; after the last it's "
            "removed). DELETE removes areas inside the selection too",
    "erase": "Eraser (right mouse button erases with any tool)",
    "delete": "Delete the selection - or press DELETE / BACKSPACE over any object",
    "copy": "Copy the selection (Ctrl/Cmd+C)", "cut": "Cut the selection (Ctrl/Cmd+X)",
    "paste": "Paste - then click where it goes (Ctrl/Cmd+V)",
}
# tool -> (cell kind, flip flag).  For pads and orbs the flag means "invisible".
_WHERE = {"tl": "ceiling, low on the left", "tr": "ceiling, low on the right",
          "bl": "floor, going down", "br": "floor, going up"}
for _k in list(PAD_FX) + list(ORB_FX):
    _h = TOOL_HELP.get(_k, _k)
    _l = _h[0].lower() + _h[1:]
    TOOL_HELP["i" + _k] = "Invisible: " + _l
    TOOL_HELP["c" + _k] = "Click " + _l + " - only if you click on it"
    TOOL_HELP["ic" + _k] = "Invisible click " + _l
    if _k in PAD_FX:
        TOOL_HELP[_k + "_u"] = "Upside-down " + _l + " (for when gravity is flipped)"
        TOOL_HELP["c" + _k + "_u"] = "Upside-down click " + _l + " - only if you click"
for _d in _DIRS:
    TOOL_HELP["ramp_" + _d] = "45-degree slope (1 block) - " + _WHERE[_d]
    TOOL_HELP["gramp_" + _d] = "Gentle slope 1/2 (2 wide, 1 tall) - " + _WHERE[_d]
    TOOL_HELP["sramp_" + _d] = "Steep slope 2 (1 wide, 2 tall) - " + _WHERE[_d]
for _m in MODE_ORDER:
    TOOL_HELP.setdefault("portal:" + _m, "%s portal" % _m.capitalize())
for _v in SPEED_VALUES:
    TOOL_HELP.setdefault("speed:%g" % _v, "Speed portal - %gx speed" % _v)
TOOL_HELP.setdefault("grav_d", "Gravity portal - gravity pulls down")
TOOL_HELP.setdefault("grav_u", "Gravity portal - gravity pulls up")
for _k in [k for k in TOOL_HELP if k.startswith(("portal:", "speed:", "grav_", "dual_"))]:
    TOOL_HELP[_k] += "  (shown where you click - click again to move it; the whole column works)"
TOOL_CELL = {
    "block": ("block", False), "spike": ("spike", False), "spike_d": ("spike", True),
    "spike_l": ("spike_l", False), "spike_r": ("spike_r", False),
    "coin": ("coin", False),
    "dual_on": ("dual_on", False), "dual_off": ("dual_off", False),
    "checkpoint": ("checkpoint", False),
}
for _k in PADS + ORBS:                  # every pad and orb, and an invisible version
    TOOL_CELL[_k] = (_k, False)
    TOOL_CELL["i" + _k] = (_k, True)
for _k in RAMPS:
    TOOL_CELL[_k] = (_k, False)
CELL_TOOLS = tuple(TOOL_CELL)
GHOST_BASE = {"i" + k: k for k in PADS + ORBS}     # invisible tool -> the visible one
PORTAL_MIN_COL = 4
TRIG_COLOR = {"move": (110, 255, 160), "reveal": (255, 150, 255), "light": (255, 235, 120),
              "particle": (255, 170, 90), "pulse": (255, 110, 170), "rotate": (120, 200, 255),
              "count": (200, 255, 120), "camera": (180, 220, 255), "scale": (255, 200, 120),
              "follow": (150, 255, 220), "shake": (255, 140, 110), "objsetup": (255, 230, 90)}
TRIG_TITLE = {"move": "Move trigger", "reveal": "Reveal trigger", "light": "Light trigger",
              "particle": "Particle trigger", "pulse": "Pulse trigger",
              "rotate": "Rotate trigger", "count": "Count trigger",
              "camera": "Camera trigger", "scale": "Grow / shrink trigger",
              "follow": "Lock to player trigger", "shake": "Shake trigger",
              "objsetup": "Object setup"}

TOP_BUTTONS = {            # name -> rect (top bar)
    "back": pygame.Rect(6, 5, 54, 30),
    "save": pygame.Rect(64, 5, 56, 30),
    "name": pygame.Rect(124, 5, 136, 30),
    "desc": pygame.Rect(264, 5, 50, 30),
    "start": pygame.Rect(318, 5, 124, 30),
    "music": pygame.Rect(446, 5, 66, 30),
    "group": pygame.Rect(516, 5, 84, 30),
    "layer": pygame.Rect(604, 5, 76, 30),
    "play": pygame.Rect(684, 5, 50, 30),
    "here": pygame.Rect(738, 5, 88, 30),
    "invis": pygame.Rect(830, 5, 78, 30),
}
SIDE_BUTTONS = {
    "select": pygame.Rect(778, FLOOR + 31, 58, 28),
    "erase": pygame.Rect(838, FLOOR + 31, 56, 28),
    "delete": pygame.Rect(896, FLOOR + 31, 58, 28),
    "copy": pygame.Rect(778, FLOOR + 62, 58, 28),
    "cut": pygame.Rect(838, FLOOR + 62, 56, 28),
    "paste": pygame.Rect(896, FLOOR + 62, 58, 28),
}


def swatch_x0(layer):
    """Background mode: swatches start at the left.  Main layer (OBJECTS tab): after TEXT."""
    return 8


def swatch_rect(i, layer="bg"):
    return pygame.Rect(swatch_x0(layer) + i * 42, FLOOR + 62, 38, 28)


def color_edit_rect(layer):
    return pygame.Rect(swatch_x0(layer) + COLOR_SLOTS * 42 + 4, FLOOR + 62, 92, 28)


DECO_LAYERS = ("bg", "fg")       # the editor's decoration layers (never collide)
THEME_BUTTON = pygame.Rect(color_edit_rect("bg").right + 8, FLOOR + 62, 168, 28)


def slot_color(palette, color, acc):
    """The real colour of colour slot `color` (0 = the game mode's accent)."""
    if color and 0 < color < COLOR_SLOTS:
        return tuple(palette[color - 1])
    return tuple(acc)


def bg_fill(acc, color, palette=DEFAULT_PALETTE):
    """Colour a background-layer object is drawn in."""
    if color and 0 < color < COLOR_SLOTS:
        return tuple(int(v * 0.62 + 12) for v in palette[color - 1])
    return tuple(int(a * 0.35 + 10) for a in acc)


def pal_rect(i, row, n=8):
    """Tool button i in a palette row of n tools (rows with more than 8 get narrower)."""
    step = min(96, 768 // max(1, n))
    return pygame.Rect(8 + i * step, FLOOR + 31 + row * 31, step - 4, 28)


def etab_rect(i, n=6):
    """Palette tab i of n (more tabs get narrower)."""
    step = min(112, 752 // max(1, n))
    return pygame.Rect(8 + i * step, FLOOR + 5, step - 4, 22)


BOX_FIELDS = [("box_w", "Box width (0 = the whole column)", "int", (0, 60, 1)),
              ("box_h", "Box height (blocks, from here up)", "int", (1, EDIT_ROWS, 1)),
              ("fire_id", "Run by count ID (0 = when passed)", "int", (0, GROUP_MAX, 1))]


def trigger_fields(cfg):
    """The editable fields of a trigger: (key, label, kind, extra)."""
    if cfg["type"] == "objsetup":              # (a pad / orb setup: no box)
        return _trigger_fields(cfg)
    return _trigger_fields(cfg) + BOX_FIELDS


OBJ_SETUP_DEFAULT = {"multi": False, "particles": "normal", "pcolor": 0, "pcount": 14,
                     "psize": 0, "angle": 0}
DASH_ANGLE_MAX = 75         # a dash orb turned further than this still dashes at 75 degrees


def clean_objsetup(j):
    """A pad / orb's setup (from a file or the editor): infinite uses, particles."""
    out = dict(OBJ_SETUP_DEFAULT)
    if not isinstance(j, dict):
        return out
    out["multi"] = bool(j.get("multi"))
    if j.get("particles") in ("none", "custom"):
        out["particles"] = j["particles"]
    for k, lo, hi in (("pcolor", 0, COLOR_SLOTS - 1), ("pcount", 1, 80), ("psize", 0, 14),
                      ("angle", -180, 180)):
        try:
            out[k] = max(lo, min(hi, int(float(j.get(k, out[k])))))
        except (TypeError, ValueError):
            pass
    return out


def _trigger_fields(cfg):
    t = cfg["type"]
    if t == "move":
        return [("group", "Group", "int", (1, GROUP_MAX, 1)),
                ("dx", "Move X (blocks, + = right)", "float", (-200, 200, 0.5)),
                ("dy", "Move Y (blocks, + = up)", "float", (-20, 20, 0.5)),
                ("time", "Time (seconds)", "float", (0, 10, 0.1)),
                ("ease", "Easing", "choice", [(True, "Smooth"), (False, "Linear")])]
    if t == "reveal":
        return [("group", "Group", "int", (1, GROUP_MAX, 1)),
                ("show", "Action", "choice", [(True, "Reveal (appear)"),
                                              (False, "Hide (disappear)")])]
    if t == "particle":
        return [("color", "Colour (0 = mode colour, 1-10 = palette)", "int",
                 (0, COLOR_SLOTS - 1, 1)),
                ("count", "How many particles", "int", (1, 200, 5)),
                ("spread", "Spread (blocks)", "float", (0.5, 10, 0.5)),
                ("time", "Time (0 = one burst)", "float", (0, 10, 0.1)),
                ("size", "Particle size", "int", (2, 14, 1)),
                ("gravity", "Gravity (- = float up)", "float", (-1, 1, 0.05)),
                ("at", "Comes from", "choice", [("trigger", "This trigger"),
                                                ("player", "The player")])]
    if t == "pulse":
        return [("target", "Pulses", "choice", [("screen", "The whole screen"),
                                                ("group", "A group")]),
                ("group", "Group (when pulsing a group)", "int", (1, GROUP_MAX, 1)),
                ("color", "Colour (palette 1-10)", "int", (1, COLOR_SLOTS - 1, 1)),
                ("fade_in", "Fade in (seconds)", "float", (0, 10, 0.05)),
                ("hold", "Hold (seconds)", "float", (0, 10, 0.05)),
                ("fade_out", "Fade out (seconds)", "float", (0, 10, 0.05)),
                ("strength", "Strength", "float", (0.05, 1, 0.05))]
    if t == "rotate":
        return [("group", "Group", "int", (1, GROUP_MAX, 1)),
                ("degrees", "Degrees (+ = anticlockwise)", "float", (-3600, 3600, 15)),
                ("center", "Around group (0 = its own middle)", "int", (0, GROUP_MAX, 1)),
                ("time", "Time (seconds)", "float", (0, 10, 0.1)),
                ("ease", "Easing", "choice", [(True, "Smooth"), (False, "Linear")])]
    if t == "scale":
        return [("group", "Group", "int", (1, GROUP_MAX, 1)),
                ("size", "Size (1 = normal, 2 = double, 0.5 = half)", "float", (0.1, 5, 0.1)),
                ("time", "Time (seconds)", "float", (0, 10, 0.1)),
                ("ease", "Easing", "choice", [(True, "Smooth"), (False, "Linear")])]
    if t == "camera":
        return [("zoom", "Zoom (1 = normal, 2 = closer, 0.5 = further)", "float",
                 (0.1, 2.0, 0.1)),
                ("dx", "Shift view X (blocks, + = ahead)", "float", (-40, 40, 0.5)),
                ("dy", "Shift view Y (blocks, + = up)", "float", (-40, 40, 0.5)),
                ("rotate", "Rotate (degrees, + = anticlockwise)", "float", (-180, 180, 5)),
                ("time", "Time (seconds)", "float", (0, 10, 0.1)),
                ("ease", "Easing", "choice", [(True, "Smooth"), (False, "Linear")])]
    if t == "follow":
        return [("group", "Group", "int", (1, GROUP_MAX, 1)),
                ("axis", "Follows you", "choice", [("both", "Left/right and up/down"),
                                                   ("x", "Only left/right"),
                                                   ("y", "Only up/down")]),
                ("time", "Time (seconds, 0 = until you die)", "float", (0, 60, 0.5))]
    if t == "shake":
        return [("target", "Shakes", "choice", [("camera", "The camera (the level)"),
                                                ("screen", "The whole screen"),
                                                ("group", "A group")]),
                ("group", "Group (when shaking a group)", "int", (1, GROUP_MAX, 1)),
                ("strength", "Strength (pixels)", "float", (1, 40, 1)),
                ("time", "Time (seconds)", "float", (0.05, 10, 0.1))]
    if t == "objsetup":
        return [("multi", "Uses (orbs)", "choice", [(False, "Once per attempt"),
                                                    (True, "Every time (infinite)")]),
                ("particles", "Particles", "choice", [("normal", "Normal"), ("none", "None"),
                                                      ("custom", "Custom")]),
                ("pcolor", "Custom colour (0 = its own)", "int",
                 (0, COLOR_SLOTS - 1, 1)),
                ("pcount", "Custom amount", "int", (1, 80, 1)),
                ("psize", "Custom size (0 = normal)", "int", (0, 14, 1)),
                ("angle", "Rotation (degrees, + = anticlockwise)", "int", (-180, 180, 15))]
    if t == "count":
        return [("item", "Counter (item id)", "int", (1, COUNTER_MAX, 1)),
                ("counts", "Counts", "choice", [("passing", "Passing this trigger"),
                                                ("pass_click", "Clicking as you pass"),
                                                ("clicks", "Every click after it")]),
                ("limit", "Click limit (0 = no limit)", "int", (0, 999, 1)),   # (both
                #                                                    click modes)
                ("add", "Add each time (- takes away)", "int", (-100, 100, 1)),
                ("target", "When it reaches", "int", (-999, 999, 1)),
                ("then", "Then", "choice", [("reveal", "Reveal the group"),
                                            ("hide", "Hide the group"),
                                            ("run", "Run triggers w/ ID")]),
                ("group", "Group / trigger ID", "int", (1, GROUP_MAX, 1))]
    return [("effect", "Effect", "choice", [(e, LIGHT_NAMES[e]) for e in LIGHT_EFFECTS]),
            ("radius", "Circle radius (blocks)", "float", (1, 12, 0.5)),
            ("time", "Time (seconds)", "float", (0, 10, 0.1))]


def orb_mark(s, kind, cx, cy, colr, k=1.0):
    """The symbol in the middle of an orb (what it does)."""
    fx = ORB_FX[orb_base(kind)][0]
    if fx in ("dash", "gdash"):                         # straight ahead
        pygame.draw.lines(s, (20, 20, 30), False, [(cx - 4 * k, cy - 6 * k), (cx + 3 * k, cy),
                                                   (cx - 4 * k, cy + 6 * k)], 3)
    elif fx == "grav":                                  # up and down arrows
        for d in (-1, 1):
            pygame.draw.polygon(s, colr, [(cx - 4 * k, cy + 2 * d * k), (cx + 4 * k, cy + 2 * d * k),
                                          (cx, cy + 7 * d * k)])
    elif fx == "spider":                                # a diamond
        pygame.draw.polygon(s, colr, [(cx, cy - 6 * k), (cx + 5 * k, cy), (cx, cy + 6 * k),
                                      (cx - 5 * k, cy)], 2)
    elif fx == "flip":                                  # a two-way arrow: just a flip
        pygame.draw.line(s, colr, (cx, cy - 4 * k), (cx, cy + 4 * k), max(1, int(2 * k)))
        for d in (-1, 1):
            pygame.draw.polygon(s, colr, [(cx - 4 * k, cy + 3 * d * k), (cx + 4 * k, cy + 3 * d * k),
                                          (cx, cy + 7 * d * k)])
    else:                                               # the bounce direction
        d = 1 if fx == "down" else -1
        pygame.draw.polygon(s, colr, [(cx - 5 * k, cy - 3 * d * k), (cx + 5 * k, cy - 3 * d * k),
                                      (cx, cy + 4 * d * k)])


def pad_mark(s, kind, cx, cy, k=1.0):
    """Gravity and spider pads get a small symbol over them."""
    fx = PAD_FX[kind][0]
    if fx == "grav":
        for d in (-1, 1):
            pygame.draw.polygon(s, (255, 255, 255), [(cx - 4 * k, cy + 2 * d * k),
                                                     (cx + 4 * k, cy + 2 * d * k),
                                                     (cx, cy + 6 * d * k)])
    elif fx == "spider":
        pygame.draw.polygon(s, (255, 255, 255), [(cx, cy - 5 * k), (cx + 4 * k, cy),
                                                 (cx, cy + 5 * k), (cx - 4 * k, cy)], 1)


class Editor:
    def __init__(self, game, data, named):
        self.game = game
        self.data = data
        self.named = named
        self.cam = 0.0
        self.camy = 0.0              # vertical scroll in pixels (0 = the floor is in view)
        self.tool = "block"
        self.layer = "main"          # "main", "bg" (background) or "fg" (foreground)
        self.tab = {"main": 0, "bg": 0, "fg": 0}
        self.group = 0               # group given to newly placed objects (0 = none)
        self.bg_color = 0            # colour for new background blocks (0 = automatic)
        self.obj_color = 0           # colour for new main-layer blocks / spikes / ramps
        self.invis = False           # INVIS: new main-layer objects are invisible in play
        self.cedit = None            # colour slot being edited: {"slot", "rgb", "sel"}
        self.undo, self.redo = [], []
        self.drag = None
        self.last_cell = None
        self.dirty = False
        self.toast, self.toast_t = "", 0
        self.leave_armed = 0
        self.modal = None            # None | save | rename | desc | text | group | music | props
        self.modal_text = ""
        self.modal_size, self.modal_front = 1.0, False   # text box: size, in front
        self.modal_cell = None
        self.form = None             # trigger settings being edited
        self.sel = None              # selection (c0, r0, c1, r1), inclusive
        self.sel_anchor = None
        self.clip = None             # copied objects
        self.pasting = False
        self.preview = False         # music preview playing
        self.songs = []              # song picker: files in the songs folder
        self.song_sel = 0
        self.song_scroll = 0
        self.song_scan = 0
        self.song_online = False     # showing the songs in the GitHub repo
        self.song_dl = None          # song being downloaded
        self.song_dl_done = None     # set by the download thread when it finishes

    # ---- helpers -----------------------------------------------------------
    def say(self, msg):
        self.toast, self.toast_t = msg, 150

    def sections(self):
        return [(self.data.start_mode, 0)] + [(m, c) for c, m in sorted(self.data.portals.items())]

    def tabs(self):
        return TAB_DEFS[self.layer]

    def cur_tab(self):
        return self.tabs()[self.tab[self.layer]][1]

    def layer_cells(self):
        return self.data.cells if self.layer == "main" else self.deco()

    def deco(self, layer=None):
        """The decoration layer being edited (background or foreground) - or `layer`."""
        return self.data.fg if (layer or self.layer) == "fg" else self.data.bg

    def push_undo(self):
        self.undo.append(self.data.snapshot())
        if len(self.undo) > 100:
            self.undo.pop(0)
        self.redo.clear()

    def do_undo(self):
        if self.undo:
            self.redo.append(self.data.snapshot())
            self.data.restore(self.undo.pop())
            self.dirty = True

    def do_redo(self):
        if self.redo:
            self.undo.append(self.data.snapshot())
            self.data.restore(self.redo.pop())
            self.dirty = True

    def cell_at(self, x, y):
        col = int((x + self.cam) // B)
        row = int((FLOOR - 1 - y + self.camy) // B)
        return col, row

    def row_y(self, row):
        """Screen y of the top of a row (with the vertical scroll)."""
        return FLOOR - (row + 1) * B + self.camy

    def clamp_cam(self):
        self.cam = max(0.0, min(self.cam, MAX_COLS * B))
        self.camy = max(0.0, min(self.camy, float((EDIT_ROWS - ROWS) * B)))

    def set_tool(self, tool):
        if tool == "setup" and self.sel:         # a selection: set up all its pads / orbs
            self.setup_selection()
            return
        self.tool = tool
        self.pasting = False

    def setup_cells(self):
        """The pads and orbs in the selection."""
        return [(c, r) for kind, c, r, v in self.selected()
                if kind == "cell" and (v[0] in PADS or v[0] in ORBS)]

    def turn_objects(self, deg):
        """, / . : turn the selected pads and orbs (or the one under the mouse) by 15
        degrees - anticlockwise / clockwise.  Dash orbs dash the way they point."""
        d = self.data
        if self.sel:
            cells = self.setup_cells()
        else:
            mx, my = pygame.mouse.get_pos()
            k = self.covering(d.cells, *self.cell_at(mx, my)) if CEIL <= my < FLOOR else None
            cells = [k] if k and (d.cells[k][0] in PADS or d.cells[k][0] in ORBS) else []
        if not cells:
            self.say("Point at a pad or orb (or select some) and press , or . to turn it")
            return
        self.push_undo()
        for k in cells:
            o = dict(d.obj_opts.get(k) or OBJ_SETUP_DEFAULT)
            a = (o.get("angle", 0) + deg + 180) % 360 - 180
            o["angle"] = a
            o = clean_objsetup(o)
            if o == OBJ_SETUP_DEFAULT:
                d.obj_opts.pop(k, None)
            else:
                d.obj_opts[k] = o
        self.dirty = True
        self.say("Turned to %d degrees" % d.obj_opts.get(cells[0], OBJ_SETUP_DEFAULT)["angle"]
                 if len(cells) == 1 else "Turned %d pads / orbs" % len(cells))

    def setup_selection(self):
        cells = self.setup_cells()
        if cells:
            self.open_setup(cells)
        else:
            self.say("There are no pads or orbs in the selection")

    def open_setup(self, cells):
        """The object setup panel for one pad / orb, or for every one in a selection."""
        cfg = dict(self.data.obj_opts.get(cells[0]) or OBJ_SETUP_DEFAULT)
        cfg["type"] = "objsetup"
        self.form = {"cell": None, "cells": list(cells), "cfg": cfg, "sel": 0, "typing": ""}
        self.modal = "props"
        self.drag = None

    def set_layer(self, layer):
        self.layer = layer
        self.sel = None
        self.pasting = False
        tools = [t for row in self.cur_tab() for t, _ in row]
        if self.tool not in ("select", "erase") and self.tool not in tools:
            self.tool = tools[0]
        self.say({"bg": "Editing the BACKGROUND layer (decoration behind everything)",
                  "fg": "Editing the FOREGROUND layer (decoration in front of the player)"}
                 .get(layer, "Editing the main layer"))

    def next_layer(self):
        """The layer button / B: main -> background -> foreground -> main."""
        self.set_layer({"main": "bg", "bg": "fg"}.get(self.layer, "main"))

    # ---- editing -----------------------------------------------------------
    def place(self, col, row, first):
        d, tool = self.data, self.tool
        if col < 0 or col >= MAX_COLS or not (0 <= row < EDIT_ROWS):
            return
        if tool == "erase":
            self.erase(col, row, first)
        elif tool == "setup":                    # set up a pad / orb (infinite, particles)
            if first and self.layer == "main":
                k = self.covering(d.cells, col, row)
                if k and (d.cells[k][0] in PADS or d.cells[k][0] in ORBS):
                    self.open_setup([k])
                else:
                    self.say("SETUP works on pads and orbs - click one (or select some "
                             "and press O)")
        elif tool == "dmark":                    # D block: marks the object it's put on
            if self.layer != "main":
                return
            k = self.covering(d.cells, col, row)
            if k:
                d.dmarks.add(k)             # (only blocks / slopes use it: spikes still kill)
            elif first:
                self.say("Put the D block on an object - on a block or slope the wave "
                         "slides along it")
        elif tool in CELL_TOOLS:
            if col < SAFE_COLS:
                return
            kind, flip = TOOL_CELL[tool]
            if kind == "checkpoint" and self.layer == "main" and col not in d.portals:
                if first:
                    self.say("Checkpoints go in a mode portal's column - they set where "
                             "practice mode puts you there")
                return
            if self.layer in DECO_LAYERS:
                self.deco()[(col, row)] = (kind, flip, self.group, self.bg_color)
            else:
                kind, flip, colr = self.placed(kind, flip)
                old = self.data.cells.get((col, row))
                if (kind == "coin" and not (old and old[0] == "coin")
                        and self.data.coin_count() >= MAX_COINS):
                    if first:
                        self.say("A level can have at most %d coins" % MAX_COINS)
                    return
                self.data.cells[(col, row)] = (kind, flip, self.group, colr)
                if kind in DUAL_PORTALS:
                    d.portal_rows["dual:%d" % col] = row    # (drawn where you put it)
        elif not first:
            return
        elif tool == "text":
            old = d.texts.get((col, row))
            self.open_modal("text", old[0] if old else "", (col, row))
            _, _, self.modal_size, self.modal_front = text_parts(old) if old else \
                ("", 0, 1.0, self.layer == "fg")     # (foreground layer: in front)
        elif tool.startswith("trig:") or tool.startswith("light:"):
            if (col, row) not in d.triggers:
                d.triggers[(col, row)] = default_trigger(tool, self.group)
            self.open_props((col, row))
        elif tool in ("grav_d", "grav_u"):
            if col >= SAFE_COLS:
                d.gravs[col] = (tool == "grav_u")
                d.portal_rows["grav:%d" % col] = row      # (drawn where you put it)
        elif tool == "finish":
            if col >= SAFE_COLS:
                d.finish = col
        elif tool == "start":                    # where the player begins
            d.start_pos = (col, row)
            self.say("The player starts here (col %d, row %d)" % (col, row + 1))
        elif tool.startswith("speed:"):
            if col >= SAFE_COLS:
                d.speeds[col] = float(tool.split(":")[1])
                d.portal_rows["speed:%d" % col] = row
        elif tool.startswith("portal:"):
            if col >= PORTAL_MIN_COL:
                d.portals[col] = tool.split(":")[1]
                d.portal_rows["mode:%d" % col] = row

    def placed(self, kind, flip):
        """(kind, flip, colour) for a main-layer object about to be placed: the chosen
        colour, and invisible while INVIS is on."""
        colr = self.obj_color if kind in COLORABLE else 0
        if self.invis:
            if kind in COLORABLE:
                colr += INVISIBLE
            elif kind in PADS + ORBS:
                flip = True
        return kind, flip, colr

    def toggle_invis(self):
        """INVIS (or I): with a selection, hide / show the selected blocks, spikes, slopes,
        pads and orbs in play; otherwise switch invisible placing on / off."""
        items = [it for it in self.selected() if it[0] == "cell"
                 and (it[3][0] in COLORABLE or it[3][0] in PADS + ORBS)] \
            if self.sel and self.layer == "main" else []
        if not items:
            self.invis = not self.invis
            self.say("INVIS on: what you place now is invisible while playing" if self.invis
                     else "INVIS off: objects you place can be seen")
            return

        def hidden(v):
            return v[3] >= INVISIBLE if v[0] in COLORABLE else v[1]
        hide = not all(hidden(v) for _, _, _, v in items)
        self.push_undo()
        for _, c, r, v in items:
            kind, flip, grp, colr = v
            if kind in COLORABLE:
                colr = colr % INVISIBLE + (INVISIBLE if hide else 0)
            else:
                flip = hide
            self.data.cells[(c, r)] = (kind, flip, grp, colr)
        self.invis = hide
        self.dirty = True
        self.say("%d objects made %s" % (len(items), "invisible" if hide else "visible"))

    @staticmethod
    def covering(cells, col, row):
        """The cell key of an object covering (col, row) - big slopes span 2 cells."""
        if (col, row) in cells:
            return (col, row)
        for c, r in ((col - 1, row), (col, row - 1)):
            v = cells.get((c, r))
            if v and v[0] in RAMPS:
                w, h = ramp_size(v[0])
                if col < c + w and row < r + h:
                    return (c, r)
        return None

    def erase(self, col, row, first):
        d = self.data
        if self.tool == "dmark" and self.layer == "main":   # right click: just the D block
            d.dmarks.discard(self.covering(d.cells, col, row))
            return
        if self.layer in DECO_LAYERS:
            k = self.covering(self.deco(), col, row)
            if k:
                self.deco().pop(k, None)
            elif self.layer == "fg" and text_parts(d.texts.get((col, row), ("", 0)))[3]:
                del d.texts[(col, row)]             # (text in front of the player)
            return
        if (col, row) in d.triggers:
            del d.triggers[(col, row)]
        elif (col, row) in d.texts:
            del d.texts[(col, row)]
        elif self.covering(d.cells, col, row):
            k = self.covering(d.cells, col, row)
            del d.cells[k]
            d.dmarks.discard(k)                   # (its D block goes with it)
            d.obj_opts.pop(k, None)               # (and its setup)
        elif first:                       # column objects only on the first click
            if col in d.portals:
                del d.portals[col]
            elif col in d.gravs:
                del d.gravs[col]
            elif col in d.speeds:
                del d.speeds[col]
            elif d.finish == col:
                d.finish = None
            elif d.start_pos and d.start_pos[0] == col:
                d.start_pos = None               # (back to the usual start)

    def apply_mouse(self, x, y, button, first):
        col, row = self.cell_at(x, y)
        if (col, row) == self.last_cell and not first:
            return
        self.last_cell = (col, row)
        if button == "paint":
            self.place(col, row, first)
        else:
            self.erase(col, row, first)

    def end_stroke(self):
        if self.drag in ("paint", "erase"):
            if self.undo and self.undo[-1] == self.data.snapshot():
                self.undo.pop()
            else:
                self.dirty = True
        self.drag = None
        self.last_cell = None

    # ---- selection, copy & paste -------------------------------------------
    def sel_rect(self):
        if not self.sel:
            return None
        c0, r0, c1, r1 = self.sel
        return min(c0, c1), min(r0, r1), max(c0, c1), max(r0, r1)

    def in_sel(self, c, r):
        c0, r0, c1, r1 = self.sel_rect()
        return c0 <= c <= c1 and r0 <= r <= r1

    def selected(self):
        """Everything in the selection on the current layer, as clipboard items
        (kind, col, row, value)."""
        if not self.sel:
            return []
        d = self.data
        c0, r0, c1, r1 = self.sel_rect()
        out = []
        if self.layer in DECO_LAYERS:
            out += [(self.layer, c, r, v) for (c, r), v in self.deco().items()
                    if self.in_sel(c, r)]
            if self.layer == "fg":                  # text in front of the player
                out += [("text", c, r, v) for (c, r), v in d.texts.items()
                        if self.in_sel(c, r) and text_parts(v)[3]]
            return out
        out += [("cell", c, r, v) for (c, r), v in d.cells.items() if self.in_sel(c, r)]
        out += [("dmark", c, r, True) for (c, r) in d.dmarks if self.in_sel(c, r)]
        out += [("opts", c, r, dict(v)) for (c, r), v in d.obj_opts.items()
                if self.in_sel(c, r)]
        out += [("text", c, r, v) for (c, r), v in d.texts.items() if self.in_sel(c, r)]
        out += [("trig", c, r, dict(v)) for (c, r), v in d.triggers.items()
                if self.in_sel(c, r)]
        whole = r0 == 0 and r1 >= ROWS - 1      # column objects need the full height
        if whole:
            out += [("grav", c, 0, v) for c, v in d.gravs.items() if c0 <= c <= c1]
            out += [("speed", c, 0, v) for c, v in d.speeds.items() if c0 <= c <= c1]
            out += [("portal", c, 0, v) for c, v in d.portals.items() if c0 <= c <= c1]
        return out

    def remove_items(self, items):
        d = self.data
        for kind, c, r, _ in items:
            if kind in DECO_LAYERS:
                self.deco(kind).pop((c, r), None)
            elif kind == "cell":
                d.cells.pop((c, r), None)
            elif kind == "dmark":
                d.dmarks.discard((c, r))
            elif kind == "opts":
                d.obj_opts.pop((c, r), None)
            elif kind == "text":
                d.texts.pop((c, r), None)
            elif kind == "trig":
                d.triggers.pop((c, r), None)
            elif kind == "grav":
                d.gravs.pop(c, None)
            elif kind == "speed":
                d.speeds.pop(c, None)
            elif kind == "portal":
                d.portals.pop(c, None)

    def copy_sel(self, cut=False):
        items = self.selected()
        if not items:
            self.say("Nothing selected - use SELECT (V) and drag over some objects")
            return
        c0, r0, c1, r1 = self.sel_rect()
        self.clip = {"w": c1 - c0 + 1, "h": r1 - r0 + 1,
                     "items": [(k, c - c0, r - r0, copy.deepcopy(v)) for k, c, r, v in items]}
        if cut:
            self.push_undo()
            self.remove_items(items)
            self.dirty = True
            self.say("Cut %d objects - Ctrl+V to paste" % len(items))
        else:
            self.say("Copied %d objects - Ctrl+V to paste" % len(items))

    def start_paste(self):
        if not self.clip:
            self.say("The clipboard is empty - select an area and press Ctrl+C first")
            return
        self.tool = "select"
        self.pasting = True
        self.say("Click to paste (the bottom-left corner goes where you click)   ESC cancels")

    def paste_at(self, col, row):
        d = self.data
        self.push_undo()
        n = skipped = 0
        for kind, dc, dr, v in self.clip["items"]:
            c, r = col + dc, row + dr
            if not (0 <= r < EDIT_ROWS and 0 <= c < MAX_COLS):
                continue
            v = copy.deepcopy(v)
            if kind in ("cell",) + DECO_LAYERS:
                if c < SAFE_COLS:
                    continue
                old = d.cells.get((c, r))
                if (kind == "cell" and v[0] == "coin" and not (old and old[0] == "coin")
                        and d.coin_count() >= MAX_COINS):
                    skipped += 1                    # (a level has at most MAX_COINS coins)
                    continue
                (d.cells if kind == "cell" else self.deco(kind))[(c, r)] = v
            elif kind == "dmark":
                d.dmarks.add((c, r))
            elif kind == "opts":
                d.obj_opts[(c, r)] = dict(v)
            elif kind == "text":
                d.texts[(c, r)] = v
            elif kind == "trig":
                d.triggers[(c, r)] = v
            elif kind == "grav" and c >= SAFE_COLS:
                d.gravs[c] = v
            elif kind == "speed" and c >= SAFE_COLS:
                d.speeds[c] = v
            elif kind == "portal" and c >= PORTAL_MIN_COL:
                d.portals[c] = v
            else:
                continue
            n += 1
        self.sel = (col, row, col + self.clip["w"] - 1,
                    min(EDIT_ROWS - 1, row + self.clip["h"] - 1))
        self.pasting = False
        self.dirty = True
        self.say("Pasted %d objects" % n + (
            "  (%d coins left out - a level can have at most %d)" % (skipped, MAX_COINS)
            if skipped else ""))

    def zone_at_sel(self):
        """The background area exactly covering the selection, or None."""
        c0, r0, c1, r1 = self.sel_rect()
        return next((z for z in self.data.zones if z[:4] == [c0, r0, c1, r1]), None)

    def cycle_zone(self, step):
        """THEME with a selection (background layer): give that area its own background -
        step through the themes; past the last one the area is removed."""
        c0, r0, c1, r1 = self.sel_rect()
        r0, r1 = max(0, r0), min(EDIT_ROWS - 1, r1)
        z = self.zone_at_sel()
        keys = [k for k, _ in THEMES] + [None]          # None = no area here
        cur = z[4] if z else None
        new = keys[(keys.index(cur) + step) % len(keys)]
        self.push_undo()
        if z:
            self.data.zones.remove(z)
        if new is not None:
            if len(self.data.zones) >= ZONES_MAX:
                self.say("A level can have at most %d background areas" % ZONES_MAX)
                return
            self.data.zones.append([c0, r0, c1, r1, new])
            self.say("Background area (%d x %d blocks): %s" % (c1 - c0 + 1, r1 - r0 + 1,
                                                               dict(THEMES)[new]))
        else:
            self.say("Background area removed")
        self.dirty = True

    def delete_sel(self):
        items = self.selected()
        if self.layer == "bg" and self.sel:            # background areas inside it go too
            c0, r0, c1, r1 = self.sel_rect()
            inside = [z for z in self.data.zones
                      if c0 <= z[0] and z[2] <= c1 and r0 <= z[1] and z[3] <= r1]
            if inside:
                self.push_undo()
                for z in inside:
                    self.data.zones.remove(z)
                self.remove_items(items)
                self.dirty = True
                self.say("Deleted %d objects and %d background area%s" % (
                    len(items), len(inside), "" if len(inside) == 1 else "s"))
                return
        if items:
            self.push_undo()
            self.remove_items(items)
            self.dirty = True
            self.say("Deleted %d objects" % len(items))
        else:
            where = {"bg": "background", "fg": "foreground"}.get(self.layer, "main")
            self.say("Nothing on the %s layer in the selection" % where)

    def delete_key(self):
        """DELETE / BACKSPACE: remove the selection, or else whatever is under the mouse."""
        if self.sel:
            self.delete_sel()
            return
        mx, my = pygame.mouse.get_pos()
        if not (CEIL <= my < FLOOR):
            self.say("Select an area (V) or point at an object, then press DELETE")
            return
        col, row = self.cell_at(mx, my)
        before = self.data.snapshot()
        self.erase(col, row, True)
        if self.data.snapshot() != before:
            self.undo.append(before)
            self.redo.clear()
            self.dirty = True
        else:
            self.say("Nothing here to delete")

    def group_sel(self):
        items = [it for it in self.selected() if it[0] in ("cell", "text") + DECO_LAYERS]
        if not items:
            self.say("Select some objects first (SELECT tool, V)")
            return
        self.push_undo()
        d, g = self.data, self.group
        for kind, c, r, v in items:
            if kind == "cell":
                d.cells[(c, r)] = (v[0], v[1], g, v[3])
            elif kind in DECO_LAYERS:
                self.deco(kind)[(c, r)] = (v[0], v[1], g, v[3])
            else:
                d.texts[(c, r)] = (v[0], g) + tuple(text_parts(v)[2:])
        self.dirty = True
        self.say("%d objects %s" % (len(items), "put in group %d" % g if g
                                     else "removed from their groups"))

    # ---- saving ------------------------------------------------------------
    def save(self):
        if not self.named and self.data.path is None:
            self.open_modal("save", self.data.name)
            return
        self.write()

    def write(self):
        d = self.data
        try:
            os.makedirs(LEVEL_DIR, exist_ok=True)
            if d.path is None:
                d.path = unique_level_path(d.name)
            with open(d.path, "w") as f:
                json.dump(d.to_json(), f)
            self.dirty = False
            self.named = True
            self.say("Saved: " + os.path.basename(d.path))
        except OSError as ex:
            self.say("Save failed: %s" % (ex.strerror or ex))

    def request_leave(self):
        if self.dirty and self.leave_armed <= 0:
            self.leave_armed = 200
            self.say("Unsaved changes!  Press BACK/ESC again to leave, or SAVE")
            return
        self.stop_preview()
        self.game.go_mylevels()

    # ---- music -------------------------------------------------------------
    def attach_music(self, path):
        path = path.strip().strip('"').strip("'")
        if path.startswith("file://"):
            path = path[7:]
        path = os.path.expanduser(path)
        if not os.path.isfile(path):
            self.say("File not found: " + os.path.basename(path))
            return False
        if os.path.splitext(path)[1].lower() not in MUSIC_EXTS:
            self.say("Songs must be " + " / ".join(MUSIC_EXTS) + " files")
            return False
        try:
            name = store_music(path)
        except OSError:
            self.say("Couldn't copy the song")
            return False
        self.push_undo()
        self.data.music = name
        self.dirty = True
        self.say("Song attached: " + os.path.basename(path))
        return True

    def toggle_preview(self):
        if self.preview:
            self.stop_preview()
            return
        path = music_path(self.data.music)
        if not path:
            self.say("No song picked - click SONGS to choose one")
            return
        sx = sorted(self.data.speeds)
        t = time_to_x([c * B + B // 2 for c in sx], [self.data.speeds[c] for c in sx],
                      self.cam + CAM_OFFSET)
        if self.game.play_music(path, t, force=True):
            self.preview = True
            self.say("Music preview from here - M to stop")

    def stop_preview(self):
        if self.preview:
            self.game.stop_music()
            self.preview = False

    # ---- modals ------------------------------------------------------------
    def open_modal(self, kind, text, cell=None):
        self.modal, self.modal_text, self.modal_cell = kind, text, cell
        self.drag = None

    def open_props(self, cell):
        self.form = {"cell": cell, "cfg": dict(self.data.triggers[cell]), "sel": 0, "typing": ""}
        self.modal = "props"
        self.drag = None

    def close_props(self, keep=True):
        f = self.form
        if keep and f and f.get("cells") is not None:          # an object setup
            self.commit_typing()
            cfg = clean_objsetup(f["cfg"])
            before = {k: self.data.obj_opts.get(k) for k in f["cells"]}
            if any(v != (cfg if cfg != OBJ_SETUP_DEFAULT else None) for v in before.values()):
                self.push_undo()
                for k in f["cells"]:
                    if cfg == OBJ_SETUP_DEFAULT:
                        self.data.obj_opts.pop(k, None)
                    else:
                        self.data.obj_opts[k] = dict(cfg)
                self.dirty = True
                if len(f["cells"]) > 1:
                    self.say("Set up %d pads / orbs" % len(f["cells"]))
            self.modal, self.form = None, None
            return
        if keep and f:
            self.commit_typing()
            if f["cfg"].get("type") == "count":       # ("show" follows "then")
                f["cfg"]["show"] = f["cfg"].get("then") != "hide"
            cfg = clean_trigger(f["cfg"])
            if cfg and cfg != self.data.triggers.get(f["cell"]):
                self.push_undo()
                self.data.triggers[f["cell"]] = cfg
                self.dirty = True
        self.modal, self.form = None, None

    def commit_typing(self):
        f = self.form
        if not f or not f["typing"]:
            return
        key, _, kind, ext = trigger_fields(f["cfg"])[f["sel"]]
        try:
            v = float(f["typing"])
            lo, hi, _ = ext
            v = max(lo, min(hi, v))
            f["cfg"][key] = int(round(v)) if kind == "int" else round(v, 2)
        except ValueError:
            pass
        f["typing"] = ""

    def adjust(self, i, d):
        f = self.form
        key, _, kind, ext = trigger_fields(f["cfg"])[i]
        if kind == "choice":
            vals = [v for v, _ in ext]
            j = vals.index(f["cfg"][key]) if f["cfg"][key] in vals else 0
            f["cfg"][key] = vals[(j + d) % len(vals)]
        else:
            lo, hi, step = ext
            v = f["cfg"][key] + d * step
            v = max(lo, min(hi, v))
            f["cfg"][key] = int(round(v)) if kind == "int" else round(v, 2)
        f["typing"] = ""

    def props_geom(self):
        n = len(trigger_fields(self.form["cfg"]))
        step = 40 if n <= 8 else 37                 # (lots of settings: a bit closer)
        box = pygame.Rect(0, 0, 640, 112 + n * step)
        box.center = (W // 2, H // 2)
        rows = []
        for i in range(n):
            r = pygame.Rect(box.x + 20, box.y + 58 + i * step, box.w - 40, step - 5)
            bh = min(28, r.h - 4)                  # (room for choices like "Every click
            rows.append((r, pygame.Rect(r.right - 256, r.y + 2, 30, bh),   # after it")
                         pygame.Rect(r.right - 34, r.y + 2, 30, bh)))
        return box, rows

    def props_delete_rect(self):
        box, _ = self.props_geom()
        return pygame.Rect(box.right - 124, box.y + 14, 104, 32)

    def delete_trigger(self):
        self.push_undo()
        if self.form.get("cells") is not None:     # object setup: back to normal
            for k in self.form["cells"]:
                self.data.obj_opts.pop(k, None)
            self.dirty = True
            self.modal, self.form = None, None
            self.say("Setup reset")
            return
        self.data.triggers.pop(self.form["cell"], None)
        self.dirty = True
        self.modal, self.form = None, None
        self.say("Trigger deleted")

    def props_event(self, e):
        f = self.form
        fields = trigger_fields(f["cfg"])
        if e.type == pygame.MOUSEBUTTONDOWN and e.button == 1:
            box, rows = self.props_geom()
            if self.props_delete_rect().collidepoint(e.pos):
                self.delete_trigger()
                return
            for i, (r, minus, plus) in enumerate(rows):
                if minus.collidepoint(e.pos):
                    self.commit_typing()
                    f["sel"] = i
                    self.adjust(i, -1)
                elif plus.collidepoint(e.pos):
                    self.commit_typing()
                    f["sel"] = i
                    self.adjust(i, 1)
                elif r.collidepoint(e.pos):
                    self.commit_typing()
                    f["sel"] = i
            if not box.collidepoint(e.pos):
                self.close_props()
            return
        if e.type != pygame.KEYDOWN:
            return
        k = e.key
        if k == pygame.K_ESCAPE:
            self.close_props(keep=False)
        elif k in (pygame.K_RETURN, pygame.K_KP_ENTER):
            if f["typing"]:
                self.commit_typing()
            else:
                self.close_props()
        elif k == pygame.K_DELETE or (k == pygame.K_BACKSPACE and not f["typing"]):
            self.delete_trigger()               # (Backspace is the Mac's delete key)
        elif k in (pygame.K_UP, pygame.K_w):
            self.commit_typing()
            f["sel"] = (f["sel"] - 1) % len(fields)
        elif k in (pygame.K_DOWN, pygame.K_s, pygame.K_TAB):
            self.commit_typing()
            f["sel"] = (f["sel"] + 1) % len(fields)
        elif k in (pygame.K_LEFT, pygame.K_a):
            self.adjust(f["sel"], -1)
        elif k in (pygame.K_RIGHT, pygame.K_d):
            self.adjust(f["sel"], 1)
        elif k == pygame.K_BACKSPACE:
            f["typing"] = f["typing"][:-1]
        elif e.unicode and e.unicode in "0123456789.-" and fields[f["sel"]][2] != "choice":
            if len(f["typing"]) < 7:
                f["typing"] += e.unicode

    # ---- song picker ---------------------------------------------------------
    SONG_ROWS = 7

    def open_songs(self):
        self.songs = list_songs()
        names = [""] + self.songs
        self.song_sel = names.index(self.data.music) if self.data.music in names else 0
        self.song_scroll = max(0, self.song_sel - self.SONG_ROWS + 1)
        self.modal = "songs"
        self.drag = None

    def rescan_songs(self):
        cur = ([""] + self.songs)[self.song_sel] if self.song_sel <= len(self.songs) else ""
        self.songs = list_songs()
        names = [""] + self.songs
        self.song_sel = names.index(cur) if cur in names else min(self.song_sel, len(self.songs))
        self.fix_song_scroll()

    def fix_song_scroll(self):
        n = len(self.songs) + 1
        if self.song_sel < self.song_scroll:
            self.song_scroll = self.song_sel
        elif self.song_sel >= self.song_scroll + self.SONG_ROWS:
            self.song_scroll = self.song_sel - self.SONG_ROWS + 1
        self.song_scroll = max(0, min(self.song_scroll, max(0, n - self.SONG_ROWS)))

    def songs_geom(self):
        box = pygame.Rect(0, 0, 680, 112 + self.SONG_ROWS * 34 + 52)
        box.center = (W // 2, H // 2)
        rows = [pygame.Rect(box.x + 20, box.y + 62 + i * 34, box.w - 40, 30)
                for i in range(self.SONG_ROWS)]
        y = rows[-1].bottom + 12
        btns = {"preview": pygame.Rect(box.x + 20, y, 120, 32),
                "folder": pygame.Rect(box.x + 148, y, 150, 32),
                "online": pygame.Rect(box.x + 306, y, 120, 32),
                "use": pygame.Rect(box.right - 250, y, 110, 32),
                "cancel": pygame.Rect(box.right - 130, y, 110, 32)}
        return box, rows, btns

    def choose_song(self, i):
        name = ([""] + self.songs)[i]
        self.stop_preview()
        self.modal = None
        if name == self.data.music:
            return
        self.push_undo()
        self.data.music = name
        self.dirty = True
        self.say(("Song: " + song_title(name)) if name else "Song removed")

    def preview_song(self, i):
        name = ([""] + self.songs)[i]
        if not name:
            self.stop_preview()
            return
        if self.game.play_music(os.path.join(MUSIC_DIR, name), 0.0, force=True):
            self.preview = True

    # ---- online songs (from the GitHub repo) -------------------------------------
    def online_song_list(self):
        o = self.game.online_songs
        return o.get("songs", []) if o["status"] == "ok" else []

    def songs_online_event(self, e):
        songs = self.online_song_list()
        n = len(songs)
        box, rows, btns = self.songs_geom()
        if e.type == pygame.MOUSEWHEEL:
            self.song_scroll = max(0, min(self.song_scroll - e.y, max(0, n - self.SONG_ROWS)))
        elif e.type == pygame.MOUSEBUTTONDOWN and e.button == 1:
            for slot, r in enumerate(rows):
                i = self.song_scroll + slot
                if i < n and r.collidepoint(e.pos):
                    if i == self.song_sel:
                        self.get_online_song(i)
                    else:
                        self.song_sel = i
                    return
            if btns["online"].collidepoint(e.pos):
                self.song_online = False
                self.song_sel = self.song_scroll = 0
            elif btns["use"].collidepoint(e.pos):
                self.get_online_song(self.song_sel)
            elif btns["cancel"].collidepoint(e.pos) or not box.collidepoint(e.pos):
                self.modal = None
        elif e.type == pygame.KEYDOWN:
            k = e.key
            if k == pygame.K_ESCAPE:
                self.song_online = False
                self.song_sel = self.song_scroll = 0
            elif n and k in (pygame.K_UP, pygame.K_w):
                self.song_sel = (self.song_sel - 1) % n
            elif n and k in (pygame.K_DOWN, pygame.K_s):
                self.song_sel = (self.song_sel + 1) % n
            elif k in (pygame.K_RETURN, pygame.K_KP_ENTER):
                self.get_online_song(self.song_sel)
            elif k == pygame.K_r:
                self.game.fetch_online_songs(force=True)
            if n:
                self.song_sel = min(self.song_sel, n - 1)
                if self.song_sel < self.song_scroll:
                    self.song_scroll = self.song_sel
                elif self.song_sel >= self.song_scroll + self.SONG_ROWS:
                    self.song_scroll = self.song_sel - self.SONG_ROWS + 1

    def get_online_song(self, i):
        songs = self.online_song_list()
        if not (0 <= i < len(songs)):
            return
        name, url = songs[i]
        if os.path.isfile(os.path.join(MUSIC_DIR, name)):
            self.show_local_song(name)
            return
        if self.song_dl:
            return
        self.song_dl = name

        def work():
            try:
                download_song(name, url)
                self.song_dl_done = name
            except Exception:
                self.song_dl_done = "!" + name
            self.song_dl = None
        run_bg(work)
        self.say("Downloading " + song_title(name) + "...")

    def show_local_song(self, name):
        """Back to your songs list with a just-downloaded song highlighted."""
        self.song_online = False
        self.songs = list_songs()
        names = [""] + self.songs
        self.song_sel = names.index(name) if name in names else 0
        self.song_scroll = 0
        self.fix_song_scroll()
        self.say("Got %s - press ENTER to use it" % song_title(name))

    def songs_event(self, e):
        if self.song_online:
            self.songs_online_event(e)
            return
        n = len(self.songs) + 1
        if e.type == pygame.MOUSEBUTTONDOWN and e.button == 1 and \
                self.songs_geom()[2]["online"].collidepoint(e.pos):
            self.song_online = True
            self.song_sel = self.song_scroll = 0
            self.game.fetch_online_songs()
            return
        if e.type == pygame.MOUSEWHEEL:
            self.song_scroll = max(0, min(self.song_scroll - e.y, max(0, n - self.SONG_ROWS)))
        elif e.type == pygame.MOUSEBUTTONDOWN and e.button == 1:
            box, rows, btns = self.songs_geom()
            for slot, r in enumerate(rows):
                i = self.song_scroll + slot
                if i < n and r.collidepoint(e.pos):
                    if i == self.song_sel:          # click a highlighted song again to use it
                        self.choose_song(i)
                    else:
                        self.song_sel = i
                    return
            if btns["preview"].collidepoint(e.pos):
                self.preview_song(self.song_sel)
            elif btns["folder"].collidepoint(e.pos):
                self.game.open_folder(MUSIC_DIR)
            elif btns["use"].collidepoint(e.pos):
                self.choose_song(self.song_sel)
            elif btns["cancel"].collidepoint(e.pos) or not box.collidepoint(e.pos):
                self.stop_preview()
                self.modal = None
        elif e.type == pygame.KEYDOWN:
            k = e.key
            if k == pygame.K_ESCAPE:
                self.stop_preview()
                self.modal = None
            elif k in (pygame.K_UP, pygame.K_w):
                self.song_sel = (self.song_sel - 1) % n
            elif k in (pygame.K_DOWN, pygame.K_s):
                self.song_sel = (self.song_sel + 1) % n
            elif k in (pygame.K_RETURN, pygame.K_KP_ENTER):
                self.choose_song(self.song_sel)
            elif k == pygame.K_SPACE:
                if self.preview:
                    self.stop_preview()
                else:
                    self.preview_song(self.song_sel)
            elif k == pygame.K_o:
                self.game.open_folder(MUSIC_DIR)
            elif k == pygame.K_r:
                self.rescan_songs()
            self.fix_song_scroll()

    def draw_songs_online(self):
        g = self.game
        s = g.screen
        self.draw_veil()
        box, rows, btns = self.songs_geom()
        pygame.draw.rect(s, (20, 24, 50), box, border_radius=12)
        pygame.draw.rect(s, (120, 200, 255), box, 3, border_radius=12)
        s.blit(g.mid.render("Online songs", True, (255, 255, 255)), (box.x + 24, box.y + 16))
        sub = g.small.render("github.com/%s - music" % REPO, True, (150, 160, 200))
        s.blit(sub, (box.right - sub.get_width() - 24, box.y + 26))
        o = g.online_songs
        songs = self.online_song_list()
        mx, my = pygame.mouse.get_pos()
        if o["status"] != "ok" or not songs:
            msg = {"loading": "Loading songs from GitHub...", "idle": "Loading songs...",
                   "error": o.get("err", "Couldn't load the online songs") + "  (R: retry)",
                   "ok": "No songs online yet"}[o["status"]]
            t = g.font.render(msg, True, (200, 200, 230))
            s.blit(t, (box.centerx - t.get_width() // 2, rows[2].y))
        for slot, r in enumerate(rows):
            i = self.song_scroll + slot
            if i >= len(songs):
                break
            name, _ = songs[i]
            on = i == self.song_sel
            pygame.draw.rect(s, (40, 46, 90) if on else (30, 30, 62) if r.collidepoint((mx, my))
                             else (16, 19, 42), r, border_radius=6)
            pygame.draw.rect(s, (120, 200, 255) if on else (60, 68, 120), r, 2, border_radius=6)
            s.blit(g.font.render(song_title(name), True, (255, 255, 255)), (r.x + 12, r.y + 7))
            have = os.path.isfile(os.path.join(MUSIC_DIR, name))
            tag = ("DOWNLOADING..." if self.song_dl == name else "DOWNLOADED" if have else "GET")
            t = g.small.render(tag, True, (90, 230, 120) if have else (120, 200, 255))
            s.blit(t, (r.right - t.get_width() - 12, r.y + 8))
        for k, label in (("online", "MY SONGS"), ("use", "DOWNLOAD"), ("cancel", "CLOSE")):
            self.draw_button(btns[k], label, active=btns[k].collidepoint((mx, my)),
                             color=(120, 200, 255))
        ht = g.tiny.render("UP/DOWN choose   ENTER download   R refresh   ESC back to my songs",
                           True, (150, 160, 200))
        s.blit(ht, (box.centerx - ht.get_width() // 2, box.bottom - 22))

    def draw_songs(self):
        g = self.game
        s = g.screen
        if self.song_online:
            self.draw_songs_online()
            return
        self.draw_veil()
        box, rows, btns = self.songs_geom()
        pygame.draw.rect(s, (20, 24, 50), box, border_radius=12)
        pygame.draw.rect(s, (255, 150, 230), box, 3, border_radius=12)
        s.blit(g.mid.render("Pick a song", True, (255, 255, 255)), (box.x + 24, box.y + 16))
        sub = g.small.render("from your songs folder", True, (150, 160, 200))
        s.blit(sub, (box.right - sub.get_width() - 24, box.y + 26))
        names = [""] + self.songs
        mx, my = pygame.mouse.get_pos()
        for slot, r in enumerate(rows):
            i = self.song_scroll + slot
            if i >= len(names):
                break
            on = i == self.song_sel
            cur = names[i] == self.data.music
            hov = r.collidepoint((mx, my))
            pygame.draw.rect(s, (48, 40, 84) if on else (30, 30, 62) if hov else (16, 19, 42),
                             r, border_radius=6)
            pygame.draw.rect(s, (255, 150, 230) if on else (60, 68, 120), r, 2, border_radius=6)
            label = song_title(names[i]) if names[i] else "(no song)"
            while g.font.size(label)[0] > r.w - 120 and len(label) > 4:
                label = label[:-4] + "..."
            s.blit(g.font.render(label, True, (255, 255, 255) if names[i] else (170, 170, 200)),
                   (r.x + 12, r.y + 7))
            if cur:
                t = g.small.render("CURRENT", True, (255, 150, 230))
                s.blit(t, (r.right - t.get_width() - 12, r.y + 8))
        if not self.songs:
            lines = ["Your songs folder is empty.",
                     "Click OPEN FOLDER, drop .mp3 / .ogg / .wav files in it, then come back."]
            for j, ln in enumerate(lines):
                t = g.small.render(ln, True, (200, 200, 230))
                s.blit(t, (box.centerx - t.get_width() // 2, rows[2].y + j * 24))
        if self.song_scroll > 0:
            pygame.draw.polygon(s, (200, 200, 230), [(box.right - 14, rows[0].y + 14),
                                                     (box.right - 6, rows[0].y + 14),
                                                     (box.right - 10, rows[0].y + 6)])
        if self.song_scroll + self.SONG_ROWS < len(names):
            yb = rows[-1].bottom
            pygame.draw.polygon(s, (200, 200, 230), [(box.right - 14, yb - 14),
                                                     (box.right - 6, yb - 14),
                                                     (box.right - 10, yb - 6)])
        labels = {"preview": "STOP" if self.preview else "PREVIEW", "folder": "OPEN FOLDER",
                  "online": "ONLINE",
                  "use": "USE SONG", "cancel": "CANCEL"}
        for k, r in btns.items():
            self.draw_button(r, labels[k], active=r.collidepoint((mx, my)) or
                             (k == "preview" and self.preview), color=(255, 150, 230))
        ht = g.tiny.render("UP/DOWN choose   SPACE preview   ENTER use   O open folder   "
                           "ESC cancel", True, (150, 160, 200))
        s.blit(ht, (box.centerx - ht.get_width() // 2, box.bottom - 22))

    def modal_event(self, e):
        if self.modal == "props":
            self.props_event(e)
            return
        if self.modal == "songs":
            self.songs_event(e)
            return
        if self.modal == "color":
            self.cedit_event(e)
            return
        if e.type != pygame.KEYDOWN:
            return
        cmd = e.mod & (pygame.KMOD_CTRL | pygame.KMOD_META)
        if e.key == pygame.K_ESCAPE:
            self.modal = None
        elif self.modal == "text" and e.key in (pygame.K_UP, pygame.K_DOWN):   # text size
            step = 0.25 if e.key == pygame.K_UP else -0.25
            self.modal_size = max(TEXT_SIZES[0], min(TEXT_SIZES[1], self.modal_size + step))
        elif self.modal == "text" and e.key == pygame.K_TAB:     # in front / behind
            self.modal_front = not self.modal_front
        elif cmd and e.key == pygame.K_v:          # paste text (e.g. a song's path)
            self.modal_text += self.game.clipboard_text()
            self.modal_text = self.modal_text[:TEXT_MAX]
        elif e.key in (pygame.K_RETURN, pygame.K_KP_ENTER):
            text = self.modal_text.strip()
            kind = self.modal
            if kind == "desc":                       # may be empty: that clears it
                self.push_undo()
                self.data.description = text
                self.modal = None
                self.dirty = True
            elif kind == "text":
                self.push_undo()
                if text:
                    self.data.texts[self.modal_cell] = (text, self.group, self.modal_size,
                                                        self.modal_front)
                else:
                    self.data.texts.pop(self.modal_cell, None)
                self.modal = None
                self.dirty = True
            elif kind == "group":
                try:
                    self.group = max(0, min(GROUP_MAX, int(text or "0")))
                except ValueError:
                    pass
                self.modal = None
            elif text:
                self.data.name = text
                self.named = True
                self.modal = None
                if kind == "save":
                    self.write()
                else:
                    self.dirty = True
        elif e.key == pygame.K_BACKSPACE:
            self.modal_text = self.modal_text[:-1]
        elif e.unicode and e.unicode.isprintable():
            if self.modal == "group" and not e.unicode.isdigit():
                return
            limit = {"desc": DESC_MAX, "text": TEXT_MAX, "group": 3}.get(
                self.modal, NAME_MAX)
            if len(self.modal_text) < limit:
                self.modal_text += e.unicode

    # ---- events ------------------------------------------------------------
    def handle(self, e):
        if self.modal:
            self.modal_event(e)
            return
        if e.type == pygame.MOUSEWHEEL:
            if pygame.key.get_mods() & pygame.KMOD_SHIFT:     # Shift + wheel: up / down
                self.camy += (e.y - e.x) * 80
            else:
                self.cam += (e.x - e.y) * 80
        elif e.type == pygame.MOUSEBUTTONDOWN and e.button in (1, 3):
            x, y = e.pos
            if y < CEIL:
                if e.button == 1:
                    self.top_click(x, y)
            elif y >= FLOOR:
                self.pal_click(x, y, e.button)
            elif e.button == 1 and self.tool == "select":
                col, row = self.cell_at(x, y)
                if self.pasting:
                    self.paste_at(col, row)
                else:
                    self.sel = (col, row, col, row)
                    self.drag = "select"
            else:
                self.push_undo()
                self.drag = "paint" if e.button == 1 else "erase"
                self.apply_mouse(x, y, self.drag, True)
        elif e.type == pygame.MOUSEMOTION and self.drag:
            x, y = e.pos
            if self.drag == "select":
                col, row = self.cell_at(x, max(CEIL, min(FLOOR - 1, y)))
                self.sel = (self.sel[0], self.sel[1], col, row)
            elif CEIL <= y < FLOOR:
                self.apply_mouse(x, y, self.drag, False)
        elif e.type == pygame.MOUSEBUTTONUP and e.button in (1, 3):
            self.end_stroke()
        elif e.type == pygame.KEYDOWN:
            self.key(e)
        self.clamp_cam()

    def key(self, e):
        mods = e.mod                       # modifier state when the key was pressed
        cmd = mods & (pygame.KMOD_CTRL | pygame.KMOD_META)
        shift = mods & pygame.KMOD_SHIFT
        k = e.key
        if k == pygame.K_ESCAPE:
            if self.pasting:
                self.pasting = False
            elif self.sel:
                self.sel = None
            else:
                self.request_leave()
        elif cmd and k == pygame.K_s:
            self.save()
        elif cmd and k == pygame.K_z:
            self.do_redo() if shift else self.do_undo()
        elif cmd and k == pygame.K_y:
            self.do_redo()
        elif cmd and k == pygame.K_c:
            self.copy_sel()
        elif cmd and k == pygame.K_x:
            self.copy_sel(cut=True)
        elif cmd and k == pygame.K_v:
            self.start_paste()
        elif cmd and k == pygame.K_d:
            self.copy_sel()
            if self.clip:
                self.start_paste()
        elif cmd and k == pygame.K_a:
            self.tool = "select"
            self.sel = (0, 0, max(self.data.last_col(), 1), max(ROWS - 1, self.data.top_row()))
        elif k in (pygame.K_DELETE, pygame.K_BACKSPACE):
            self.delete_key()
        elif k == pygame.K_i:
            self.toggle_invis()
        elif k == pygame.K_e:
            self.set_tool("erase")
        elif k == pygame.K_v:
            self.set_tool("select")
        elif k == pygame.K_g:
            self.group_sel()
        elif k == pygame.K_o:                     # set up the selected pads / orbs
            if self.sel:
                self.setup_selection()
            else:
                self.say("Select some pads / orbs first (V), or use the SETUP tool")
        elif k == pygame.K_b:
            self.next_layer()
        elif k == pygame.K_m:
            self.toggle_preview()
        elif k in (pygame.K_COMMA, pygame.K_PERIOD):    # turn pads / orbs by 15 degrees
            self.turn_objects(15 if k == pygame.K_COMMA else -15)
        elif k == pygame.K_LEFTBRACKET:
            self.group = max(0, self.group - 1)
        elif k == pygame.K_RIGHTBRACKET:
            self.group = min(GROUP_MAX, self.group + 1)
        elif k == pygame.K_TAB:
            n = len(self.tabs())
            self.tab[self.layer] = (self.tab[self.layer] + (-1 if shift else 1)) % n
        elif k == pygame.K_p or k in (pygame.K_RETURN, pygame.K_KP_ENTER):
            self.playtest(here=bool(shift))
        elif k == pygame.K_HOME:
            self.cam = self.camy = 0.0
        elif k == pygame.K_PAGEUP:
            self.camy += 5 * B
        elif k == pygame.K_PAGEDOWN:
            self.camy -= 5 * B
        elif pygame.K_1 <= k <= pygame.K_9:
            i = k - pygame.K_1
            row = self.cur_tab()[1 if shift else 0]
            if i < len(row):
                self.set_tool(row[i][0])

    def top_click(self, x, y):
        pos = (x, y)
        if TOP_BUTTONS["back"].collidepoint(pos):
            self.request_leave()
        elif TOP_BUTTONS["save"].collidepoint(pos):
            self.save()
        elif TOP_BUTTONS["name"].collidepoint(pos):
            self.open_modal("rename", self.data.name)
        elif TOP_BUTTONS["desc"].collidepoint(pos):
            self.open_modal("desc", self.data.description)
        elif TOP_BUTTONS["start"].collidepoint(pos):
            self.push_undo()
            i = MODE_ORDER.index(self.data.start_mode)
            self.data.start_mode = MODE_ORDER[(i + 1) % len(MODE_ORDER)]
            self.dirty = True
        elif TOP_BUTTONS["music"].collidepoint(pos):
            self.open_songs()
        elif TOP_BUTTONS["group"].collidepoint(pos):
            self.open_modal("group", str(self.group) if self.group else "")
        elif TOP_BUTTONS["layer"].collidepoint(pos):
            self.next_layer()
        elif TOP_BUTTONS["play"].collidepoint(pos):
            self.playtest(here=False)
        elif TOP_BUTTONS["here"].collidepoint(pos):
            self.playtest(here=True)
        elif TOP_BUTTONS["invis"].collidepoint(pos):
            self.toggle_invis()

    def swatches_shown(self):
        return self.tab[self.layer] == 0        # OBJECTS / BACKGROUND tab

    def pick_color(self, i):
        """Pick the colour for new objects - and recolour the selection."""
        if self.layer in DECO_LAYERS:
            self.bg_color = i
            items = [it for it in self.selected() if it[0] == self.layer] if self.sel else []
        else:
            self.obj_color = i
            items = ([it for it in self.selected() if it[0] == "cell" and it[3][0] in COLORABLE]
                     if self.sel else [])
        if items:
            self.push_undo()
            for kind, c, r, v in items:
                hid = INVISIBLE if (kind == "cell" and v[3] >= INVISIBLE) else 0
                (self.deco(kind) if kind in DECO_LAYERS else self.data.cells)[(c, r)] = \
                    (v[0], v[1], v[2], i + hid)          # (invisible ones stay invisible)
            self.dirty = True
            self.say("Recoloured %d objects" % len(items))

    def cur_color(self):
        return self.bg_color if self.layer in DECO_LAYERS else self.obj_color

    def open_color_editor(self, slot=None):
        slot = self.cur_color() if slot is None else slot
        if not slot:
            self.say("AUTO follows the game mode - pick a numbered colour to edit it")
            return
        self.cedit = {"slot": slot, "rgb": list(self.data.palette[slot - 1]), "sel": 0,
                      "drag": None}
        self.modal = "color"
        self.drag = None

    def cedit_geom(self):
        box = pygame.Rect(0, 0, 560, 330)
        box.center = (W // 2, H // 2 - 10)
        sliders = [pygame.Rect(box.x + 70, box.y + 84 + i * 50, 262, 22) for i in range(3)]
        preview = pygame.Rect(box.right - 160, box.y + 74, 130, 130)
        presets = [pygame.Rect(box.x + 24 + i * 46, box.y + 240, 40, 26)
                   for i in range(len(DEFAULT_PALETTE))]
        btns = {"ok": pygame.Rect(box.right - 250, box.bottom - 46, 110, 32),
                "cancel": pygame.Rect(box.right - 130, box.bottom - 46, 110, 32),
                "reset": pygame.Rect(box.x + 24, box.bottom - 46, 140, 32)}
        return box, sliders, preview, presets, btns

    def cedit_set_from_mouse(self, i, x):
        _, sliders, _, _, _ = self.cedit_geom()
        r = sliders[i]
        self.cedit["rgb"][i] = max(0, min(255, int(round((x - r.x) / r.w * 255))))
        self.cedit["sel"] = i

    def cedit_close(self, keep):
        if keep:
            slot, rgb = self.cedit["slot"], tuple(self.cedit["rgb"])
            if tuple(self.data.palette[slot - 1]) != rgb:
                self.push_undo()
                self.data.palette[slot - 1] = rgb
                self.dirty = True
                self.say("Colour %d updated - everything using it changed too" % slot)
        self.cedit = None
        self.modal = None

    def cedit_event(self, e):
        ce = self.cedit
        box, sliders, preview, presets, btns = self.cedit_geom()
        if e.type == pygame.MOUSEBUTTONDOWN and e.button == 1:
            for i, r in enumerate(sliders):
                if r.inflate(16, 16).collidepoint(e.pos):
                    ce["drag"] = i
                    self.cedit_set_from_mouse(i, e.pos[0])
                    return
            for i, r in enumerate(presets):
                if r.collidepoint(e.pos):
                    ce["rgb"] = list(DEFAULT_PALETTE[i])
                    return
            if btns["ok"].collidepoint(e.pos):
                self.cedit_close(True)
            elif btns["cancel"].collidepoint(e.pos) or not box.collidepoint(e.pos):
                self.cedit_close(False)
            elif btns["reset"].collidepoint(e.pos):
                ce["rgb"] = list(DEFAULT_PALETTE[ce["slot"] - 1])
        elif e.type == pygame.MOUSEMOTION and ce["drag"] is not None:
            self.cedit_set_from_mouse(ce["drag"], e.pos[0])
        elif e.type == pygame.MOUSEBUTTONUP:
            ce["drag"] = None
        elif e.type == pygame.KEYDOWN:
            step = 25 if e.mod & pygame.KMOD_SHIFT else 5
            if e.key == pygame.K_ESCAPE:
                self.cedit_close(False)
            elif e.key in (pygame.K_RETURN, pygame.K_KP_ENTER):
                self.cedit_close(True)
            elif e.key in (pygame.K_UP, pygame.K_w):
                ce["sel"] = (ce["sel"] - 1) % 3
            elif e.key in (pygame.K_DOWN, pygame.K_s, pygame.K_TAB):
                ce["sel"] = (ce["sel"] + 1) % 3
            elif e.key in (pygame.K_LEFT, pygame.K_a, pygame.K_RIGHT, pygame.K_d):
                d = -step if e.key in (pygame.K_LEFT, pygame.K_a) else step
                ce["rgb"][ce["sel"]] = max(0, min(255, ce["rgb"][ce["sel"]] + d))

    def draw_color_editor(self):
        g = self.game
        s = g.screen
        ce = self.cedit
        self.draw_veil()
        box, sliders, preview, presets, btns = self.cedit_geom()
        rgb = tuple(ce["rgb"])
        pygame.draw.rect(s, (20, 24, 50), box, border_radius=12)
        pygame.draw.rect(s, rgb, box, 3, border_radius=12)
        s.blit(g.mid.render("Edit colour %d" % ce["slot"], True, (255, 255, 255)),
               (box.x + 24, box.y + 18))
        mx, my = pygame.mouse.get_pos()
        for i, (r, name) in enumerate(zip(sliders, "RGB")):
            on = i == ce["sel"]
            lab = g.mid.render(name, True, (255, 255, 255) if on else (160, 170, 210))
            s.blit(lab, (box.x + 30, r.centery - lab.get_height() // 2))
            for x in range(r.w):                         # gradient track
                c = list(rgb)
                c[i] = int(x / (r.w - 1) * 255)
                pygame.draw.line(s, c, (r.x + x, r.y), (r.x + x, r.bottom - 1))
            pygame.draw.rect(s, (255, 230, 90) if on else (90, 100, 160), r, 2, border_radius=3)
            kx = r.x + int(rgb[i] / 255 * r.w)
            pygame.draw.rect(s, (255, 255, 255), (kx - 4, r.y - 5, 8, r.h + 10), border_radius=3)
            pygame.draw.rect(s, (10, 10, 20), (kx - 4, r.y - 5, 8, r.h + 10), 2, border_radius=3)
            vt = g.font.render(str(rgb[i]), True, (255, 255, 255))
            s.blit(vt, (r.right + 12, r.centery - vt.get_height() // 2))
        # preview: a block, spike and ramp in this colour
        pygame.draw.rect(s, (12, 14, 32), preview, border_radius=8)
        bx, by = preview.x + 4, preview.y + 45
        g.draw_obj_at("block", bx, by, rgb)
        g.draw_obj_at("ramp_br", bx + 42, by, rgb)
        g.draw_obj_at("spike", bx + 84, by, rgb)
        pygame.draw.rect(s, bg_fill((0, 0, 0), 1, [rgb]), (preview.x + 15, preview.y + 95,
                                                           100, 20), border_radius=4)
        t = g.micro.render("background", True, (220, 220, 240))
        s.blit(t, (preview.centerx - t.get_width() // 2, preview.y + 98))
        s.blit(g.small.render("Quick picks:", True, (150, 160, 200)), (box.x + 24, box.y + 218))
        for i, r in enumerate(presets):
            pygame.draw.rect(s, DEFAULT_PALETTE[i], r, border_radius=4)
            pygame.draw.rect(s, (255, 255, 255) if r.collidepoint((mx, my)) else (60, 68, 120),
                             r, 2, border_radius=4)
        for k, label in (("ok", "OK"), ("cancel", "CANCEL"), ("reset", "RESET")):
            self.draw_button(btns[k], label, active=btns[k].collidepoint((mx, my)),
                             color=(255, 230, 90))
        ht = g.micro.render("drag the sliders   UP/DOWN: R/G/B   LEFT/RIGHT: change "
                            "(Shift = faster)   ENTER: ok   ESC: cancel", True, (150, 160, 200))
        s.blit(ht, (box.centerx - ht.get_width() // 2, box.bottom + 8))

    def pal_click(self, x, y, button=1):
        pos = (x, y)
        if self.swatches_shown():
            for i in range(COLOR_SLOTS):
                if swatch_rect(i, self.layer).collidepoint(pos):
                    if button == 3:                       # right-click: edit that colour
                        self.open_color_editor(i)
                    else:
                        self.pick_color(i)
                    return
            if color_edit_rect(self.layer).collidepoint(pos):
                self.open_color_editor()
                return
        if self.layer == "bg":
            if THEME_BUTTON.collidepoint(pos):
                if self.sel:                       # a background area: the selection
                    self.cycle_zone(-1 if button == 3 else 1)
                    return
                keys = [k for k, _ in THEMES]
                self.push_undo()
                step = -1 if button == 3 else 1
                self.data.theme = keys[(keys.index(self.data.theme) + step) % len(keys)]
                self.dirty = True
                self.say("Background theme: " + dict(THEMES)[self.data.theme])
                return
        for i in range(len(self.tabs())):
            if etab_rect(i, len(self.tabs())).collidepoint(pos):
                self.tab[self.layer] = i
                return
        for row, pal in enumerate(self.cur_tab()):
            for i, (tool, _) in enumerate(pal):
                if pal_rect(i, row, len(pal)).collidepoint(pos):
                    self.set_tool(tool)
                    return
        if SIDE_BUTTONS["select"].collidepoint(pos):
            self.set_tool("select")
        elif SIDE_BUTTONS["erase"].collidepoint(pos):
            self.set_tool("erase")
        elif SIDE_BUTTONS["delete"].collidepoint(pos):
            if self.sel:
                self.delete_sel()
            else:
                self.say("Select an area first (SELECT or V), then press DELETE")
        elif SIDE_BUTTONS["copy"].collidepoint(pos):
            self.copy_sel()
        elif SIDE_BUTTONS["cut"].collidepoint(pos):
            self.copy_sel(cut=True)
        elif SIDE_BUTTONS["paste"].collidepoint(pos):
            self.start_paste()

    def playtest(self, here):
        self.stop_preview()
        self.game.start_playtest(self.data, self.cam + CAM_OFFSET if here else None)

    def update(self):
        if self.toast_t > 0:
            self.toast_t -= 1
        if self.leave_armed > 0:
            self.leave_armed -= 1
        if self.song_dl_done:
            done, self.song_dl_done = self.song_dl_done, None
            if done.startswith("!"):
                self.say("Couldn't download " + song_title(done[1:]))
            elif self.modal == "songs":
                self.show_local_song(done)
        if self.modal == "songs" and not self.song_online:
            self.song_scan += 1
            if self.song_scan % 45 == 0:     # pick up songs you just dropped in the folder
                self.rescan_songs()
        if self.modal:
            return
        keys = pygame.key.get_pressed()
        mods = pygame.key.get_mods()
        if mods & (pygame.KMOD_CTRL | pygame.KMOD_META):
            return
        speed = 36 if (mods & pygame.KMOD_SHIFT) else 14
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            self.cam -= speed
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            self.cam += speed
        if keys[pygame.K_UP] or keys[pygame.K_w]:            # build higher (up to 108)
            self.camy += speed
        if keys[pygame.K_DOWN] or keys[pygame.K_s]:
            self.camy -= speed
        self.clamp_cam()

    # ---- drawing -------------------------------------------------------------
    def draw_button(self, rect, text, active=False, color=(120, 140, 220), font=None):
        g = self.game
        s = g.screen
        pygame.draw.rect(s, (40, 46, 90) if active else (24, 28, 60), rect, border_radius=6)
        pygame.draw.rect(s, color if active else (60, 68, 120), rect, 2, border_radius=6)
        t = (font or g.small).render(text, True, (255, 255, 255))
        s.blit(t, (rect.centerx - t.get_width() // 2, rect.centery - t.get_height() // 2))

    def draw_setup_badge(self, x, y, opts):
        """A small badge on a set-up pad / orb: infinity for infinite uses, else S."""
        s = self.game.screen
        box = pygame.Rect(int(x), int(y), 14, 14)
        pygame.draw.rect(s, (70, 60, 10), box, border_radius=3)
        pygame.draw.rect(s, (255, 230, 90), box, 1, border_radius=3)
        if opts.get("multi"):
            for dx in (-3, 3):
                pygame.draw.circle(s, (255, 240, 160), (box.centerx + dx, box.centery), 3, 1)
        else:
            t = self.game.micro.render("S", True, (255, 240, 160))
            s.blit(t, t.get_rect(center=box.center))

    def draw_dmark(self, x, y):
        """The little "D" badge on an object with a D block."""
        s = self.game.screen
        box = pygame.Rect(int(x), int(y), 14, 14)
        pygame.draw.rect(s, (20, 70, 40), box, border_radius=3)
        pygame.draw.rect(s, (120, 255, 160), box, 1, border_radius=3)
        t = self.game.micro.render("D", True, (190, 255, 200))
        s.blit(t, t.get_rect(center=box.center))

    def draw_icon(self, tool, cx, cy):
        s = self.game.screen
        if tool == "dmark":
            self.draw_dmark(cx - 7, cy - 7)
            return
        if tool == "setup":
            self.draw_setup_badge(cx - 7, cy - 7, {})
            return
        if tool == "block":
            r = pygame.Rect(0, 0, 22, 22)
            r.center = (cx, cy)
            pygame.draw.rect(s, (12, 14, 32), r)
            pygame.draw.rect(s, (70, 200, 255), r, 2)
        elif tool in RAMPS:
            w, h = ramp_size(tool)
            sc = 22 / max(w, h)
            pts = ramp_points(tool, cx - w * sc / 2, cy - h * sc / 2, w * sc, h * sc)
            pygame.draw.polygon(s, (12, 14, 32), pts)
            pygame.draw.polygon(s, (70, 200, 255), pts, 2)
        elif tool == "coin":
            pygame.draw.circle(s, (255, 205, 50), (cx, cy), 10)
            pygame.draw.circle(s, (255, 250, 200), (cx, cy), 10, 2)
            pygame.draw.circle(s, (200, 140, 20), (cx, cy), 5, 2)
        elif tool == "text":
            t = self.game.font.render("Aa", True, (255, 255, 255))
            s.blit(t, (cx - t.get_width() // 2, cy - t.get_height() // 2))
        elif tool.startswith("trig:") or tool.startswith("light:"):
            colr = TRIG_COLOR["light" if tool.startswith("light:") else tool[5:]]
            pygame.draw.circle(s, (20, 22, 40), (cx, cy), 11)
            pygame.draw.circle(s, colr, (cx, cy), 11, 2)
            sub = tool.split(":")[1]
            if sub == "move":
                pygame.draw.line(s, colr, (cx - 5, cy + 5), (cx + 5, cy - 5), 2)
                pygame.draw.polygon(s, colr, [(cx + 6, cy - 6), (cx, cy - 6), (cx + 6, cy)])
            elif sub == "reveal":
                pygame.draw.ellipse(s, colr, (cx - 7, cy - 4, 14, 8), 2)
                pygame.draw.circle(s, colr, (cx, cy), 2)
            elif sub == "particle":
                for ax, ay in ((-5, -4), (4, -5), (-3, 5), (5, 3), (0, 0)):
                    pygame.draw.circle(s, colr, (cx + ax, cy + ay), 2)
            elif sub == "pulse":
                pygame.draw.circle(s, colr, (cx, cy), 3)
                pygame.draw.circle(s, colr, (cx, cy), 7, 1)
            elif sub == "rotate":
                pygame.draw.arc(s, colr, (cx - 7, cy - 7, 14, 14), 0.3, 5.0, 2)
                pygame.draw.polygon(s, colr, [(cx + 7, cy - 1), (cx + 3, cy - 6),
                                              (cx + 10, cy - 6)])
            elif sub == "count":
                t = self.game.micro.render("+1", True, colr)
                s.blit(t, (cx - t.get_width() // 2, cy - t.get_height() // 2))
            elif sub == "follow":                         # a dot with a ring: stays with you
                pygame.draw.circle(s, colr, (cx, cy), 3)
                pygame.draw.circle(s, colr, (cx, cy), 7, 1)
                pygame.draw.line(s, colr, (cx - 9, cy), (cx - 4, cy), 2)
            elif sub == "shake":                          # wiggly lines
                for dy in (-4, 3):
                    pygame.draw.lines(s, colr, False, [(cx - 7, cy + dy), (cx - 3, cy + dy - 3),
                                                       (cx + 1, cy + dy), (cx + 5, cy + dy - 3),
                                                       (cx + 8, cy + dy)], 2)
            elif sub == "scale":                          # a small and a big square
                pygame.draw.rect(s, colr, (cx - 7, cy + 1, 5, 5), 1)
                pygame.draw.rect(s, colr, (cx - 1, cy - 7, 9, 9), 2)
            elif sub == "camera":                         # a little camera
                pygame.draw.rect(s, colr, (cx - 7, cy - 4, 11, 9), 2)
                pygame.draw.polygon(s, colr, [(cx + 4, cy), (cx + 8, cy - 4), (cx + 8, cy + 4)])
            elif sub in ("flicker_on", "flicker_off"):
                on = sub == "flicker_on"
                pygame.draw.circle(s, colr if on else (90, 90, 70), (cx, cy - 2), 5)
                pygame.draw.rect(s, colr, (cx - 3, cy + 3, 6, 4))
            else:
                pygame.draw.circle(s, colr, (cx, cy), 7 if sub == "open_circle" else 3, 2)
        elif tool in ("spike", "spike_d", "spike_l", "spike_r"):
            pts = {"spike": [(cx - 11, cy + 11), (cx, cy - 11), (cx + 11, cy + 11)],
                   "spike_d": [(cx - 11, cy - 11), (cx, cy + 11), (cx + 11, cy - 11)],
                   "spike_r": [(cx - 11, cy - 11), (cx + 11, cy), (cx - 11, cy + 11)],
                   "spike_l": [(cx + 11, cy - 11), (cx - 11, cy), (cx + 11, cy + 11)]}[tool]
            pygame.draw.polygon(s, (6, 6, 14), pts)
            pygame.draw.polygon(s, (255, 255, 255), pts, 2)
        elif tool in GHOST_BASE:           # invisible variants: the icon plus a dashed box
            self.draw_icon(GHOST_BASE[tool], cx, cy)
            draw_dashed_rect(s, pygame.Rect(cx - 13, cy - 12, 26, 24), (255, 255, 255), 4, 3, 1)
        elif tool in PADS:
            colr = PAD_ORB_COLOR[tool]
            top = pad_on_top(tool)
            pygame.draw.ellipse(s, colr, (cx - 12, cy - 12 if top else cy + 2, 24, 10))
            pad_mark(s, pad_base(tool), cx, cy - 3 if not top else cy + 4, 0.7)
            if tool in CLICK_KINDS:                   # click pads: a "tap" ring
                pygame.draw.circle(s, (255, 255, 255), (cx, cy + (8 if top else -8)), 4, 1)
        elif tool in ORBS:
            pygame.draw.circle(s, PAD_ORB_COLOR[tool], (cx, cy), 7)
            pygame.draw.circle(s, (255, 255, 255), (cx, cy), 12, 2)
            orb_mark(s, tool, cx, cy, (255, 255, 255), 0.8)
            if tool in CLICK_KINDS:                   # click orbs: a dashed outer ring
                for a in range(0, 360, 45):
                    pygame.draw.arc(s, PAD_ORB_COLOR[tool], (cx - 13, cy - 13, 26, 26),
                                    math.radians(a), math.radians(a + 25), 2)
        elif tool.startswith("speed:"):
            v = float(tool.split(":")[1])
            colr = SPEED_COLOR[v]
            pygame.draw.ellipse(s, colr, (cx - 6, cy - 11, 12, 22), 3)
            pygame.draw.lines(s, colr, False, [(cx - 3, cy - 5), (cx + 2, cy), (cx - 3, cy + 5)], 2)
        elif tool in ("grav_d", "grav_u"):
            col = (255, 225, 30) if tool == "grav_u" else (60, 170, 255)
            pygame.draw.ellipse(s, col, (cx - 6, cy - 11, 12, 22), 3)
            d = -1 if tool == "grav_u" else 1
            pygame.draw.polygon(s, col, [(cx - 5, cy - 4 * d), (cx + 5, cy - 4 * d),
                                         (cx, cy + 6 * d)])
        elif tool == "finish":
            for i in range(3):
                for j in range(2):
                    c = (255, 255, 255) if (i + j) % 2 == 0 else (40, 40, 40)
                    pygame.draw.rect(s, c, (cx - 8 + j * 8, cy - 11 + i * 7, 8, 7))
        elif tool == "erase":
            pygame.draw.line(s, (255, 90, 90), (cx - 9, cy - 9), (cx + 9, cy + 9), 4)
            pygame.draw.line(s, (255, 90, 90), (cx - 9, cy + 9), (cx + 9, cy - 9), 4)
        elif tool.startswith("portal:"):
            m = tool.split(":")[1]
            pygame.draw.ellipse(s, ACCENT[m], (cx - 7, cy - 11, 14, 22), 3)
        elif tool in DUAL_PORTALS:
            colr = (255, 150, 60) if tool == "dual_on" else (90, 170, 255)
            pygame.draw.ellipse(s, colr, (cx - 7, cy - 11, 14, 22), 3)
            pygame.draw.line(s, (255, 255, 255), (cx - 4, cy), (cx + 4, cy), 2)
        elif tool == "start":
            pygame.draw.rect(s, PRIMARY, (cx - 9, cy - 9, 18, 18), 2)
            pygame.draw.polygon(s, PRIMARY, [(cx - 3, cy - 5), (cx + 5, cy), (cx - 3, cy + 5)])
        elif tool == "checkpoint":
            pygame.draw.line(s, (230, 230, 240), (cx - 6, cy - 10), (cx - 6, cy + 11), 2)
            pygame.draw.polygon(s, (255, 230, 90), [(cx - 5, cy - 10), (cx + 9, cy - 5),
                                                    (cx - 5, cy)])

    def draw_group_tag(self, g, sx, sy):
        if g:
            t = self.game.tiny.render(str(g), True, (255, 230, 90))
            bx = pygame.Rect(sx + 1, sy + 1, t.get_width() + 4, t.get_height() + 1)
            pygame.draw.rect(self.game.screen, (8, 8, 20), bx)
            self.game.screen.blit(t, (bx.x + 2, bx.y + 1))

    def draw_trigger(self, c, r, cfg, cam, alpha=255):
        g = self.game
        s = g.screen
        t = cfg["type"]
        colr = TRIG_COLOR[t]
        x = c * B - cam
        if cfg.get("fire_id"):                     # only run by a count trigger
            pass
        elif cfg.get("box_w"):                     # it fires only inside its box
            bw, bh = cfg["box_w"], cfg["box_h"]
            box = pygame.Rect(int(x), int(self.row_y(r + bh - 1)), bw * B, bh * B)
            veil = pygame.Surface(box.size, pygame.SRCALPHA)
            veil.fill(colr + (28,))
            s.blit(veil, box.topleft)
            draw_dashed_rect(s, box, colr, 6, 4, 2)
        else:
            for yy in range(CEIL, FLOOR, 12):      # where it fires: the whole column
                pygame.draw.line(s, tuple(v // 2 for v in colr), (x, yy), (x, yy + 5), 1)
        cx, cy = int(x + B / 2), int(self.row_y(r) + B // 2)
        tool = "trig:" + t if t != "light" else "light:" + cfg["effect"]
        self.draw_icon(tool, cx, cy)
        lab = ("I%d" % cfg["item"] if t == "count" else
               "G%d" % cfg["group"] if "group" in cfg and not (
                   t == "pulse" and cfg["target"] == "screen") else "")
        if cfg.get("fire_id"):                     # run by count ID n
            lab = (lab + " " if lab else "") + "ID%d" % cfg["fire_id"]
        if lab:
            tt = g.tiny.render(lab, True, colr)
            s.blit(tt, (cx - tt.get_width() // 2, cy + 12))

    def visible_rows(self):
        return (int(self.camy // B) - 1, int((FLOOR - CEIL + self.camy) // B) + 1)

    def draw_texts(self, front, cam, lo, hi, rlo, rhi):
        """The text boxes behind the player (front=False) or in front of it."""
        g = self.game
        for (c, r), v in self.data.texts.items():
            text, grp, size, fr = text_parts(v)
            if fr == front and lo - 6 <= c <= hi + 6 and rlo <= r <= rhi:
                g.draw_text_obj(TextObj(c, r, text, size=size), cam)
                draw_dashed_rect(g.screen, pygame.Rect(int(c * B - cam), int(self.row_y(r)),
                                                      B, B), (255, 200, 120) if fr else
                                 (200, 200, 255), 3, 3, 1)
                self.draw_group_tag(grp, c * B - cam, self.row_y(r))

    def draw_layer(self, which, cam, acc, lo, hi):
        g = self.game
        d = self.data
        rlo, rhi = self.visible_rows()
        rlo -= 1                                    # (tall slopes start below the view)
        if which in DECO_LAYERS:
            for (c, r), (kind, flip, grp, colr) in self.deco(which).items():
                if lo <= c <= hi and rlo <= r <= rhi:
                    g.draw_obj(Obj(kind, c, r, flip=flip, color=colr), cam, acc, layer=which)
                    if self.layer == which:
                        self.draw_group_tag(grp, c * B - cam, self.row_y(r))
            if which == "fg":                       # text in front of the player
                self.draw_texts(True, cam, lo, hi, rlo, rhi)
            return
        for (c, r), (kind, flip, grp, colr) in d.cells.items():
            if lo <= c <= hi and rlo <= r <= rhi:
                ob = Obj(kind, c, r, flip=flip, color=colr)
                if (c, r) in d.obj_opts and (kind in PADS or kind in ORBS):
                    ob.opts = d.obj_opts[(c, r)]         # (turned pads / orbs)
                g.draw_obj(ob, cam, acc)
                self.draw_group_tag(grp, c * B - cam, self.row_y(r))
                if (c, r) in d.dmarks:                  # a D block on it (editor only)
                    self.draw_dmark(c * B - cam + B - 15, self.row_y(r) + 1)
                if (c, r) in d.obj_opts:                # set up (infinite / particles)
                    self.draw_setup_badge(c * B - cam + 1, self.row_y(r) + B - 15,
                                          d.obj_opts[(c, r)])
        for c, up in d.gravs.items():
            if lo <= c <= hi:
                g.draw_obj(Obj("grav", c, 0, up=up), cam, acc)
        for c, v in d.speeds.items():
            if lo <= c <= hi:
                g.draw_obj(Obj("speed", c, 0, val=v), cam, acc)
        for c, mode in d.portals.items():
            if lo <= c <= hi:
                g.draw_mode_portal(mode, c * B - cam, CEIL + 36, c)
        self.draw_texts(False, cam, lo, hi, rlo, rhi)
        for (c, r), cfg in d.triggers.items():       # (a box can reach into the view)
            if (lo - cfg.get("box_w", 0) <= c <= hi
                    and rlo - (cfg.get("box_h", 1) if cfg.get("box_w") else 0) <= r <= rhi):
                self.draw_trigger(c, r, cfg, cam)

    def draw(self):
        g = self.game
        s = g.screen
        g.palette = self.data.palette
        cam = self.cam
        camy = self.camy
        g.camy = camy                     # world objects are drawn with the vertical scroll
        g.view_ceil = CEIL - camy         # portals fill the visible area
        secs = self.sections()
        s.fill((10, 12, 30))
        floor_s = FLOOR + camy
        ceil_rows = ceil_rows_for(self.data.top_row(), self.data.top_row(anchor=True))
        ceil_s = FLOOR - ceil_rows * B + camy          # where the ceiling will be in play
        s.set_clip(pygame.Rect(0, CEIL, W, FLOOR - CEIL))

        # section backgrounds, floor / ceiling lines
        for i, (mode, c0) in enumerate(secs):
            x0 = c0 * B - cam
            x1 = secs[i + 1][1] * B - cam if i + 1 < len(secs) else W + 10
            if x1 < 0 or x0 > W:
                continue
            x0, x1 = max(0, x0), min(W, x1)
            top = max(CEIL, ceil_s)
            pygame.draw.rect(s, tuple(int(v * 0.55) for v in BG[mode]),
                             (x0, CEIL, x1 - x0, FLOOR - CEIL))
            pygame.draw.rect(s, BG[mode], (x0, top, x1 - x0, max(0, floor_s - top)))
            if CEIL <= ceil_s <= FLOOR:
                pygame.draw.line(s, ACCENT[mode], (x0, ceil_s), (x1, ceil_s), 3)
            pygame.draw.line(s, ACCENT[mode], (x0, floor_s), (x1, floor_s), 3)

        # grid
        first = int(cam // B)
        for ci in range(first, first + W // B + 2):
            x = ci * B - cam
            pygame.draw.line(s, (96, 106, 160) if ci % 10 == 0 else (52, 60, 104),
                             (x, CEIL), (x, min(FLOOR, floor_s)), 1)
            if ci % 10 == 0:
                s.blit(g.small.render(str(ci), True, (190, 200, 240)), (x + 3, CEIL + 3))
        rlo, rhi = self.visible_rows()
        for r in range(max(0, rlo), min(EDIT_ROWS, rhi) + 1):
            y = FLOOR - r * B + camy
            pygame.draw.line(s, (96, 106, 160) if r % 10 == 0 else (52, 60, 104), (0, y), (W, y), 1)
            if r % 5 == 0 and r and CEIL + 14 < y:
                rt = g.micro.render("row %d" % r, True, (150, 160, 210))
                s.blit(rt, (W - rt.get_width() - 4, y + 2))
        if CEIL <= ceil_s <= FLOOR:
            ct = g.micro.render("CEILING (%d high) - 1 block above the highest object"
                                % ceil_rows, True, (200, 205, 240))
            s.blit(ct, (W // 2 - ct.get_width() // 2, ceil_s - 14 if ceil_s - 14 > CEIL else
                        ceil_s + 4))

        # safe start zone + spawn marker
        sx1 = SAFE_COLS * B - cam
        if sx1 > 0:
            dim = pygame.Surface((int(sx1), FLOOR - CEIL), pygame.SRCALPHA)
            dim.fill((0, 0, 0, 120))
            s.blit(dim, (0, CEIL))
            s.blit(g.small.render("START ZONE", True, (200, 200, 220)), (8 - cam, CEIL + 24))
        # where the player starts
        sp = self.data.start_pos
        mx0 = (sp[0] * B + B / 2 if sp else 3 * B) - cam
        my0 = (self.row_y(sp[1]) + B if sp else floor_s) - 36
        if -40 < mx0 < W + 40:
            pygame.draw.rect(s, PRIMARY, (mx0 - 18, my0, 36, 36), 2)
            st = g.micro.render("START", True, PRIMARY)
            s.blit(st, (mx0 - st.get_width() // 2, my0 - 13))

        acc = ACCENT[secs[0][0]]
        lo, hi = first - 1, first + W // B + 2
        # the layer you're not editing is drawn faded
        for c0, r0, c1, r1, th in self.data.zones:      # background areas
            area = pygame.Rect(int(c0 * B - cam), int(self.row_y(r1)), (c1 - c0 + 1) * B,
                               (r1 - r0 + 1) * B)
            if area.colliderect(pygame.Rect(0, CEIL, W, FLOOR - CEIL)):
                veil = pygame.Surface(area.size, pygame.SRCALPHA)
                veil.fill((90, 200, 255, 22 if self.layer == "bg" else 10))
                s.blit(veil, area.topleft)
                draw_dashed_rect(s, area, (90, 200, 255) if self.layer == "bg"
                                 else (60, 110, 150), 8, 5, 2)
                lab = g.micro.render("BG: " + dict(THEMES)[th], True, (150, 220, 255))
                s.blit(lab, (area.x + 4, max(CEIL + 2, area.y + 3)))
        for which in ("bg", "main", "fg"):        # back to front; the layers you're not
            if self.layer == which or (which == "bg" and self.layer == "main"):
                self.draw_layer(which, cam, acc, lo, hi)          # editing are faded
                continue
            layer = pygame.Surface((W, H), pygame.SRCALPHA)
            g.screen = layer
            try:
                self.draw_layer(which, cam, acc, lo, hi)
            finally:
                g.screen = s
            layer.set_alpha(70 if which == "main" else 110)
            s.blit(layer, (0, 0))
        fin = self.data.finish
        if fin is not None and lo <= fin <= hi:
            fx = fin * B - cam
            for i in range(CEIL, FLOOR, 20):
                for j in range(2):
                    colr = (255, 255, 255) if ((i - CEIL) // 20 + j) % 2 == 0 else (30, 30, 30)
                    pygame.draw.rect(s, colr, (fx + j * 20, i, 20, 20))

        # selection
        if self.sel:
            c0, r0, c1, r1 = self.sel_rect()
            rect = pygame.Rect(int(c0 * B - cam), int(self.row_y(r1)),
                               (c1 - c0 + 1) * B, (r1 - r0 + 1) * B)
            veil = pygame.Surface(rect.size, pygame.SRCALPHA)
            veil.fill((255, 230, 90, 40))
            s.blit(veil, rect.topleft)
            draw_dashed_rect(s, rect, (255, 230, 90), 7, 4, 2)

        # hover preview
        mx, my = pygame.mouse.get_pos()
        if CEIL <= my < FLOOR and not self.modal:
            col, row = self.cell_at(mx, my)
            r = pygame.Rect(col * B - cam, int(self.row_y(row)), B, B)
            tool = self.tool
            if self.pasting and self.clip:
                ghost = pygame.Surface((W, H), pygame.SRCALPHA)
                g.screen = ghost
                try:
                    for kind, dc, dr, v in self.clip["items"]:
                        c, rr = col + dc, row + dr
                        if kind in ("cell",) + DECO_LAYERS:
                            g.draw_obj(Obj(v[0], c, rr, flip=v[1], color=v[3]), cam, acc,
                                       layer=kind if kind in DECO_LAYERS else "main")
                        elif kind == "text":
                            g.draw_text_obj(TextObj(c, rr, v[0], size=text_parts(v)[2]), cam)
                        elif kind == "trig":
                            self.draw_trigger(c, rr, v, cam)
                        elif kind == "grav":
                            g.draw_obj(Obj("grav", c, 0, up=v), cam, acc)
                        elif kind == "speed":
                            g.draw_obj(Obj("speed", c, 0, val=v), cam, acc)
                        elif kind == "portal":
                            g.draw_mode_portal(v, c * B - cam, CEIL + 36, c)
                finally:
                    g.screen = s
                ghost.set_alpha(150)
                s.blit(ghost, (0, 0))
                box = pygame.Rect(r.x, int(FLOOR - (row + self.clip["h"]) * B + camy),
                                  self.clip["w"] * B, self.clip["h"] * B)
                draw_dashed_rect(s, box, (120, 255, 160), 7, 4, 2)
            elif tool in CELL_TOOLS:
                kind, flip = TOOL_CELL[tool]
                if self.layer in DECO_LAYERS:
                    colr = self.bg_color
                else:
                    kind, flip, colr = self.placed(kind, flip)
                g.draw_obj(Obj(kind, col, row, flip=flip, color=colr), cam, acc,
                           layer=self.layer)
                pygame.draw.rect(s, (255, 255, 255), r, 2)
            elif tool == "erase":
                pygame.draw.rect(s, (255, 80, 80), r, 3)
            elif tool in ("select", "text", "dmark", "setup") or tool.startswith(("trig:",
                                                                                 "light:")):
                pygame.draw.rect(s, (255, 230, 90) if tool == "select" else (255, 255, 255), r, 2)
            else:
                pygame.draw.rect(s, (255, 255, 255), pygame.Rect(r.x, CEIL, B, FLOOR - CEIL), 2)

        s.set_clip(None)
        if self.layer in DECO_LAYERS:
            t = g.font.render("EDIT " + ("FOREGROUND" if self.layer == "fg" else "BACKGROUND"),
                              True, (255, 230, 90))
            s.blit(t, (W - t.get_width() - 12, FLOOR - 28))
        self.draw_panels(mx, my)
        self.game.present()

    def draw_panels(self, mx, my):
        g = self.game
        s = g.screen
        # palette: tabs + two rows of tools + selection / eraser buttons
        pygame.draw.rect(s, (14, 16, 36), (0, FLOOR + 2, W, H - FLOOR - 2))
        hover_tool = None
        for i, (name, _) in enumerate(self.tabs()):
            r = etab_rect(i, len(self.tabs()))
            on = i == self.tab[self.layer]
            pygame.draw.rect(s, (40, 46, 90) if on else (18, 21, 46), r, border_radius=6)
            pygame.draw.rect(s, (255, 230, 90) if on else (60, 68, 120), r, 2, border_radius=6)
            f = g.tiny if g.tiny.size(name)[0] <= r.w - 6 else g.micro   # (narrow tabs)
            t = f.render(name, True, (255, 255, 255) if on else (160, 170, 210))
            s.blit(t, (r.centerx - t.get_width() // 2, r.centery - t.get_height() // 2))
        for row, pal in enumerate(self.cur_tab()):
            for i, (tool, label) in enumerate(pal):
                r = pal_rect(i, row, len(pal))
                self.draw_button(r, "", active=(tool == self.tool), color=(255, 230, 90))
                self.draw_icon(tool, r.x + 18, r.centery)
                t = g.micro.render(label, True, (255, 255, 255))
                s.blit(t, (r.x + 31, r.centery - t.get_height() // 2))
                if r.collidepoint((mx, my)):
                    hover_tool = tool
        if self.swatches_shown():
            acc0 = ACCENT[self.data.start_mode]
            pal = self.data.palette
            for i in range(COLOR_SLOTS):
                r = swatch_rect(i, self.layer)
                pygame.draw.rect(s, bg_fill(acc0, i, pal) if self.layer == "bg"
                                 else slot_color(pal, i, acc0), r, border_radius=5)   # (fg:
                #                                                     its real colours)
                on = i == self.cur_color()
                pygame.draw.rect(s, (255, 230, 90) if on else (60, 68, 120), r, 3 if on else 1,
                                 border_radius=5)
                if i == 0:
                    t = g.micro.render("AUTO", True, (10, 10, 20) if self.layer != "bg"
                                       else (255, 255, 255))
                    s.blit(t, (r.centerx - t.get_width() // 2, r.centery - t.get_height() // 2))
                if r.collidepoint((mx, my)):
                    hover_tool = "color" if self.layer in DECO_LAYERS else "objcolor"
            er = color_edit_rect(self.layer)
            self.draw_button(er, "EDIT COLOUR", active=er.collidepoint((mx, my)),
                             color=(255, 230, 90), font=g.micro)
            if er.collidepoint((mx, my)):
                hover_tool = "editcolor"
        if self.layer == "bg":
            if self.sel:                               # the selection's background area
                z = self.zone_at_sel()
                self.draw_button(THEME_BUTTON, "AREA: " + (dict(THEMES)[z[4]] if z else "-"),
                                 active=bool(z), color=(255, 200, 90), font=g.micro)
            else:
                self.draw_button(THEME_BUTTON, "THEME: " + dict(THEMES)[self.data.theme],
                                 active=bool(self.data.theme), color=(90, 200, 255),
                                 font=g.micro)
            if THEME_BUTTON.collidepoint((mx, my)):
                hover_tool = "area" if self.sel else "theme"
        for name, r in SIDE_BUTTONS.items():
            act = (name == self.tool) or (name == "paste" and self.pasting)
            colr = {"select": (255, 230, 90), "erase": (255, 90, 90),
                    "delete": (255, 90, 90)}.get(name, (120, 255, 160))
            self.draw_button(r, name.upper(), active=act, color=colr, font=g.micro)
            if r.collidepoint((mx, my)) and name in TOOL_HELP:
                hover_tool = name
        col = int((mx + self.cam) // B) if CEIL <= my < FLOOR else int(self.cam // B)
        row = self.cell_at(mx, my)[1] if CEIL <= my < FLOOR else int(self.camy // B)
        nsel = len(self.selected()) if self.sel else 0
        info = "col %d  row %d/%d   objects %d%s" % (
            col, row + 1, EDIT_ROWS, self.data.object_count(),
            ("   selected %d" % nsel) if self.sel else "")
        it = g.tiny.render(info, True, (190, 200, 240))
        s.blit(it, (W - it.get_width() - 10, FLOOR + 10))
        helptxt = TOOL_HELP.get(hover_tool)
        if helptxt:                                # tooltip just above the palette
            parts = helptxt.split("  (", 1)          # (a note in brackets: its own line)
            lines = [g.small.render(parts[0], True, (255, 255, 255))]
            if len(parts) > 1:
                lines.append(g.small.render("(" + parts[1], True, (190, 200, 235)))
            lh = lines[0].get_height()
            box = pygame.Rect(0, 0, max(t.get_width() for t in lines) + 14,
                              lh * len(lines) + 8)
            box.bottomleft = (min(max(4, mx - 20), W - box.w - 4), FLOOR - 4)
            pygame.draw.rect(s, (20, 24, 50), box, border_radius=6)
            pygame.draw.rect(s, (255, 230, 90), box, 1, border_radius=6)
            for i, ht in enumerate(lines):
                s.blit(ht, (box.x + 7, box.y + 4 + i * lh))

        # top bar
        pygame.draw.rect(s, (14, 16, 36), (0, 0, W, CEIL))
        pygame.draw.line(s, (60, 68, 120), (0, CEIL - 1), (W, CEIL - 1), 1)
        mode_name = self.data.start_mode.upper()
        self.draw_button(TOP_BUTTONS["back"], "BACK")
        self.draw_button(TOP_BUTTONS["save"], "SAVE" + ("*" if self.dirty else ""))
        nm = self.data.name if len(self.data.name) <= 13 else self.data.name[:12] + "..."
        self.draw_button(TOP_BUTTONS["name"], nm)
        self.draw_button(TOP_BUTTONS["desc"], "DESC", active=bool(self.data.description),
                         color=(255, 230, 90))
        self.draw_button(TOP_BUTTONS["start"], "START: " + mode_name)
        self.draw_button(TOP_BUTTONS["music"], "SONGS", active=bool(self.data.music),
                         color=(255, 150, 230))
        self.draw_button(TOP_BUTTONS["group"], "GROUP %s" % (self.group or "-"),
                         active=bool(self.group), color=(255, 230, 90))
        self.draw_button(TOP_BUTTONS["layer"], {"bg": "LAYER BG", "fg": "LAYER FG"}.get(
            self.layer, "LAYER"), active=self.layer in DECO_LAYERS, color=(255, 230, 90),
            font=self.game.micro if self.layer in DECO_LAYERS else None)
        self.draw_button(TOP_BUTTONS["play"], "PLAY", color=(90, 230, 120))
        self.draw_button(TOP_BUTTONS["here"], "PLAY HERE", color=(90, 230, 120))
        self.draw_button(TOP_BUTTONS["invis"], "INVIS", active=self.invis,
                         color=(255, 230, 90))

        if self.toast_t > 0:
            t = g.font.render(self.toast, True, (255, 255, 255))
            box = pygame.Rect(0, 0, t.get_width() + 24, 34)
            box.midtop = (W // 2, CEIL + 8)
            pygame.draw.rect(s, (20, 24, 50), box, border_radius=8)
            pygame.draw.rect(s, (255, 230, 90), box, 2, border_radius=8)
            s.blit(t, (box.x + 12, box.y + 8))

        if self.modal == "props":
            self.draw_props()
        elif self.modal == "songs":
            self.draw_songs()
        elif self.modal == "color":
            self.draw_color_editor()
        elif self.modal:
            self.draw_text_modal()

    def draw_veil(self):
        veil = pygame.Surface((W, H), pygame.SRCALPHA)
        veil.fill((0, 0, 0, 170))
        self.game.screen.blit(veil, (0, 0))

    def draw_text_modal(self):
        g = self.game
        s = g.screen
        self.draw_veil()
        box = pygame.Rect(0, 0, 520, 186 if self.modal == "text" else 150)
        box.center = (W // 2, H // 2)
        pygame.draw.rect(s, (20, 24, 50), box, border_radius=12)
        pygame.draw.rect(s, (255, 230, 90), box, 3, border_radius=12)
        if self.modal == "text":                  # size + in front / behind the player
            opt = "Size: %gx  (UP/DOWN)      %s  (TAB)" % (
                self.modal_size, "In FRONT of the player" if self.modal_front
                else "Behind the player")
            s.blit(g.small.render(opt, True, (255, 230, 150)), (box.x + 24, box.y + 150))
        title = {"save": "Name your level", "rename": "Rename level",
                 "desc": "Describe your level", "text": "Text box",
                 "group": "Group for new objects (0 = none)"}[self.modal]
        s.blit(g.mid.render(title, True, (255, 255, 255)), (box.x + 24, box.y + 18))
        field = pygame.Rect(box.x + 24, box.y + 66, box.w - 48, 40)
        pygame.draw.rect(s, (8, 8, 20), field, border_radius=6)
        cursor = "|" if (pygame.time.get_ticks() // 450) % 2 == 0 else ""
        font = g.font if self.modal in ("desc", "text") else g.mid
        shown = self.modal_text
        while shown and font.size(shown + cursor)[0] > field.w - 20:
            shown = shown[1:]                    # long text scrolls: show the end
        img = font.render(shown + cursor, True, (255, 255, 255))
        s.blit(img, (field.x + 10, field.centery - img.get_height() // 2))
        limit = {"desc": DESC_MAX, "text": TEXT_MAX}.get(self.modal)
        if limit:
            cnt = g.small.render("%d/%d" % (len(self.modal_text), limit), True,
                                 (150, 160, 200))
            s.blit(cnt, (box.right - cnt.get_width() - 24, box.y + 24))
        hint = "ENTER to confirm    ESC to cancel"
        if self.modal == "text":
            hint = "ENTER to confirm (empty removes it)    ESC to cancel"
        s.blit(g.small.render(hint, True, (150, 160, 200)), (box.x + 24, box.y + 116))

    def draw_props(self):
        g = self.game
        s = g.screen
        f = self.form
        self.draw_veil()
        box, rows = self.props_geom()
        cfg = f["cfg"]
        colr = TRIG_COLOR[cfg["type"]]
        pygame.draw.rect(s, (20, 24, 50), box, border_radius=12)
        pygame.draw.rect(s, colr, box, 3, border_radius=12)
        title = TRIG_TITLE[cfg["type"]]
        s.blit(g.mid.render(title, True, (255, 255, 255)), (box.x + 24, box.y + 16))
        mx, my = pygame.mouse.get_pos()
        dr = self.props_delete_rect()
        self.draw_button(dr, "RESET" if f.get("cells") is not None else "DELETE",
                         active=dr.collidepoint((mx, my)), color=(255, 90, 90))
        for i, ((key, label, kind, ext), (r, minus, plus)) in enumerate(
                zip(trigger_fields(cfg), rows)):
            on = i == f["sel"]
            pygame.draw.rect(s, (40, 46, 90) if on else (16, 19, 42), r, border_radius=6)
            pygame.draw.rect(s, colr if on else (60, 68, 120), r, 2, border_radius=6)
            s.blit(g.font.render(label, True, (255, 255, 255)), (r.x + 12, r.y + 8))
            if kind == "choice":
                val = dict(ext).get(cfg[key], str(cfg[key]))
            elif on and f["typing"]:
                val = f["typing"] + ("|" if (pygame.time.get_ticks() // 450) % 2 == 0 else "")
            else:
                val = "%g" % cfg[key]
            vt = g.font.render(val, True, colr)
            s.blit(vt, ((minus.right + plus.left) // 2 - vt.get_width() // 2, r.y + 8))
            for b, sym in ((minus, "<" if kind == "choice" else "-"),
                           (plus, ">" if kind == "choice" else "+")):
                hov = b.collidepoint((mx, my))
                pygame.draw.rect(s, (60, 66, 120) if hov else (28, 32, 66), b, border_radius=5)
                st = g.font.render(sym, True, (255, 255, 255))
                s.blit(st, (b.centerx - st.get_width() // 2, b.centery - st.get_height() // 2))
        hint = ("UP/DOWN pick   LEFT/RIGHT change   type a number   "
                "ENTER ok   DELETE remove   ESC cancel")
        ht = g.tiny.render(hint, True, (150, 160, 200))
        s.blit(ht, (box.centerx - ht.get_width() // 2, box.bottom - 26))


# --------------------------------------------------------------------------
# Game
# --------------------------------------------------------------------------
FS_BUTTON = pygame.Rect(W - 46, 5, 40, 30)      # fullscreen button (menus + editor)
PAUSE_BUTTON = pygame.Rect(12, 44, 30, 28)      # pause button while playing


class CachedFont:
    """A pygame font that remembers what it has drawn: most text on screen is the same
    every frame, and drawing letters is slow (very slow in the web version)."""

    def __init__(self, size):
        self._font = pygame.font.Font(None, size)
        self._done = {}

    def render(self, text, antialias, color, background=None):
        key = (text, antialias, tuple(color) if not isinstance(color, str) else color,
               None if background is None else tuple(background))
        surf = self._done.get(key)
        if surf is None:
            if len(self._done) > 800:              # (changing text: start over now and then)
                self._done.clear()
            surf = (self._font.render(text, antialias, color) if background is None
                    else self._font.render(text, antialias, color, background))
            self._done[key] = surf
        return surf

    def __getattr__(self, name):                   # size(), get_height(), ...
        return getattr(self._font, name)


def make_display(fullscreen):
    """Window drawn at a fixed 960x540 and scaled (letterboxed) to the window or
    screen; pygame.SCALED also translates mouse positions for us."""
    flags = pygame.SCALED | pygame.RESIZABLE
    if fullscreen:
        flags |= pygame.FULLSCREEN
    try:
        return pygame.display.set_mode((W, H), flags)
    except pygame.error:                       # very old / unusual setups
        return pygame.display.set_mode((W, H))


VISIBLE_CARDS = 5
TAB_NAMES = ["Levels", "Your Levels", "Downloaded Levels", "All Levels", "Ranks", "Online"]
DOWNLOADED_TAB = 2
RANKS_TAB = 4
ONLINE_TAB = 5
# sections inside the Online tab
ONLINE_SECTIONS = [("browse", "BROWSE"), ("recent", "NEWEST 20"), ("search", "SEARCH")]
# the Online tab's difficulty checklist: every rating, and how to sort
DIFF_CHECKS = DIFF_ORDER + ["UNRATED"]
DIFF_SORTS = [("all", "NORMAL"), ("easy_first", "EASIEST"), ("hard_first", "HARDEST")]
RECENT_COUNT = 20
CARD_H, CARD_GAP, CARD_TOP, CARD_X, CARD_W = 68, 8, 104, 50, 860
HOME_BUTTONS = [("PLAY", (90, 230, 120)), ("BUILD LEVELS", (120, 200, 255)),
                ("SKINS", (120, 255, 220)), ("EVENTS", (255, 200, 120)),
                ("SONGS", (255, 150, 230)),
                ("SETTINGS", (255, 210, 90)), ("QUIT", (220, 120, 150))]
SETTING_INFO = [
    ("account", "Account", "Your account name goes on levels you export: \"[Level] by [you]\""),
    ("merge_guest", "Bring in Guest progress", "Copy your progress from before accounts into "
                                                "this account (nothing is lost)"),
    ("default_practice", "Default game mode", "Mode a level starts in (P still switches it)"),
    ("wave_hold", "Wave controls", "CLICK: each click switches direction   HOLD: hold to go up"),
    ("wave_anim", "Wave animation", "The wave turns smoothly for a moment (0.5 s) when it "
                                    "switches direction"),
    ("music", "Music", "Play the songs attached to levels"),
    ("noclip", "Noclip", "Pass through everything and never die"),
    ("warp", "Level warping", "Number keys 1-9 jump to checkpoints (1 = the second one; "
                              "R restarts)"),
    ("hitboxes", "Show hitboxes", "Draw player and hazard hitboxes (H toggles it in a level)"),
    ("fps", "Show FPS", "Display the current frame rate in the bottom-right corner"),
    ("fullscreen", "Fullscreen", "F11, Alt+Enter or Ctrl/Cmd+F from anywhere"),
]
SETTING_DEFAULTS = {"accounts_folder": "", "default_practice": False, "wave_hold": False,
                    "wave_anim": True,
                    "music": True, "noclip": False, "warp": False, "hitboxes": False,
                    "fps": False, "fullscreen": False}
USERNAME_MAX = 20


# The level info screen's difficulty faces: colour and name for each rating.
FACE_LOOK = {"AUTO": ((120, 200, 255), "Auto"), "TEST": ((170, 175, 200), "Test"),
             "EASY": ((40, 225, 60), "Easy"), "NORMAL": ((255, 238, 40), "Normal"),
             "HARD": ((255, 152, 20), "Hard"), "INSANE": ((255, 70, 70), "Insane"),
             "DEMON": ((235, 45, 45), "Demon"), "": ((150, 152, 175), "Unrated"),
             # (what kind of demon - players vote on these for a level rated DEMON)
             "EASY_DEMON": ((40, 225, 60), "Easy Demon"),
             "NORMAL_DEMON": ((255, 238, 40), "Normal Demon"),
             "HARD_DEMON": ((240, 50, 45), "Hard Demon"),
             "INSANE_DEMON": ((160, 18, 28), "Insane Demon")}
VOTE_DIFFS = ["EASY", "NORMAL", "HARD", "INSANE", "DEMON"]   # what players can vote for
DEMON_VOTES = ["EASY_DEMON", "NORMAL_DEMON", "HARD_DEMON", "INSANE_DEMON"]  # (on a demon)


def draw_face(s, center, r, diff):
    """A silly face for a difficulty (r = radius)."""
    col = FACE_LOOK.get(diff, FACE_LOOK[""])[0]
    cx, cy = center
    u = r / 40.0
    k = (0, 0, 0)
    w = max(2, round(4 * u))
    P = lambda x, y: (round(cx + x * u), round(cy + y * u))
    tier = DEMON_VOTES.index(diff) if diff in DEMON_VOTES else None
    if diff == "DEMON" or tier is not None:  # horns, behind the head
        horn = (150, 20, 30)
        for sx in (-1, 1):
            tip = [P(sx * 22, -30), P(sx * 46, -58), P(sx * 36, -22)]
            pygame.draw.polygon(s, horn, tip)
            pygame.draw.polygon(s, (70, 10, 20), tip, max(1, round(1.5 * u)))
    pygame.draw.circle(s, col, center, r)
    pygame.draw.circle(s, (70, 70, 110), center, r, max(1, round(1.5 * u)))

    def eyes(y=-12):
        for x in (-14, 10):
            pygame.draw.rect(s, k, (*P(x, y - 2), max(2, round(5 * u)), max(2, round(5 * u))))
    if diff == "EASY":                       # tall eyes, big open grin
        for x in (-6, 5):
            pygame.draw.rect(s, k, (*P(x, -32), max(2, round(4 * u)), round(26 * u)))
        pygame.draw.rect(s, k, (*P(-21, 0), round(42 * u), round(34 * u)), w,
                         border_bottom_left_radius=round(17 * u),
                         border_bottom_right_radius=round(17 * u))
    elif diff == "NORMAL":                   # smile
        eyes()
        pygame.draw.arc(s, k, (*P(-30, -24), round(60 * u), round(40 * u)), 3.5, 5.92, w)
    elif diff == "HARD":                     # flat mouth
        eyes()
        pygame.draw.line(s, k, P(-26, 7), P(26, 7), w)
    elif diff == "INSANE":                   # frown
        eyes()
        pygame.draw.arc(s, k, (*P(-30, 0), round(60 * u), round(40 * u)), 0.36, 2.78, w)
    elif diff == "DEMON":                    # horns, angry brows, glowing eyes, evil grin
        for sx in (-1, 1):
            pygame.draw.line(s, k, P(sx * 25, -24), P(sx * 7, -15), w)
            eye = [P(sx * 20, -12), P(sx * 7, -8), P(sx * 17, -3)]
            pygame.draw.polygon(s, (255, 230, 90), eye)
            pygame.draw.polygon(s, k, eye, max(1, w // 2))
        grin = [P(-26, 4), P(-14, 14), P(0, 17), P(14, 14), P(26, 4), P(14, 22),
                P(0, 25), P(-14, 22)]
        pygame.draw.polygon(s, k, grin)
        for x in (-10, 2):                   # two fangs
            pygame.draw.polygon(s, (255, 255, 255), [P(x, 14), P(x + 8, 15), P(x + 4, 21)])
    elif tier is not None:                   # a kind of demon: angrier as it gets harder
        tilt = (3, 6, 9, 12)[tier]
        for sx in (-1, 1):
            pygame.draw.line(s, k, P(sx * 25, -16 - tilt), P(sx * 7, -15), w)
            eye = [P(sx * 20, -12), P(sx * 7, -8), P(sx * 17, -3)]
            pygame.draw.polygon(s, (255, 230, 90) if tier < 3 else (255, 120, 60), eye)
            pygame.draw.polygon(s, k, eye, max(1, w // 2))
        if tier == 0:                        # a sly smirk
            pygame.draw.arc(s, k, (*P(-22, -14), round(44 * u), round(32 * u)), 3.6, 5.8, w)
        else:
            drop = (0, 6, 8, 11)[tier]
            grin = [P(-24, 5), P(-12, 13), P(0, 15), P(12, 13), P(24, 5), P(13, 15 + drop),
                    P(0, 18 + drop), P(-13, 15 + drop)]
            pygame.draw.polygon(s, k, grin)
            fangs = (-10, 2) if tier < 3 else (-16, -6, 4, 12)
            for x in fangs[:2 if tier == 1 else 4]:
                pygame.draw.polygon(s, (255, 255, 255),
                                    [P(x, 13), P(x + 7, 14), P(x + 3, 13 + drop - 1)])
    elif diff == "AUTO":                     # asleep - it plays itself
        for x in (-18, 6):
            pygame.draw.line(s, k, P(x, -10), P(x + 12, -10), w)
        pygame.draw.circle(s, k, P(0, 14), max(3, round(6 * u)), max(1, w - 1))
    else:                                    # unrated / test: puzzled
        eyes()
        pygame.draw.circle(s, k, P(2, 14), max(3, round(7 * u)), max(1, w - 1))


class Game:
    def __init__(self):
        pygame.init()
        pygame.display.set_caption("Python Dash")
        self._fs = bool((load_save().get("__settings__") or {}).get("fullscreen"))
        self.screen = make_display(self._fs)
        try:                      # remembered so leaving fullscreen can restore it
            self._default_window = None if self._fs else pygame.display.get_window_size()
        except (AttributeError, pygame.error):
            self._default_window = None
        self.clock = pygame.time.Clock()
        self.touch_seen = False      # played by touch (a phone) ...
        self.keys_seen = False       # ... or with a keyboard
        self.font = CachedFont(26)
        self.small = CachedFont(22)
        self.tiny = CachedFont(19)
        self.micro = CachedFont(17)
        self.mid = CachedFont(38)
        self.big = CachedFont(84)
        self.huge = CachedFont(150)
        self.save = load_save()
        self.state = "home"
        self.sel = 0
        self.scroll = 0
        self.items = []
        self.levels = list(LEVELS)
        self.custom = []
        self.my_page = "list"
        self.tab = 0                       # level-select tab (see TAB_NAMES)
        self.tab_lists = [[] for _ in TAB_NAMES]
        self.online = {"status": "idle"}          # online levels (fetched in the background)
        self.online_sec = "browse"                # Online tab section: browse / recent / search
        self.online_query = ""                    # what's typed in the search box
        self.online_typing = False                # typing in the search box right now
        self.online_diffs = set()                 # difficulty checklist (none = all)
        self.online_sort = "all"                  # order: all / easy_first / hard_first
        self.diff_panel = None                    # the checklist while it's open: row
        self.online_sel = {k: 0 for k, _ in ONLINE_SECTIONS}   # where you were in each one
        self.play_from_online = False             # the level being played came from Online
        self.update_prompt = None                 # "There's an update - download it?"
        self.online_seen = None                   # (Ranks tab: online list status shown)
        self.my_online = {"status": "idle"}       # MY ONLINE LEVELS (from the server)
        self.my_kind = "online"                   # ... or MY MAIN LEVELS ("main")
        self.my_online_shown = None
        self.olform = None                        # the form for changing one of them
        self.update_ok = None                     # (answered "play mine" for this file)
        self.online_songs = {"status": "idle"}    # online music
        self.hardest = {"status": "idle"}          # curated hardest-levels list from GitHub
        self.hardest_applied = False
        self.ranks_time = None                     # when the list came from GitHub
        self.ranks_reload_asked = False            # (R on the Ranks tab: say how it went)
        self.start_hardest_fetch()                 # refresh the ranks in the background
        self.repo_main = {"status": "loading"}     # main levels from the repo's main_levels/
        self.repo_main_applied = False
        run_bg(fetch_repo_main_levels, self.repo_main)
        set_custom_skins(read_skin_folder(REPO_SKINS_DIR))   # player-made skins (saved copy)
        load_cached_events()                                 # events (saved copy)...
        self.events_dl = {"status": "loading"}               # ...and the newest ones
        self.events_applied = False
        run_bg(fetch_events, self.events_dl)
        self.repo_skins = {"status": "loading"}             # ...and the repo's newest ones
        self.repo_skins_applied = False
        run_bg(fetch_repo_skins, self.repo_skins)
        self.move_old_downloads()
        self.other = []
        self.empty_lines = []
        self.confirm_del = None
        self.editor = None
        self.level = None
        self.level_idx = 0
        self.player = Player()
        self.practice = True
        self.settings = dict(SETTING_DEFAULTS)
        saved = self.save.get("__settings__")
        if isinstance(saved, dict):
            for k, v in SETTING_DEFAULTS.items():
                if k in saved:
                    self.settings[k] = (str(saved[k])[:1000] if isinstance(v, str)
                                        else bool(saved[k]))
        self.practice = self.settings["default_practice"]
        if isinstance(saved, dict) and "username" in saved:     # old usernames are gone:
            saved.pop("username", None)                         # everyone uses accounts now
            self.save_settings()
        self.acc_root = online_root(SHARED_DIR)      # None = not in an online folder
        self.known_salts = {}
        if self.acc_root:
            self.migrate_accounts()
            self.accounts = load_accounts(self.acc_root)
        else:                                        # no online folder: no accounts
            self.accounts = {"users": {}, "current": None}
        self.account = None          # display name of the signed-in account (None = guest)
        self.server_user = None      # the signed-in server account (SERVER_URL), if any
        self.acct = None             # the sign-in / sign-up form
        self.music_ok = None         # can we play sound at all? (decided on first use)
        self.music_on = None         # path of the song that is playing
        self.songs_asked = set()     # songs already looked for in the repo this session
        self.fetch_online_songs()    # (what's in the repo's music folder, for sharing)
        self.song_arrived = None     # (level, path) when a missing song has downloaded
        sk = self.save.get("__skins__")
        self.skins = dict(sk) if isinstance(sk, dict) else {}     # mode -> skin id
        self.server_pull = None      # progress being fetched from the server
        cur = self.accounts.get("current")
        u = self.accounts["users"].get(cur) if cur else None
        sess = saved_server_session() if SERVER_ON else None
        if sess:
            self.load_profile(sess)  # stay signed in to the server account
        elif u and u.get("salt") in self.known_salts.get(cur, {u.get("salt")}):
            self.load_profile(u)     # stay signed in between sessions
        elif cur:
            store_current(None)      # not that account any more: sign in again
        self.check_top1()            # (keeps the Crown if you beat the Top 1 earlier)
        self.skin_mode = 0           # SKINS screen: which game-mode tab
        self.skin_type = 0           # SKINS screen: highlighted skin type ...
        self.skin_color = 0          # ... and colour
        self.ocean = None            # cached underwater gradient
        self.sea = None              # cached open-ocean gradient
        self.city = None             # cached night sky + skyline layers
        self.cave = None             # cached crystal cavern layers
        self.vault = None            # cached gold vault layers
        self.hitbox_queue = []       # hitboxes to draw on top of the level this frame
        self.portal_icons = {}       # (mode, skin id) -> small sprite shown in mode portals
        self.yard = None             # cached backyard layers
        self.surface_bits = None     # cached water-surface gradients
        self.palette = list(DEFAULT_PALETTE)   # colour slots of the level being drawn
        self.camy = 0.0              # vertical camera: added to world y to get screen y
        self.view_ceil = CEIL        # world y of the ceiling being drawn
        self.tints = {}              # group -> (rgb, amount) from pulse triggers
        self.paused = False
        self.pause_sel = 0
        self.settings_return = "home"
        self.assisted = False        # this attempt used noclip, warping or practice mode
        self.toast, self.toast_t = "", 0
        if getattr(self, "startup_note", None):
            self.say(self.startup_note)
        self.playtest = False
        self.playtest_sec = 0
        self.playtest_x = None
        self.attempt = 1
        self.cp_section = 0
        self.twin = None             # dual mode's second player (symmetry portals)
        self.killer = None           # ("twin" while the second player moves)
        self.dead_timer = 0
        self.finished = False
        self.input_lock = False
        self.particles = []
        self.menu_t = 0
        self._mode_cache = {}
        self.bg = list(BG["cube"])
        self.accent = list(ACCENT["cube"])

    # ---- settings ------------------------------------------------------------------
    @property
    def noclip(self):
        return self.settings["noclip"]

    @noclip.setter
    def noclip(self, v):
        self.settings["noclip"] = bool(v)

    @property
    def show_hitboxes(self):
        return self.settings["hitboxes"]

    @show_hitboxes.setter
    def show_hitboxes(self, v):
        self.settings["hitboxes"] = bool(v)

    def save_settings(self):
        """Settings belong to this computer, not to an account: they live in the guest file."""
        guest = load_save()
        guest["__settings__"] = dict(self.settings)
        write_save_file(SAVE_PATH, guest)
        if _save_target[0] == SAVE_PATH:
            self.save["__settings__"] = dict(self.settings)

    # ---- accounts ----------------------------------------------------------------------
    def load_profile(self, user):
        """Switch progress (best %, coins, skins, unlocks) to an account, or to the guest."""
        _sync.stop()
        self.server_pull = None
        self.server_user = user if (user and user.get("server")) else None
        if user:
            _save_target[0] = account_save_path(user, self.acc_root)
            self.save = load_save_file(_save_target[0]) or {}
            self.account = user["name"]
        else:
            _save_target[0] = SAVE_PATH
            self.save = load_save()
            self.account = None
        sk = self.save.get("__skins__")
        self.skins = dict(sk) if isinstance(sk, dict) else {}
        if user and user.get("server"):
            _sync.start(user["token"])
            self.server_pull = {"status": "loading",       # get the server's copy
                                "url": user.get("url") or SERVER_URLS[0]}
            run_bg(self.pull_progress, self.server_pull, user["token"])
        if user:
            self.grant_verified(user)

    @staticmethod
    def pull_progress(out, token):
        try:
            reply = server_call("GET", "/api/progress", token=token)
            out["progress"] = reply.get("progress") if isinstance(
                reply.get("progress"), dict) else {}
            out["status"] = "ok"
        except ServerError as ex:
            # Only the server the account signed in on can say the sign-in ran out (a
            # backup server doesn't know it: keep playing, progress syncs later).
            out["status"] = "denied" if (ex.status == 401 and ex.server == out.get("url")) \
                else "error"

    def server_sync_update(self):
        """Called every frame: fold progress from the server into this computer's copy."""
        if save_notes:                          # a save was edited outside the game
            self.say(save_notes.pop(0))
        pull = self.server_pull
        if pull and pull["status"] != "loading":
            self.server_pull = None
            if pull["status"] == "ok" and self.server_user:
                merge_progress(self.save, pull["progress"])
                write_save(self.save)                   # (and send the merged copy back)
                sk = self.save.get("__skins__")
                self.skins = dict(sk) if isinstance(sk, dict) else self.skins
                self.check_top1()
            elif pull["status"] == "denied" and self.server_user:
                self.sign_out()
                self.say("Your sign-in ran out - please sign in again")
        merged = _sync.merged
        if merged is not None and self.server_user:
            _sync.merged = None
            before = json.dumps(self.save, sort_keys=True)
            merge_progress(self.save, {k: v for k, v in merged.items() if k != "__skins__"})
            if json.dumps(self.save, sort_keys=True) != before:   # (beaten on another PC)
                write_save_file(_save_target[0], self.save)
                self.check_top1()

    def grant_verified(self, user):
        """Give 100 percent on levels this account beat before they were added to the game."""
        changed = False
        for key, who in VERIFIED_COMPLETIONS.items():
            if account_key(user["name"]) in {account_key(w) for w in who}:
                if self.save.get(key, 0) < 100:
                    self.save[key] = 100
                    changed = True
        if changed:
            write_save(self.save)

    # ---- main levels (admin) ----------------------------------------------------------
    def is_admin(self):
        return bool(self.account) and account_key(self.account) in ADMIN_ACCOUNTS

    @staticmethod
    def main_meta():
        try:
            with open(MAIN_META) as f:
                m = json.load(f)
            return m if isinstance(m, dict) else {}
        except Exception:
            return {}

    def builtin_levels(self, include_hidden=False):
        """The built-in levels as main levels, with AugmentedMagic's changes applied
        (new name, new difficulty, hidden).  Progress keys never change, so renaming a
        level keeps everyone's best % and coins."""
        meta = self.main_meta()
        out = []
        for d in LEVELS:
            o = meta.get("builtin:" + d.name)
            o = o if isinstance(o, dict) else {}
            if o.get("hidden") and not include_hidden:
                continue
            c = copy.copy(d)
            c.base_name = d.name
            c.hidden = bool(o.get("hidden"))
            base, kind = parse_difficulty(o.get("difficulty"))
            if base in MAIN_DIFFICULTIES:
                c.difficulty, c.demon = base, kind
            if o.get("name"):
                c.name = str(o["name"])[:NAME_MAX]
                c.title = c.name
            if d.name in TOP_DEMONS:
                c.title = "#%d  %s" % (TOP_DEMONS.index(d.name) + 1, c.name)
            out.append(c)
        return out

    def load_main_levels(self):
        """Main levels: level files in the main levels folder that have been set up, and
        the ones in the repo's main_levels/ folder."""
        meta = self.main_meta()
        try:
            with open(REPO_MAIN_META) as f:
                repo_meta = json.load(f)
        except Exception:
            repo_meta = {}
        out = []
        local = load_custom_levels(MAIN_DIR)
        have = {os.path.basename(d.path) for d in local}
        sources = [(d, meta) for d in local] + [
            (d, repo_meta if isinstance(repo_meta, dict) else {})
            for d in load_custom_levels(REPO_MAIN_DIR)
            if os.path.basename(d.path) not in have]
        for data, meta in sources:
            fn = os.path.basename(data.path)
            info = meta.get(fn)
            base, kind = parse_difficulty(info.get("difficulty")
                                          if isinstance(info, dict) else "")
            if not isinstance(info, dict) or base not in MAIN_DIFFICULTIES:
                continue                       # not set up yet
            data.name = str(info.get("name") or data.name)[:NAME_MAX]
            by = ("  -  by " + data.author) if data.author else ""
            ld = LevelDef(data.name, base,
                          (data.description or "%d objects" % data.object_count()) + by,
                          lambda lv, dd=data: dd.build(lv))
            ld.path = data.path
            ld.author = data.author
            ld.demon = kind if base == "DEMON" else ""
            ld.key = "main:" + fn
            ld.base_name = ld.name
            ld.event = str(info.get("event") or "")       # an event's level (hidden until
            try:                               # "coins_needed": locked until you have    it starts)
                ld.need_coins = max(0, int(info.get("coins_needed") or 0))   # that many
            except (TypeError, ValueError):    # main-level coins (like Golden Vault)
                ld.need_coins = 0
            if ld.name in TOP_DEMONS:
                ld.title = "#%d  %s" % (TOP_DEMONS.index(ld.name) + 1, ld.name)
            out.append(ld)
        return out

    def go_admin(self, sel=0):
        """The MAIN LEVELS screen (mods only)."""
        if not self.is_admin():
            self.go_home()
            return
        os.makedirs(MAIN_DIR, exist_ok=True)
        meta = self.main_meta()
        items = [{"type": "admin_folder", "name": "+ OPEN MAIN LEVELS FOLDER",
                  "sub": "Drop level .json files in it (or drag them onto this window)",
                  "tag": "FOLDER", "col": (90, 230, 120), "modes": [], "best": None}]
        headers = 1
        if SUBMIT_DIR:
            try:
                waiting = len([f for f in os.listdir(SUBMIT_DIR) if f.lower().endswith(".json")])
            except OSError:
                waiting = 0
            items.append({"type": "submit_folder",
                          "name": "+ OPEN UPLOADS FOLDER (%d waiting)" % waiting,
                          "sub": "Levels players uploaded from the game - review one, then drop "
                                 "it into the main levels folder above to add it",
                          "tag": "UPLOADS", "col": (120, 200, 255), "modes": [], "best": None})
            headers += 1
        for d in self.builtin_levels(include_hidden=True):
            items.append({"type": "admin_builtin", "level": d, "name": d.title,
                          "sub": ("Built-in level  -  HIDDEN from the level list" if d.hidden
                                  else "Built-in level") + (
                              "  (was %s)" % d.base_name if d.name != d.base_name else ""),
                          "tag": "HIDDEN" if d.hidden else d.difficulty,
                          "col": (150, 155, 185) if d.hidden else DIFF_COLOR[d.difficulty],
                          "modes": self.level_modes(d), "best": None})
        for data in load_custom_levels(MAIN_DIR):
            fn = os.path.basename(data.path)
            info = meta.get(fn) if isinstance(meta.get(fn), dict) else {}
            diff, kind = parse_difficulty(info.get("difficulty"))
            ready = diff in MAIN_DIFFICULTIES
            items.append({"type": "admin_level", "file": fn, "data": data,
                          "name": str(info.get("name") or data.name) if ready else data.name,
                          "sub": ("Main level  -  " + fn) if ready
                          else "Not set up yet  -  ENTER to pick its name and difficulty",
                          "tag": difficulty_label(diff, kind) if ready else "NEEDS SETUP",
                          "col": DIFF_COLOR[diff] if ready else (255, 160, 90),
                          "modes": data.mode_list(), "best": None})
        self.admin_files = len(items) - headers
        self.admin_scan = 0
        self.set_list("admin", items, min(sel, len(items) - 1))

    def admin_import(self, path):
        """A level file dropped on the window while on the MAIN LEVELS screen."""
        try:
            with open(path) as f:
                LevelData.from_json(json.load(f))          # make sure it's a real level
            os.makedirs(MAIN_DIR, exist_ok=True)
            dest = unique_level_path(os.path.splitext(os.path.basename(path))[0], MAIN_DIR)
            with open(path, "rb") as src, open(dest, "wb") as out:
                out.write(src.read())
        except Exception:
            self.say("That isn't a level file")
            return
        self.go_admin(len(self.items))
        self.say("Added - now pick its name and difficulty")

    def open_main_setup(self, it):
        if it["type"] == "admin_builtin":
            d = it["level"]
            self.msetup = {"key": "builtin:" + d.base_name, "builtin": True, "name": d.name,
                           "diff": d.difficulty, "hidden": d.hidden, "sel": 0, "err": "",
                           "label": "built-in level: " + d.base_name}
        else:
            info = self.main_meta().get(it["file"]) or {}
            diff = parse_difficulty(info.get("difficulty"))[0]
            diff = diff if diff in MAIN_DIFFICULTIES else "HARD"
            self.msetup = {"key": it["file"], "file": it["file"], "builtin": False,
                           "name": str(info.get("name") or it["data"].name), "diff": diff,
                           "hidden": False, "sel": 0, "err": "", "label": "file: " + it["file"]}
        self.state = "mainsetup"

    def msetup_geom(self):
        box = pygame.Rect(0, 0, 680, 330)
        box.center = (W // 2, H // 2 + 20)
        name = pygame.Rect(box.x + 30, box.y + 92, box.w - 60, 42)
        step = (box.w - 60) // len(MAIN_DIFFICULTIES)
        diffs = [pygame.Rect(box.x + 30 + i * step, box.y + 180, step - 6, 40)
                 for i in range(len(MAIN_DIFFICULTIES))]
        btns = {"save": pygame.Rect(box.x + 30, box.bottom - 62, 190, 42),
                "remove": pygame.Rect(box.x + 232, box.bottom - 62, 190, 42),
                "back": pygame.Rect(box.right - 150, box.bottom - 62, 120, 42)}
        return box, name, diffs, btns

    def msetup_save(self):
        m = self.msetup
        name = " ".join(m["name"].split())
        if not name:
            m["err"] = "Give the level a name"
            return
        meta = self.main_meta()
        meta[m["key"]] = {"name": name[:NAME_MAX], "difficulty": m["diff"]}
        if m["builtin"] and m["hidden"]:
            meta[m["key"]]["hidden"] = True
        os.makedirs(MAIN_DIR, exist_ok=True)
        write_json(MAIN_META, meta)
        self.say("%s is now a main level (%s)" % (name, m["diff"]))
        self.go_admin()

    def msetup_remove(self):
        """Take a level out of the main levels (deletes its copy in the folder).
        Built-in levels can't be deleted - they're hidden from the list instead."""
        m = self.msetup
        meta = self.main_meta()
        if m["builtin"]:
            o = dict(meta.get(m["key"]) or {})
            o["hidden"] = not m["hidden"]
            meta[m["key"]] = o
            os.makedirs(MAIN_DIR, exist_ok=True)
            write_json(MAIN_META, meta)
            self.say(("%s is hidden from the level list" if o["hidden"]
                      else "%s is back in the level list") % m["name"])
            self.go_admin()
            return
        meta.pop(m["file"], None)
        write_json(MAIN_META, meta)
        try:
            os.remove(os.path.join(MAIN_DIR, m["file"]))
        except OSError:
            pass
        self.say("Removed from the main levels")
        self.go_admin()

    def msetup_event(self, e):
        m = self.msetup
        box, name, diffs, btns = self.msetup_geom()
        if e.type == pygame.MOUSEBUTTONDOWN and e.button == 1:
            if name.collidepoint(e.pos):
                m["sel"] = 0
            for i, r in enumerate(diffs):
                if r.collidepoint(e.pos):
                    m["diff"], m["sel"] = MAIN_DIFFICULTIES[i], 1
            if btns["save"].collidepoint(e.pos):
                self.msetup_save()
            elif btns["remove"].collidepoint(e.pos):
                self.msetup_remove()
            elif btns["back"].collidepoint(e.pos):
                self.go_admin()
            return
        if e.type != pygame.KEYDOWN:
            return
        k = e.key
        cmd = e.mod & (pygame.KMOD_CTRL | pygame.KMOD_META)
        if k == pygame.K_ESCAPE:
            self.go_admin()
        elif k in (pygame.K_RETURN, pygame.K_KP_ENTER):
            self.msetup_save()
        elif k in (pygame.K_TAB, pygame.K_UP, pygame.K_DOWN):
            m["sel"] = 1 - m["sel"]
        elif m["sel"] == 1 and k in (pygame.K_LEFT, pygame.K_RIGHT, pygame.K_a, pygame.K_d):
            i = MAIN_DIFFICULTIES.index(m["diff"])
            d = -1 if k in (pygame.K_LEFT, pygame.K_a) else 1
            m["diff"] = MAIN_DIFFICULTIES[(i + d) % len(MAIN_DIFFICULTIES)]
        elif m["sel"] == 0:
            if k == pygame.K_BACKSPACE:
                m["name"] = m["name"][:-1]
            elif cmd and k == pygame.K_v:
                m["name"] = (m["name"] + self.clipboard_text())[:NAME_MAX]
            elif e.unicode and e.unicode.isprintable() and not cmd and len(m["name"]) < NAME_MAX:
                m["name"] += e.unicode
                m["err"] = ""

    def draw_msetup(self):
        s = self.screen
        m = self.msetup
        self.draw_menu_bg()
        t = self.big.render("MAIN LEVEL", True, (255, 255, 255))
        s.blit(t, (W // 2 - t.get_width() // 2, 14))
        box, name, diffs, btns = self.msetup_geom()
        pygame.draw.rect(s, (20, 24, 50), box, border_radius=14)
        pygame.draw.rect(s, DIFF_COLOR[m["diff"]], box, 3, border_radius=14)
        st = self.small.render(m["label"], True, (150, 160, 200))
        s.blit(st, (box.centerx - st.get_width() // 2, box.y + 16))
        if m["err"]:
            et = self.font.render(m["err"], True, (255, 110, 110))
            s.blit(et, (box.centerx - et.get_width() // 2, box.y + 38))
        s.blit(self.font.render("Name", True, (220, 225, 245)), (name.x, name.y - 24))
        pygame.draw.rect(s, (8, 8, 20), name, border_radius=8)
        pygame.draw.rect(s, (255, 230, 90) if m["sel"] == 0 else (60, 68, 120), name, 2,
                         border_radius=8)
        cursor = "|" if m["sel"] == 0 and (pygame.time.get_ticks() // 450) % 2 == 0 else ""
        img = self.mid.render(m["name"] + cursor, True, (255, 255, 255))
        s.blit(img, (name.x + 12, name.centery - img.get_height() // 2))
        s.blit(self.font.render("Difficulty", True, (220, 225, 245)),
               (diffs[0].x, diffs[0].y - 24))
        mx, my = pygame.mouse.get_pos()
        for r, d in zip(diffs, MAIN_DIFFICULTIES):
            on = d == m["diff"]
            col = DIFF_COLOR[d]
            pygame.draw.rect(s, (40, 46, 90) if on else (16, 19, 42), r, border_radius=8)
            pygame.draw.rect(s, col if (on or r.collidepoint((mx, my))) else (60, 68, 120), r,
                             3 if on else 2, border_radius=8)
            tt = self.font.render(d, True, col)
            s.blit(tt, (r.centerx - tt.get_width() // 2, r.centery - tt.get_height() // 2))
        if m["sel"] == 1:
            r = diffs[MAIN_DIFFICULTIES.index(m["diff"])]
            pygame.draw.rect(s, (255, 230, 90), r.inflate(8, 8), 2, border_radius=10)
        rlabel = ("SHOW" if m["hidden"] else "HIDE") if m["builtin"] else "REMOVE"
        for key, label, col in (("save", "SAVE", (90, 230, 120)),
                                ("remove", rlabel, (255, 110, 110)),
                                ("back", "BACK", (200, 205, 230))):
            r = btns[key]
            hov = r.collidepoint((mx, my))
            pygame.draw.rect(s, (34, 40, 80) if hov else (16, 19, 42), r, border_radius=10)
            pygame.draw.rect(s, col, r, 3 if hov else 2, border_radius=10)
            tt = self.font.render(label, True, col)
            s.blit(tt, (r.centerx - tt.get_width() // 2, r.centery - tt.get_height() // 2))
        h = self.small.render("type the name   TAB: name / difficulty   LEFT/RIGHT: difficulty"
                              "   ENTER: save   ESC: back", True, (130, 140, 180))
        s.blit(h, (W // 2 - h.get_width() // 2, H - 24))
        self.present()

    @staticmethod
    def guest_progress():
        """The Guest save's progress entries (best %, coins, skins, unlocks)."""
        guest = load_save()
        return {k: v for k, v in guest.items() if k != "__settings__" and v}

    def merge_guest(self):
        """Copy Guest progress into the signed-in account, keeping the best of both."""
        if not self.account:
            return
        guest = self.guest_progress()
        levels = coins = 0
        for k, v in guest.items():
            if k == "__unlocks__" and isinstance(v, dict):
                u = dict(self.save.get("__unlocks__") or {})
                for name, on in v.items():
                    u[name] = bool(u.get(name)) or bool(on)
                self.save["__unlocks__"] = u
            elif k == "__skins__" and isinstance(v, dict):
                mine = dict(self.save.get("__skins__") or {})
                for m, sid in v.items():
                    mine.setdefault(m, sid)          # keep skins you already picked here
                self.save["__skins__"] = mine
                self.skins = dict(mine)
            elif k.endswith("#coins") and isinstance(v, list):
                have = {tuple(c) for c in self.save.get(k, [])}
                new = have | {tuple(c) for c in v}
                coins += len(new) - len(have)
                self.save[k] = sorted(list(c) for c in new)
            elif isinstance(v, (int, float)) and not k.startswith("__"):
                if v > self.save.get(k, 0):
                    self.save[k] = v
                    levels += 1
        write_save(self.save)
        self.check_top1()
        self.say("Guest progress added to %s: %d level%s improved, %d coin%s" % (
            self.account, levels, "" if levels == 1 else "s", coins, "" if coins == 1 else "s"))

    def sign_in(self, user):
        self.load_profile(user)
        if user.get("server"):
            store_server_session(user)
            self.accounts["current"] = None
            store_current(None)
        else:
            self.accounts["current"] = account_key(user["name"])
            store_current(self.accounts["current"])
        self.check_top1()

    def sign_out(self):
        name = self.account
        user = self.server_user
        self.load_profile(None)
        self.accounts["current"] = None
        store_current(None)
        if user:
            store_server_session(None)
            run_bg(lambda: self._quiet_logout(user["token"]))
        if name:
            self.say("Signed out of %s - playing as Guest" % name)

    @staticmethod
    def _quiet_logout(token):
        try:
            server_call("POST", "/api/logout", {}, token, timeout=5)
        except ServerError:
            pass

    def open_account(self, mode, back="home"):
        if not self.acc_root and not SERVER_ON:
            self.say(self.NEED_ONLINE)
            return
        self.acct = {"mode": mode, "fields": ["", "", ""], "sel": 0, "err": "",
                     "show": False, "back": back}
        self.state = "account"

    def account_fields(self):
        return 3 if self.acct["mode"] in ("signup", "password") else 2

    def account_geom(self):
        n = self.account_fields()
        box = pygame.Rect(0, 0, 520, 170 + n * 78)
        box.center = (W // 2, H // 2 + 10)
        fields = [pygame.Rect(box.x + 30, box.y + 96 + i * 78, box.w - 60, 40) for i in range(n)]
        y = fields[-1].bottom + 20
        btns = {"go": pygame.Rect(box.x + 30, y, 220, 44),
                "back": pygame.Rect(box.right - 150, y, 120, 44),
                "show": pygame.Rect(fields[1].right - 70, fields[1].y + 6, 62, 28),
                "switch": pygame.Rect(box.x + 30, box.bottom + 10, box.w - 60, 30)}
        return box, fields, btns

    def change_password(self):
        """CHANGE PASSWORD (signed in): the current password, then the new one twice.
        No approval needed - it changes straight away."""
        a = self.acct
        old, new, new2 = a["fields"]
        if new != new2:
            a["err"] = "The two new passwords don't match"
            return
        if len(new) < PASSWORD_MIN:
            a["err"] = "Passwords need at least %d characters" % PASSWORD_MIN
            return
        if new == old:
            a["err"] = "That's the password you have now"
            return
        if self.server_user:                    # a server account: the server changes it
            try:
                server_call("POST", "/api/change_password",
                            {"old_password": old, "new_password": new},
                            self.server_user["token"])
            except ServerError as ex:
                a["err"] = ("This server can't change passwords yet - ask a mod to "
                            "update it" if ex.status == 404 else str(ex))
                a["fields"][0] = ""
                return
        else:                                   # an account on this computer / the folder
            key = account_key(self.account or "")
            self.accounts = load_accounts(self.acc_root)
            if not check_login(self.accounts, self.account or "", old):
                a["err"] = "That isn't your current password"
                a["fields"][0] = ""
                return
            err = change_account_password(self.accounts, key, new, self.acc_root)
            if err:
                a["err"] = err
                return
            self.known_salts.setdefault(key, set()).add(self.accounts["users"][key]["salt"])
        self.say("Password changed")
        self.account_leave()

    def account_submit(self):
        a = self.acct
        if a["mode"] == "password":
            self.change_password()
            return
        name, pw, pw2 = a["fields"]
        if SERVER_ON:                  # accounts live on the Python Dash server
            signup = a["mode"] == "signup"
            if signup:
                if pw != pw2:
                    a["err"] = "The two passwords don't match"
                    return
                err = account_name_problem(name) or (
                    "Passwords need at least %d characters" % PASSWORD_MIN
                    if len(pw) < PASSWORD_MIN else None)
                if err:
                    a["err"] = err
                    return
            try:
                reply = server_call("POST", "/api/signup" if signup else "/api/login",
                                    {"name": " ".join(name.split()), "password": pw})
            except ServerError as ex:
                a["err"] = str(ex)
                if not signup:
                    a["fields"][1] = ""
                return
            user = {"name": str(reply.get("name") or name), "token": str(reply.get("token")),
                    "server": True, "url": reply.get("_server")}
            self.sign_in(user)
            self.say(("Account created - welcome, %s!" if signup else "Welcome back, %s!")
                     % user["name"]
                     + ("  (Settings > Bring in Guest progress)" if self.guest_progress() else ""))
            self.account_leave()
            return
        if a["mode"] == "signup":
            if pw != pw2:
                a["err"] = "The two passwords don't match"
                return
            self.accounts = load_accounts(self.acc_root)     # see names others just took
            if self.acc_root and not os.path.isdir(self.acc_root):
                a["err"] = "Can't reach the online accounts folder"
                return
            err = create_account(self.accounts, name, pw)
            if not err:
                err = save_new_account(self.accounts, account_key(name), self.acc_root)
                if err:
                    self.accounts["users"].pop(account_key(name), None)
            if err:
                a["err"] = err
                return
            user = self.accounts["users"][account_key(name)]
            self.sign_in(user)
            self.say("Account created - welcome, %s!" % user["name"]
                     + ("  (Settings > Bring in Guest progress)" if self.guest_progress() else ""))
        else:
            self.accounts = load_accounts(self.acc_root)
            user = check_login(self.accounts, name, pw)
            if not user and self.acc_root and not os.path.isdir(self.acc_root):
                a["err"] = "Can't reach the online accounts folder"
                return
            if not user:
                a["err"] = "Wrong name or password"
                a["fields"][1] = ""
                return
            self.sign_in(user)
            self.say("Welcome back, %s!" % user["name"]
                     + ("  (Settings > Bring in Guest progress)" if self.guest_progress() else ""))
        self.account_leave()

    def account_leave(self):
        back = self.acct["back"]
        self.acct = None
        if back == "settings":
            self.open_settings("home")
        else:
            self.go_home()

    def account_event(self, e):
        a = self.acct
        n = self.account_fields()
        box, fields, btns = self.account_geom()
        if e.type == pygame.MOUSEBUTTONDOWN and e.button == 1:
            if btns["show"].collidepoint(e.pos):
                a["show"] = not a["show"]
                return
            for i, r in enumerate(fields):
                if r.collidepoint(e.pos):
                    a["sel"] = i
                    return
            if btns["go"].collidepoint(e.pos):
                self.account_submit()
            elif btns["back"].collidepoint(e.pos):
                self.account_leave()
            elif btns["switch"].collidepoint(e.pos) and a["mode"] != "password":
                self.open_account("signin" if a["mode"] == "signup" else "signup", a["back"])
            return
        if e.type != pygame.KEYDOWN:
            return
        cmd = e.mod & (pygame.KMOD_CTRL | pygame.KMOD_META)
        k = e.key
        if k == pygame.K_ESCAPE:
            self.account_leave()
        elif k in (pygame.K_RETURN, pygame.K_KP_ENTER):
            if a["sel"] < n - 1:
                a["sel"] += 1                        # ENTER moves on to the next box...
            else:
                self.account_submit()                # ...and on the last one, submits
        elif k == pygame.K_TAB:
            a["sel"] = (a["sel"] + (-1 if e.mod & pygame.KMOD_SHIFT else 1)) % n
        elif k == pygame.K_DOWN:
            a["sel"] = (a["sel"] + 1) % n
        elif k == pygame.K_UP:
            a["sel"] = (a["sel"] - 1) % n
        elif k == pygame.K_BACKSPACE:
            a["fields"][a["sel"]] = a["fields"][a["sel"]][:-1]
            a["err"] = ""
        elif cmd and k == pygame.K_v:
            limit = ACCOUNT_NAME_MAX if a["sel"] == 0 and a["mode"] != "password" else 40
            a["fields"][a["sel"]] = (a["fields"][a["sel"]] + self.clipboard_text())[:limit]
        elif e.unicode and e.unicode.isprintable() and not cmd:
            limit = ACCOUNT_NAME_MAX if a["sel"] == 0 and a["mode"] != "password" else 40
            if len(a["fields"][a["sel"]]) < limit:
                a["fields"][a["sel"]] += e.unicode
                a["err"] = ""

    def draw_account(self):
        s = self.screen
        a = self.acct
        self.draw_menu_bg()
        signup = a["mode"] == "signup"
        pwmode = a["mode"] == "password"
        t = self.big.render("CHANGE PASSWORD" if pwmode else "SIGN UP" if signup else "SIGN IN",
                            True, (255, 255, 255))
        s.blit(t, (W // 2 - t.get_width() // 2, 8))
        box, fields, btns = self.account_geom()
        pygame.draw.rect(s, (20, 24, 50), box, border_radius=14)
        pygame.draw.rect(s, (120, 230, 255), box, 3, border_radius=14)
        sub = ("Signed in as %s - your current password, then the new one" % self.account
               if pwmode else "Pick a name nobody on this computer has used, and a password"
               if signup else "Sign in to your account")
        st = self.small.render(sub, True, (150, 160, 200))
        s.blit(st, (box.centerx - st.get_width() // 2, box.y + 16))
        labels = (["Current password", "New password", "New password again"] if pwmode
                  else ["Name", "Password", "Password again"])
        cursor = "|" if (pygame.time.get_ticks() // 450) % 2 == 0 else ""
        mx, my = pygame.mouse.get_pos()
        for i, r in enumerate(fields):
            on = i == a["sel"]
            s.blit(self.font.render(labels[i], True, (220, 225, 245)), (r.x, r.y - 24))
            pygame.draw.rect(s, (8, 8, 20), r, border_radius=8)
            pygame.draw.rect(s, (255, 230, 90) if on else (60, 68, 120), r, 2, border_radius=8)
            v = a["fields"][i]
            if (i > 0 or pwmode) and not a["show"]:
                v = "*" * len(v)
            img = self.mid.render(v + (cursor if on else ""), True, (255, 255, 255))
            s.blit(img, (r.x + 12, r.centery - img.get_height() // 2))
        sh = btns["show"]
        pygame.draw.rect(s, (40, 46, 90), sh, border_radius=6)
        tt = self.small.render("HIDE" if a["show"] else "SHOW", True, (220, 225, 245))
        s.blit(tt, (sh.centerx - tt.get_width() // 2, sh.centery - tt.get_height() // 2))
        for key, label, colr in (("go", "CHANGE PASSWORD" if pwmode else "CREATE ACCOUNT"
                                  if signup else "SIGN IN",
                                  (90, 230, 120)), ("back", "BACK", (200, 205, 230))):
            r = btns[key]
            hov = r.collidepoint((mx, my))
            pygame.draw.rect(s, (34, 40, 80) if hov else (16, 19, 42), r, border_radius=10)
            pygame.draw.rect(s, colr, r, 3 if hov else 2, border_radius=10)
            tt = self.font.render(label, True, colr)
            s.blit(tt, (r.centerx - tt.get_width() // 2, r.centery - tt.get_height() // 2))
        if a["err"]:
            et = self.font.render(a["err"], True, (255, 110, 110))
            s.blit(et, (box.centerx - et.get_width() // 2, box.y + 42))
        sw = btns["switch"]
        if not pwmode:
            msg = "Already have an account?  SIGN IN" if signup else "No account yet?  SIGN UP"
            tt = self.font.render(msg, True, (255, 230, 90) if sw.collidepoint((mx, my))
                                  else (180, 190, 230))
            s.blit(tt, (sw.centerx - tt.get_width() // 2, sw.centery - tt.get_height() // 2))
        h = self.small.render("TAB / ENTER: next box   ENTER on the last box: "
                              + ("change it" if pwmode else "create" if signup else "sign in")
                              + "   ESC: back",
                              True, (130, 140, 180))
        s.blit(h, (W // 2 - h.get_width() // 2, H - 22))
        self.present()

    def say(self, msg):
        self.toast, self.toast_t = msg, 150

    def apply_fullscreen(self):
        """Make the window match settings['fullscreen'] (and re-read the display
        surface, which pygame may replace)."""
        want = self.settings["fullscreen"]
        try:
            cur = pygame.display.is_fullscreen()
        except (AttributeError, pygame.error):
            cur = self._fs
        if cur != want:
            ok = False
            try:
                ok = bool(pygame.display.toggle_fullscreen())
            except pygame.error:
                ok = False
            if not ok:                         # fall back to rebuilding the window
                self.screen = make_display(want)
        self.screen = pygame.display.get_surface() or self.screen
        try:
            actual = pygame.display.is_fullscreen()
        except (AttributeError, pygame.error):
            actual = want
        self._fs = actual
        self.settings["fullscreen"] = actual
        if cur and not actual:                 # just left fullscreen
            self.restore_window_size()

    def restore_window_size(self):
        """Back to the default window size after leaving fullscreen."""
        size = self._default_window or (W, H)
        try:
            win = pygame.Window.from_display_module()
            win.size = size
            return
        except (AttributeError, TypeError, ValueError, pygame.error):
            pass
        self.screen = make_display(False)       # fallback: rebuilding resets the size
        self.screen = pygame.display.get_surface() or self.screen

    def toggle_fullscreen(self):
        self.settings["fullscreen"] = not self.settings["fullscreen"]
        self.apply_fullscreen()
        self.save_settings()
        self.say("Fullscreen on" if self.settings["fullscreen"] else "Fullscreen off")
        if self.state == "settings":
            self.items = self.settings_items()

    @staticmethod
    def is_fullscreen_hotkey(e):
        if e.key == pygame.K_F11:
            return True
        if e.key in (pygame.K_RETURN, pygame.K_KP_ENTER) and e.mod & pygame.KMOD_ALT:
            return True
        return e.key == pygame.K_f and bool(e.mod & (pygame.KMOD_CTRL | pygame.KMOD_META))

    def present(self):
        """Finish a frame: draw the toast and optional FPS counter, then flip."""
        if self.toast_t > 0:
            tt = self.font.render(self.toast, True, (255, 255, 255))
            box = pygame.Rect(0, 0, tt.get_width() + 24, 34)
            if self.state in ("play", "editor"):
                box.midtop = (W // 2, 64)         # below the in-game HUD / editor bar
            else:
                box.topleft = (12, 12)            # menus: keep titles and cards clear
            pygame.draw.rect(self.screen, (20, 24, 50), box, border_radius=8)
            pygame.draw.rect(self.screen, (255, 230, 90), box, 2, border_radius=8)
            self.screen.blit(tt, (box.x + 12, box.y + 8))
        if self.settings["fps"]:
            fps = self.clock.get_fps()
            colr = (90, 230, 120) if fps >= 55 else (255, 220, 70) if fps >= 30 else (255, 90, 90)
            txt = self.small.render("%d FPS" % round(fps), True, colr)
            box = pygame.Rect(0, 0, txt.get_width() + 12, txt.get_height() + 6)
            box.bottomright = (W - 6, H - 6)
            pygame.draw.rect(self.screen, (8, 8, 20), box, border_radius=5)
            self.screen.blit(txt, (box.x + 6, box.y + 3))
        if self.state != "play":
            self.draw_fs_button()
        pygame.display.flip()

    def draw_fs_button(self):
        s = self.screen
        r = FS_BUTTON
        hover = r.collidepoint(pygame.mouse.get_pos())
        on = self.settings["fullscreen"]
        pygame.draw.rect(s, (40, 46, 90) if hover else (20, 24, 52), r, border_radius=7)
        pygame.draw.rect(s, (255, 230, 90) if hover else (90, 100, 160), r, 2, border_radius=7)
        cx, cy = r.center
        colr = (255, 255, 255) if hover else (200, 210, 240)
        for sx in (-1, 1):
            for sy in (-1, 1):
                if on:      # "exit fullscreen": corners pointing inward
                    pts = [(cx + sx * 8, cy + sy * 3), (cx + sx * 3, cy + sy * 3),
                           (cx + sx * 3, cy + sy * 8)]
                else:       # "enter fullscreen": corners pointing outward
                    pts = [(cx + sx * 8, cy + sy * 3), (cx + sx * 8, cy + sy * 8),
                           (cx + sx * 3, cy + sy * 8)]
                pygame.draw.lines(s, colr, False, pts, 2)
        if hover:
            tip = self.small.render("Exit fullscreen (F11)" if on else "Fullscreen (F11)",
                                    True, (255, 255, 255))
            box = pygame.Rect(0, 0, tip.get_width() + 14, tip.get_height() + 8)
            box.topright = (r.right, r.bottom + 6)
            pygame.draw.rect(s, (20, 24, 50), box, border_radius=6)
            pygame.draw.rect(s, (255, 230, 90), box, 1, border_radius=6)
            s.blit(tip, (box.x + 7, box.y + 4))

    def settings_items(self):
        items = []
        for key, name, sub in SETTING_INFO:
            if key == "merge_guest" and not (self.account and self.guest_progress()):
                continue                       # only shown when it can do something
            v = self.settings.get(key)
            if key == "merge_guest":
                tag, col = "ENTER", (90, 230, 120)
            elif key == "account":
                tag = self.account or "GUEST"
                col = (120, 230, 255) if self.account else (150, 155, 185)
                sub = sub + ("   - ENTER: sign out" if self.account else "   - ENTER: sign in")
            elif key == "default_practice":
                tag, col = ("PRACTICE" if v else "NORMAL"), (255, 210, 90)
            elif key == "wave_hold":
                tag, col = ("HOLD" if v else "CLICK"), (110, 150, 255)
            else:
                tag, col = ("ON" if v else "OFF"), ((90, 230, 120) if v else (150, 155, 185))
            items.append({"type": "setting", "key": key, "name": name, "sub": sub,
                          "tag": tag, "col": col, "modes": [], "best": None})
        return items

    def open_settings(self, came_from):
        self.settings_return = came_from
        if came_from == "play":
            self.pause_music()
        self.set_list("settings", self.settings_items(), 0)

    def close_settings(self):
        if self.settings_return == "play":
            self.state = "play"
            self.input_lock = True          # ignore keys held while in the menu
            self.player.wave_hold = self.settings["wave_hold"]
            if not self.settings["music"]:
                self.stop_music()
            elif self.music_on:
                self.resume_music()
            elif self.player.alive and not self.finished:
                self.start_level_music()
        else:
            self.go_home()
            self.sel = 5

    # ---- navigation ---------------------------------------------------------------
    def quit(self):
        pygame.quit()
        sys.exit()

    def go_home(self):
        self.state = "home"
        self.sel = 0

    def set_list(self, state, items, sel=0):
        self.state = state
        self.items = items
        self.sel = max(0, min(sel, len(items) - 1))
        self.scroll = 0
        self.confirm_del = None
        self.fix_scroll()

    def fix_scroll(self):
        n = len(self.items)
        if self.sel < self.scroll:
            self.scroll = self.sel
        elif self.sel >= self.scroll + VISIBLE_CARDS:
            self.scroll = self.sel - VISIBLE_CARDS + 1
        self.scroll = max(0, min(self.scroll, max(0, n - VISIBLE_CARDS)))

    def level_info(self, d):
        """(modes, number of coins) of a level - cached for the built-in ones."""
        if d.path is None and d.key in self._mode_cache:
            return self._mode_cache[d.key]
        lv = Level(d)
        info = ([m for m, _ in lv.sections], len(lv.coins),
                [(o.col, o.row) for o in lv.coins])   # (left to right)
        if d.path is None:                    # custom levels can change, don't cache
            self._mode_cache[d.key] = info
        return info

    def level_modes(self, d):
        return self.level_info(d)[0]

    def level_coins(self, d):
        return self.level_info(d)[1]

    def coin_marks(self, d, key=None):
        """A level card's coins: (how many you have, how many it has, [got each one?]) -
        the dots show exactly which coins (1st, 2nd, 3rd...) you've collected."""
        have = {tuple(c) for c in self.save.get((key or d.key) + "#coins", [])
                if isinstance(c, (list, tuple))}
        cells = self.level_info(d)[2]
        flags = [c in have for c in cells]
        return (sum(flags), len(cells), flags)

    def reload_levels(self):
        self.custom = load_custom_levels(LEVEL_DIR)
        self.other = load_custom_levels(OTHER_DIR)
        mine = [custom_def(d) for d in self.custom]
        theirs = [custom_def(d, "OTHER") for d in self.other]
        built = self.builtin_levels()
        main_files = self.load_main_levels()
        self.main_by_name = {getattr(d, "base_name", d.name): d for d in main_files}
        upcoming = {ev["id"] for ev in EVENTS if event_state(ev) == "upcoming"}
        shut = {ev["id"] for ev in EVENTS if ev.get("only_during")
                and event_state(ev) != "active"}
        shut_names, shut_online = closed_event_levels()
        main_files = [d for d in main_files if getattr(d, "event", "") not in upcoming | shut
                      and getattr(d, "base_name", d.name).lower() not in shut_names]
        theirs = [d for d in theirs if not self.online_closed(d.path, d.name, shut_online)]
        main = built + main_files                       # all main levels, by difficulty
        main.sort(key=lambda d: DIFF_ORDER.index(d.difficulty) if d.difficulty in DIFF_ORDER
                  else len(DIFF_ORDER))
        # The hardest-levels list names any level; match built-ins and main levels first.
        by_name = {}
        for d in main + mine + theirs:
            by_name.setdefault(getattr(d, "base_name", d.name), d)
        self.by_name, self.theirs_defs = by_name, theirs
        ranked, self.rank_entries = [], []
        for r in RANKED_LEVELS:
            if r.get("kind") == "online":         # a level from the repo's levels/ folder
                found = self.find_online(r["id"])
                d = next((t for t in theirs if found and t.path
                          and os.path.basename(t.path) == found["file"]), None)
                d = d or RankStub(r, found)       # (not downloaded yet)
            else:
                d = by_name.get(r["id"])
            if d is not None:
                ranked.append(d)
                self.rank_entries.append(r)
        self.tab_lists = [main, mine, theirs, main + mine + theirs, ranked, []]  # [] = Online

    @staticmethod
    def online_closed(path, name, shut_online):
        """Is this online level (file path / name) one an event has closed?"""
        stem = os.path.basename(path or "").lower()
        stem = stem[:-5] if stem.endswith(".json") else stem
        return bool(shut_online) and (stem in shut_online or (name or "").lower()
                                      in shut_online)

    def level_item(self, d):
        if d.key.startswith("main:"):        # main levels can't be deleted from the list
            it = self.level_item_raw(d)
            it["path"] = None
            return it
        return self.level_item_raw(d)

    def level_item_raw(self, d):
        upd = self.update_for(os.path.basename(d.path)) \
            if d.key.startswith("other:") and d.path else None
        if upd:                                 # a downloaded level with a newer version
            return {"name": d.title, "sub": "UPDATE AVAILABLE: v%s -> v%s  -  %s" % (
                upd + (d.blurb,)), "tag": "UPDATE", "col": (255, 200, 60),
                "modes": self.level_modes(d), "best": self.save.get(d.key, 0),
                "path": d.path,
                "coins": self.coin_marks(d)}
        need = getattr(d, "need_coins", 0)
        if need and self.coin_count("main") < need:      # (Golden Vault: still locked)
            return {"name": d.title, "sub": "LOCKED  -  collect %d coins in main levels to "
                    "unlock it (you have %d)" % (need, self.coin_count("main")),
                    "tag": "LOCKED", "col": (150, 150, 175), "modes": self.level_modes(d),
                    "best": self.save.get(d.key, 0), "path": d.path,
                    "coins": self.coin_marks(d)}
        return {"name": d.title, "sub": d.blurb,
                "tag": difficulty_label(d.difficulty, getattr(d, "demon", "")),
                "col": DIFF_COLOR[d.difficulty], "modes": self.level_modes(d),
                "best": self.save.get(d.key, 0), "path": d.path,
                "coins": self.coin_marks(d)}

    def go_select(self, sel=0, tab=None):
        if tab is not None:
            self.tab = tab
        self.reload_levels()
        self.levels = self.tab_lists[self.tab]
        self.empty_lines = {
            1: ["You haven't built any levels yet.",
                "Choose BUILD LEVELS on the home screen to make one."],
            2: ["No downloaded levels yet.",
                "Get some from the Online tab, drag a level .json onto this window,",
                "or press O to open the folder and drop it in:", OTHER_DIR],
        }.get(self.tab, [])
        if self.tab == ONLINE_TAB:
            self.fetch_online()
            items = self.online_items()
            self.online_sel[self.online_sec] = max(0, min(sel, len(items) - 1))
        elif self.tab == RANKS_TAB:
            if any(r.get("kind") == "online" for r in RANKED_LEVELS):
                self.fetch_online()                   # (to find the ranked online levels)
            items = [self.rank_item(d, r) for d, r in zip(self.levels, self.rank_entries)]
        else:
            items = [self.level_item(d) for d in self.levels]
        self.set_list("select", items, sel)

    @staticmethod
    def move_old_downloads():
        """'Other Levels' is now 'Downloaded Levels': move files from the old folder."""
        if not os.path.isdir(OLD_OTHER_DIR):
            return
        try:
            if not os.path.exists(OTHER_DIR):
                os.rename(OLD_OTHER_DIR, OTHER_DIR)
                return
            for fn in os.listdir(OLD_OTHER_DIR):
                src, dst = os.path.join(OLD_OTHER_DIR, fn), os.path.join(OTHER_DIR, fn)
                if not os.path.exists(dst):
                    os.rename(src, dst)
            if not os.listdir(OLD_OTHER_DIR):
                os.rmdir(OLD_OTHER_DIR)
        except OSError:
            pass

    # ---- online levels -------------------------------------------------------------
    def fetch_online(self, force=False):
        if self.online["status"] == "loading" or (self.online["status"] == "ok" and not force):
            return
        self.online = {"status": "loading"}
        run_bg(fetch_online_levels, self.online)

    def fetch_online_songs(self, force=False):
        o = self.online_songs
        if o["status"] == "loading" or (o["status"] == "ok" and not force):
            return
        self.online_songs = {"status": "loading"}
        run_bg(fetch_online_music, self.online_songs)

    def start_hardest_fetch(self, force=False):
        if self.hardest["status"] == "loading" or (self.hardest["status"] == "ok"
                                                    and not force):
            return
        self.hardest = {"status": "loading"}
        self.hardest_applied = False
        run_bg(fetch_hardest, self.hardest, force)

    def reload_ranks(self):
        """Ranks tab: R / RELOAD RANKS - get the hardest-levels list (and the online
        levels it names) from GitHub again."""
        self.start_hardest_fetch(force=True)
        if any(r.get("kind") == "online" for r in RANKED_LEVELS):
            self.fetch_online(force=True)          # (ranked online levels: fresh copies)
        self.ranks_reload_asked = True
        self.say("Reloading the ranks...")
        self.go_select(self.sel, RANKS_TAB)

    def ranks_bar_rect(self):
        return pygame.Rect(50, 132, 210, 28)

    def draw_ranks_bar(self):
        s = self.screen
        r = self.ranks_bar_rect()
        hov = r.collidepoint(pygame.mouse.get_pos())
        loading = self.hardest.get("status") == "loading"
        pygame.draw.rect(s, (40, 46, 90) if hov else (16, 19, 42), r, border_radius=8)
        pygame.draw.rect(s, (255, 230, 90) if hov else (60, 68, 120), r, 2, border_radius=8)
        t = self.small.render("RELOADING..." if loading else "RELOAD RANKS  (R)", True,
                              (255, 255, 255))
        s.blit(t, (r.centerx - t.get_width() // 2, r.centery - t.get_height() // 2))
        if loading:
            msg = "Getting the hardest-levels list from GitHub..."
        elif self.ranks_time:
            ago = int(time.time() - self.ranks_time)
            msg = "From GitHub, loaded %s" % ("just now" if ago < 60 else
                                              "%d min ago" % (ago // 60) if ago < 3600 else
                                              "%d h ago" % (ago // 3600))
        else:
            msg = "Couldn't reach GitHub - showing the ranks built into the game"
        mt = self.small.render(msg, True, (150, 160, 200))
        s.blit(mt, (r.right + 14, r.centery - mt.get_height() // 2))

    def online_items(self):
        st = self.online["status"]
        if st != "ok":
            msg = {"loading": ("Loading levels from GitHub...", "github.com/" + REPO),
                   "error": (self.online.get("err", "Couldn't load the online levels"),
                             "Check your internet connection, then press R to try again"),
                   "idle": ("Loading levels from GitHub...", "")}[st]
            return [{"type": "online_msg", "name": msg[0], "sub": msg[1], "tag": "",
                     "col": (150, 160, 200), "modes": [], "best": None}]
        shut_online = closed_event_levels()[1]
        levels = [lv for lv in self.online["levels"]          # (event-only levels: not now)
                  if not self.online_closed(lv["file"], lv["name"], shut_online)]
        sec = self.online_sec
        sort = self.online_sort
        if self.online_diffs:                  # the checklist: only the ratings ticked
            levels = [lv for lv in levels
                      if (lv.get("rating") or "UNRATED") in self.online_diffs]
        if sec == "recent":                    # newest uploads first
            levels = [lv for lv in levels if lv.get("uploaded")]
            levels.sort(key=lambda lv: lv["uploaded"], reverse=True)
            levels = levels[:RECENT_COUNT]
        elif sec == "search":
            q = self.online_query.strip().lower()
            if not q:
                return [{"type": "online_msg", "name": "Type to search the online levels",
                         "sub": "Click the search box (or press F), then type a level name, "
                                "a maker, a rating (like auto or hard) or a word from the "
                                "description",
                         "tag": "", "col": (150, 160, 200), "modes": [], "best": None}]
            levels = [lv for lv in levels if q in lv["name"].lower()
                      or q in (lv["author"] or "").lower()
                      or q == (lv.get("rating") or "").lower()
                      or q in (lv.get("description") or "").lower()]
        if sort in ("easy_first", "hard_first"):     # by difficulty (unrated ones last)
            def rank(lv):
                r = lv.get("rating") or "UNRATED"
                if r not in DIFF_ORDER:
                    return len(DIFF_ORDER) * 2
                i = DIFF_ORDER.index(r)
                return i if sort == "easy_first" else len(DIFF_ORDER) - i
            levels.sort(key=rank)                    # (stable: same rating keeps its order)
        items = []
        for lv in levels:
            have = os.path.isfile(os.path.join(OTHER_DIR, lv["file"]))
            title = lv["name"] + ((" by " + lv["author"]) if lv["author"] else "")
            rating = lv.get("rating") or "UNRATED"
            key = "other:" + lv["file"]            # (custom_def's key for downloaded levels)
            best = self.save.get(key, 0)
            upd = self.update_for(lv["file"])
            if upd:
                sub = "UPDATE: v%s -> v%s  -  ENTER to get it" % upd
            elif have:
                sub = "v%s  -  %s" % (lv.get("version", "1.0"),
                                      "COMPLETE - ENTER to play again" if best >= 100 else
                                      "Downloaded - ENTER to play")
            else:
                sub = "v%s  -  %d objects%s  -  ENTER to download" % (
                    lv.get("version", "1.0"), lv["objects"],
                    "  -  has music" if lv["music"] else "")
            items.append({"type": "online", "info": lv, "name": title, "sub": sub,
                          "tag": "UPDATE" if upd else difficulty_label(
                              rating, lv.get("demon", "")),
                          "col": (255, 200, 60) if upd else DIFF_COLOR.get(rating,
                                                                          (120, 200, 255)),
                          "modes": [m for m in lv["modes"] if m in ACCENT],
                          # your progress - the same as on the Downloaded Levels tab
                          "best": best if (have or best) else None,
                          "coins": self.online_coin_marks(lv, key)
                          if (have or best) else None})
        if not items:
            if self.online_diffs:
                return [{"type": "online_msg",
                         "name": "No %s levels here" % " / ".join(
                             d for d in DIFF_CHECKS if d in self.online_diffs),
                         "sub": "Click DIFFICULTY (or press T) to tick other ones",
                         "tag": "", "col": (150, 160, 200), "modes": [], "best": None}]
            msg = {"browse": ("No levels online yet", "github.com/%s - levels folder" % REPO),
                   "recent": ("No new uploads yet",
                              "Levels approved from the upload server show up here"),
                   "search": ("Nothing matches \"%s\"" % self.online_query.strip(),
                              "Try another name, maker or word")}[sec]
            items = [{"type": "online_msg", "name": msg[0], "sub": msg[1], "tag": "",
                      "col": (150, 160, 200), "modes": [], "best": None}]
        return items

    def update_for(self, fn):
        """(your version, online version) if a level you downloaded has a newer version
        online, else None."""
        if self.online.get("status") != "ok":
            return None
        lv = next((x for x in self.online["levels"] if x["file"] == fn), None)
        mine = local_version(os.path.join(OTHER_DIR, os.path.basename(fn))) if lv else None
        if mine and parse_version(lv.get("version")) > parse_version(mine):
            return mine, version_str(lv.get("version"))
        return None

    def download_update(self, fn):
        """Replace your copy of a downloaded level with the newer one online (your
        progress on it stays)."""
        lv = next((x for x in self.online.get("levels", []) if x["file"] == fn), None)
        if not lv:
            return False
        try:
            with open(os.path.join(OTHER_DIR, os.path.basename(fn)), "wb") as f:
                f.write(lv["raw"])
        except OSError:
            self.say("Couldn't save the update")
            return False
        song = os.path.basename(lv["music"]) if lv["music"] else ""
        if song and not music_path(song):
            run_bg(self.fetch_level_song, song)
        self.say("Updated %s to v%s" % (lv["name"], version_str(lv.get("version"))))
        return True

    def update_prompt_event(self, e):
        """Keys for "There's an update - download it?"."""
        if e.type != pygame.KEYDOWN and not (e.type == pygame.MOUSEBUTTONDOWN
                                             and e.button == 1):
            return
        p = self.update_prompt
        yes_r, no_r = self.update_prompt_buttons()
        if e.type == pygame.MOUSEBUTTONDOWN:
            choice = "y" if yes_r.collidepoint(e.pos) else "n" if no_r.collidepoint(e.pos) \
                else None
        else:
            choice = ("y" if e.key in (pygame.K_y, pygame.K_RETURN, pygame.K_KP_ENTER) else
                      "n" if e.key == pygame.K_n else
                      "x" if e.key == pygame.K_ESCAPE else None)
        if not choice:
            return
        self.update_prompt = None
        if choice == "x":
            return
        if choice == "y" and not self.download_update(p["file"]):
            return
        tab, i = p["tab"], p["i"]
        self.go_select(i, tab)              # (picks up the new version)
        self.update_ok = p["file"]          # then play it (only asked once)
        self.list_activate(i)

    def update_prompt_buttons(self):
        box = pygame.Rect(0, 0, 560, 190)
        box.center = (W // 2, H // 2 + 20)
        return (pygame.Rect(box.x + 30, box.bottom - 62, 230, 42),
                pygame.Rect(box.right - 260, box.bottom - 62, 230, 42))

    def draw_update_prompt(self):
        s = self.screen
        p = self.update_prompt
        veil = pygame.Surface((W, H), pygame.SRCALPHA)
        veil.fill((0, 0, 0, 160))
        s.blit(veil, (0, 0))
        box = pygame.Rect(0, 0, 560, 190)
        box.center = (W // 2, H // 2 + 20)
        pygame.draw.rect(s, (20, 24, 50), box, border_radius=14)
        pygame.draw.rect(s, (255, 200, 60), box, 3, border_radius=14)
        t = self.mid.render("Update available!", True, (255, 255, 255))
        s.blit(t, (box.centerx - t.get_width() // 2, box.y + 16))
        t2 = self.font.render("%s: you have v%s, v%s is online" % (p["name"], p["mine"],
                                                                    p["new"]),
                              True, (200, 205, 235))
        s.blit(t2, (box.centerx - t2.get_width() // 2, box.y + 62))
        t3 = self.small.render("Download it?  (your progress on it stays)", True,
                               (150, 160, 200))
        s.blit(t3, (box.centerx - t3.get_width() // 2, box.y + 92))
        mx, my = pygame.mouse.get_pos()
        for r, label, col in zip(self.update_prompt_buttons(),
                                 ("Y: DOWNLOAD IT", "N: PLAY MINE"),
                                 ((90, 230, 120), (200, 205, 230))):
            hov = r.collidepoint((mx, my))
            pygame.draw.rect(s, (34, 40, 80) if hov else (16, 19, 42), r, border_radius=10)
            pygame.draw.rect(s, col, r, 3 if hov else 2, border_radius=10)
            tt = self.font.render(label, True, col)
            s.blit(tt, (r.centerx - tt.get_width() // 2, r.centery - tt.get_height() // 2))

    def ask_update(self, fn, name, i):
        """If a downloaded level has a newer version online, ask about it first (once
        per time you pick it).  True if it asked."""
        if self.update_ok == fn:
            self.update_ok = None
            return False
        upd = self.update_for(fn)
        if not upd:
            return False
        self.update_prompt = {"file": fn, "name": name, "mine": upd[0], "new": upd[1],
                              "tab": self.tab, "i": i}
        return True

    def set_online_sec(self, sec, typing=False):
        """Switch the Online tab's section, back to where you were in it."""
        if self.state == "select" and self.tab == ONLINE_TAB:
            self.online_sel[self.online_sec] = self.sel
        self.online_sec = sec
        self.online_typing = typing and sec == "search"
        self.go_select(self.online_sel.get(sec, 0), ONLINE_TAB)

    def online_type_event(self, e):
        """Keys while typing in the Online tab's search box."""
        k = e.key
        if k in (pygame.K_ESCAPE, pygame.K_RETURN, pygame.K_KP_ENTER, pygame.K_TAB):
            self.online_typing = False
            return
        if k == pygame.K_BACKSPACE:
            self.online_query = self.online_query[:-1]
        elif k in (pygame.K_UP, pygame.K_DOWN):
            self.online_typing = False
            return
        elif (e.mod & (pygame.KMOD_CTRL | pygame.KMOD_META)) and k == pygame.K_v:
            self.online_query = (self.online_query + self.clipboard_text())[:40]
        elif e.unicode and e.unicode.isprintable() and len(self.online_query) < 40:
            self.online_query += e.unicode
        else:
            return
        self.online_sel["search"] = 0
        self.go_select(0, ONLINE_TAB)

    def online_activate(self, i):
        it = self.items[i]
        if it["type"] != "online":
            return
        lv = it["info"]
        dest = os.path.join(OTHER_DIR, lv["file"])
        if not os.path.isfile(dest):
            try:
                os.makedirs(OTHER_DIR, exist_ok=True)
                with open(dest, "wb") as f:
                    f.write(lv["raw"])
            except OSError:
                self.say("Couldn't save the level")
                return
            msg = "Downloaded %s" % lv["name"]
            song = os.path.basename(lv["music"]) if lv["music"] else ""
            if song and not music_path(song):
                run_bg(self.fetch_level_song, song)
                msg += " - getting its song too"
            self.say(msg)
        elif self.ask_update(lv["file"], lv["name"], i):     # a newer version is online
            return
        # Play it straight from here: leaving the level comes back to this same spot
        # in the Online tab (the section, search and level you had picked).
        try:
            with open(dest) as f:
                data = LevelData.from_json(json.load(f))
        except Exception:
            self.say("Couldn't open the level - press R to refresh and download it again")
            return
        data.path = dest
        self.online_sel[self.online_sec] = i
        self.levels = [custom_def(data, "OTHER")]       # same progress as Downloaded tab
        self.open_info(0, from_online=True)

    def fetch_level_song(self, song):
        try:
            download_song(song)
        except Exception:
            pass

    def get_ranked_online(self, stub, i):
        lv = next((x for x in self.online.get("levels", []) if stub.found
                   and x["file"] == stub.found["file"]), None)
        if not lv:
            self.fetch_online(force=self.online.get("status") == "error")
            self.say("Looking for it online - try again in a moment")
            return
        try:
            os.makedirs(OTHER_DIR, exist_ok=True)
            with open(os.path.join(OTHER_DIR, lv["file"]), "wb") as f:
                f.write(lv["raw"])
        except OSError:
            self.say("Couldn't save the level")
            return
        song = os.path.basename(lv["music"]) if lv["music"] else ""
        if song and not music_path(song):
            run_bg(self.fetch_level_song, song)
        self.say("Downloaded %s" % lv["name"])
        self.go_select(i, RANKS_TAB)
        self.list_activate(i)

    def online_coin_marks(self, lv, key):
        """coin_marks for an Online-tab card (from your downloaded copy, if you have it)."""
        d = next((t for t in getattr(self, "theirs_defs", []) if t.path
                  and os.path.basename(t.path) == lv["file"]), None)
        if d is not None:
            return self.coin_marks(d, key)
        return (len(self.save.get(key + "#coins", [])),
                min(MAX_COINS, int(lv.get("coins", 0) or 0)))

    def find_online(self, ident):
        """An online level named in the hardest-levels list ("online:<file or name>"):
        {"file", "name"} from your downloads or the Online list, or None."""
        want = ident.lower()
        stem = want[:-5] if want.endswith(".json") else want
        for d in self.other:                         # downloaded already
            fn = os.path.basename(d.path or "")
            if fn.lower()[:-5] == stem or d.name.lower() == want:
                return {"file": fn, "name": d.name}
        for lv in self.online.get("levels", []) if self.online.get("status") == "ok" else []:
            if lv["file"].lower()[:-5] == stem or lv["name"].lower() == want:
                return {"file": lv["file"], "name": lv["name"]}
        return None

    def rank_item(self, d, info=None):
        """A level card for the Ranks tab: maker, verifier, victors and frame perfects."""
        base = getattr(d, "base_name", d.name)       # (the name before any rename)
        info = info or next((r for r in RANKED_LEVELS if r["name"] == base),
                            {"maker": "unknown", "verifier": "unknown", "victors": [],
                             "frame_perfects": "unknown"})
        rank = RANKED_LEVELS.index(info) + 1 if info in RANKED_LEVELS else 0
        if isinstance(d, RankStub):                  # online, not downloaded yet
            got = d.found and self.online.get("status") == "ok"
            return {"type": "rank_get", "name": "#%d  %s" % (rank, d.name),
                    "sub": "Made by %s     Verified by %s" % (info["maker"], info["verifier"]),
                    "sub2": "Victors: %s     %s" % (
                        ", ".join(info["victors"]) or "none yet",
                        "Online level - ENTER to download it" if got else
                        "Online level - looking for it..."
                        if self.online.get("status") == "loading" else
                        "Online level - not found online"),
                    "tag": "GET", "col": (120, 200, 255), "modes": [], "best": None}
        it = self.level_item(d)
        if info.get("kind") == "online" and rank:
            it["name"] = "#%d  %s" % (rank, d.name)
        it["sub"] = "Made by %s     Verified by %s" % (info["maker"], info["verifier"])
        it["sub2"] = "Victors: %s     Frame perfects: %s" % (
            ", ".join(info["victors"]) or "none yet", info["frame_perfects"])
        if self.save.get(d.key, 0) >= 100:
            it["sub2"] += "     - you beat it!"
        return it

    def set_tab(self, i):
        self.diff_panel = None
        self.go_select(0, i)

    def go_mylevels(self, page="list", sel=0):
        self.my_page = page
        items = []
        if page == "list":
            self.custom = load_custom_levels(LEVEL_DIR)
            items.append({"type": "new", "name": "+ NEW LEVEL", "sub": "Start with an empty course",
                          "tag": "CREATE", "col": (90, 230, 120), "modes": [], "best": None})
            items.append({"type": "templates", "name": "COPY A LEVEL",
                          "sub": "Use a built-in, main or imported level as a starting point",
                          "tag": "TEMPLATE", "col": (120, 200, 255), "modes": [], "best": None})
            if SERVER_ON:
                items.append({"type": "myonline", "name": "MY ONLINE LEVELS",
                              "sub": "Your levels that are online: change their name, "
                                     "description or the level, or ask for a difficulty",
                              "tag": "ONLINE", "col": (255, 200, 90), "modes": [],
                              "best": None})
                items.append({"type": "mymain", "name": "MY MAIN LEVELS",
                              "sub": "Your levels that are main levels: send a new version, "
                                     "or change their name, description or song",
                              "tag": "MAIN", "col": (255, 230, 120), "modes": [],
                              "best": None})
            for d in self.custom:
                items.append({"type": "custom", "data": d, "name": d.name, "path": d.path,
                              "sub": d.description or "%d objects" % d.object_count(),
                              "tag": "AUTO" if plays_itself(d) else "CUSTOM",
                              "col": DIFF_COLOR["AUTO" if plays_itself(d) else "CUSTOM"],
                              "modes": d.mode_list(), "best": None})
        else:
            defs = (list(LEVELS) + self.load_main_levels()        # built-in + main levels
                    + [custom_def(d, "OTHER") for d in load_custom_levels(OTHER_DIR)])
            for ld in defs:
                items.append({"type": "template", "level": ld, "name": ld.title,
                              "sub": "Copy this level into the editor",
                              "tag": ld.difficulty, "col": DIFF_COLOR[ld.difficulty],
                              "modes": self.level_modes(ld), "best": None})
        self.set_list("mylevels", items, sel)

    def copy_selected(self):
        """Duplicate one of your levels as '[Level Name] Copy'."""
        if self.state != "mylevels" or self.my_page != "list" or not self.items:
            return
        it = self.items[self.sel]
        if it.get("type") != "custom":
            return
        src = it["data"]
        data = LevelData.from_json(src.to_json())            # a full, independent copy
        data.name = copy_name(src.name, {d.name for d in self.custom})
        try:
            os.makedirs(LEVEL_DIR, exist_ok=True)
            data.path = unique_level_path(data.name)
            with open(data.path, "w") as f:
                json.dump(data.to_json(), f)
        except OSError:
            self.say("Couldn't copy the level")
            return
        self.say("Copied as: " + data.name)
        self.go_mylevels("list", 0)
        for i, item in enumerate(self.items):                 # select the new copy
            if item.get("path") == data.path:
                self.sel = i
                self.fix_scroll()
                break

    def export_selected(self):
        """Copy a level file (description included) to your Desktop so you can share it."""
        if self.state != "mylevels" or self.my_page != "list" or not self.items:
            return
        it = self.items[self.sel]
        if it.get("type") != "custom" or not it.get("path"):
            return
        home = os.path.expanduser("~")
        dest_dir = os.path.join(home, "Desktop")
        if not os.path.isdir(dest_dir):
            dest_dir = home
        dest = unique_level_path(it["name"], dest_dir)
        try:
            data = it["data"]
            data.author = self.account or ""             # your account name goes with it
            j, song = self.share(data)                  # its song: by name; a song that
            with open(dest, "w") as f:                  # isn't in the repo is saved
                json.dump(j, f)                         # next to the level file
            if song:
                self.put_song_beside(song, dest_dir)
        except OSError:
            self.say("Couldn't export the level")
            return
        msg = "Exported to " + os.path.join(os.path.basename(dest_dir), os.path.basename(dest))
        if song:
            msg += " (and its song, %s)" % os.path.basename(song)
        if not self.account:
            msg += "  (sign in to put your name on it)"
        self.say(msg)

    def repo_song(self, name, wait=False):
        """The name of the song in the repo's music folder that is the same song as
        `name` in your music folder, or None if it isn't in the repo (or the repo's list
        isn't here yet - wait=True asks GitHub now; only from a background thread)."""
        o = self.online_songs
        if o.get("status") != "ok" and not wait:
            self.fetch_online_songs()
            return None
        if o.get("status") != "ok":                  # (find out what's in the repo)
            tmp = {}
            fetch_online_music(tmp)
            if tmp.get("status") != "ok":
                return None
            if self.online_songs.get("status") != "loading":
                self.online_songs = tmp
            o = tmp
        names = {n for n, _ in o.get("songs", [])}
        if name in names:
            return name
        path = music_path(name)
        if path and o.get("index"):
            try:
                return o["index"].get(git_sha(path))
            except OSError:
                return None
        return None

    def share(self, data, wait=False):
        """A level ready to share (upload / export): (level, song file or None).  The
        level only ever names its song.  If the song is in the repo's music folder it
        names that song and nothing else is needed; otherwise the song file has to go
        along with the level, as its own file (returned here)."""
        j = data.to_json()
        if not data.music:
            return j, None
        song = self.repo_song(data.music, wait)
        if song:
            j["music"] = song
            return j, None
        path = music_path(data.music)
        j["music"] = os.path.basename(data.music) if path else ""
        return j, path

    @staticmethod
    def song_payload(path):
        """A song file to send to the server alongside a level."""
        with open(path, "rb") as f:
            return {"name": os.path.basename(path),
                    "data": base64.b64encode(f.read()).decode("ascii")}

    @staticmethod
    def put_song_beside(song_path, folder):
        """Copy a song next to a level file (exported / shared-folder uploads)."""
        dest = os.path.join(folder, os.path.basename(song_path))
        if not os.path.isfile(dest):
            with open(song_path, "rb") as src, open(dest, "wb") as out:
                out.write(src.read())

    def upload_selected(self):
        """Send a level from Your Levels to the shared folder as an upload request.

        This drops the level (its song included) into the shared online folder so an
        admin can review it and add it to the game - it is a request, not a direct add,
        so no repository permissions are needed.  Only works when the game is in a
        shared folder and you are signed in, so the upload carries your name.
        """
        if self.state != "mylevels" or self.my_page != "list" or not self.items:
            return
        it = self.items[self.sel]
        if it.get("type") != "custom" or not it.get("path"):
            return
        if SERVER_ON:
            self.upload_to_server(it)
            return
        if not SUBMIT_DIR:
            self.say("Uploading needs the game to be run from a shared online folder")
            return
        if not self.account:
            self.say("Sign in first so your upload is sent under your name")
            return
        try:
            os.makedirs(SUBMIT_DIR, exist_ok=True)
            data = it["data"]
            data.author = self.account                   # your account name goes with it
            j, song = self.share(data)                   # ...and its song, beside it
            dest = unique_level_path(it["name"], SUBMIT_DIR)
            with open(dest, "w") as f:
                json.dump(j, f)
            if song:
                self.put_song_beside(song, SUBMIT_DIR)
        except OSError:
            self.say("Couldn't upload the level")
            return
        self.say("Uploaded \"%s\" - an admin will review it before it's added" % data.name)

    def upload_to_server(self, it):
        """Send a level to the Python Dash server.  It waits there until a mod
        (AXO or AugmentedMagic) looks at it; the ones they approve are put in the GitHub repo."""
        if not self.server_user:
            self.say("Sign in first so your upload is sent under your name")
            return
        data = it["data"]
        data.author = self.account
        token = self.server_user["token"]
        self.say("Uploading \"%s\"..." % data.name)

        def send():
            try:
                j, song = self.share(data, wait=True)  # its song: by name if in the repo,
                body = {"level": j}                    # else sent as its own file
                if song:
                    body["song"] = self.song_payload(song)
            except OSError:
                self.say("Couldn't read the level")
                return
            try:
                server_call("POST", "/api/levels/submit", body, token, timeout=120)
                self.say("Uploaded \"%s\" - a mod will review it" % data.name)
            except ServerError as ex:
                if ex.status == 0 and SUBMIT_DIR:     # every server is off: shared folder
                    try:
                        os.makedirs(SUBMIT_DIR, exist_ok=True)
                        with open(unique_level_path(data.name, SUBMIT_DIR), "w") as f:
                            json.dump(j, f)
                        self.say("The server is off - \"%s\" went to the shared uploads "
                                 "folder instead" % data.name)
                        return
                    except OSError:
                        pass
                self.say("Upload failed: %s" % ex)
        run_bg(send)

    # ---- MY ONLINE LEVELS: change a level of yours that's online -------------------
    def go_myonline(self, kind=None):
        """MY ONLINE LEVELS (kind "online") or MY MAIN LEVELS (kind "main") - the same
        screen, listing your levels in levels/ or in main_levels/.  No kind: the same
        one as last time (refreshing it)."""
        if kind:
            self.my_kind = kind
        if not self.server_user:
            self.say("Sign in first to see your %s levels" % self.my_kind)
            return
        self.my_online = {"status": "loading"}
        out, token = self.my_online, self.server_user["token"]

        def fetch():
            try:
                out["levels"] = server_call("GET", "/api/my_levels", token=token)["levels"]
                out["status"] = "ok"
            except (ServerError, KeyError, TypeError) as ex:
                out["err"] = str(ex)
                out["status"] = "error"
        run_bg(fetch)
        self.show_myonline()

    def show_myonline(self, sel=0):
        o = self.my_online
        self.my_online_shown = (id(o), o.get("status"))
        st = o.get("status")
        main = self.my_kind == "main"
        levels = [lv for lv in o.get("levels") or [] if bool(lv.get("main")) == main]
        if st != "ok" or not levels:
            none = (("None of your levels are main levels yet",
                     "A mod can make an online level of yours a main level")
                    if main else ("You don't have any levels online yet",
                                  "Upload one with U on the BUILD LEVELS screen"))
            msg = {"loading": ("Asking the server for your levels...", ""),
                   "error": (o.get("err", "Couldn't get your levels"), "R: try again"),
                   "ok": none}.get(st, ("", ""))
            self.set_list("myonline", [{"type": "online_msg", "name": msg[0], "sub": msg[1],
                                        "tag": "", "col": (150, 160, 200), "modes": [],
                                        "best": None}])
            return
        items = []
        for lv in levels:
            rating = lv.get("rating") or "UNRATED"
            sub = "v%s  -  %s" % (lv.get("version", "1.0"),
                                  lv.get("description") or "no description")
            if lv.get("pending"):
                sub = "v%s  -  your change is waiting for review" % lv.get("version", "1.0")
            if main:                                # (its difficulty is set by the admins)
                items.append({"type": "my_online", "info": lv, "name": lv["name"],
                              "sub": sub, "tag": "MAIN LEVEL", "col": (255, 210, 90),
                              "modes": [], "best": None})
                continue
            items.append({"type": "my_online", "info": lv, "name": lv["name"], "sub": sub,
                          "tag": rating, "col": DIFF_COLOR.get(rating, (150, 155, 185)),
                          "modes": [], "best": None})
        self.set_list("myonline", items, sel)

    OL_ROWS = [("name", "Name"), ("desc", "Description"), ("song", "Song"),
               ("lvl", "The level"), ("major", "Major update"), ("req", "Ask for a difficulty")]
    OL_CHOICES = ("song", "lvl", "major", "req")

    def ol_songs(self):
        """Songs in the repo's music folder (for the Song choice)."""
        o = self.online_songs
        return [n for n, _ in o.get("songs", [])] if o.get("status") == "ok" else []

    def open_olform(self, info):
        self.custom = load_custom_levels(LEVEL_DIR)
        self.fetch_online_songs()                  # (for the Song choice)
        self.olform = {"info": info, "name": info["name"], "desc": info.get("description", ""),
                       "song": 0, "lvl": 0, "major": False, "req": 0, "sel": 0, "err": "",
                       "busy": False, "result": None}
        self.state = "olform"

    def ol_value(self, key):
        f = self.olform
        v = f["info"].get("version", "1.0")
        if key == "name":
            return f["name"]
        if key == "desc":
            return f["desc"] or "(none)"
        if key == "song":
            cur = f["info"].get("music") or ""
            if f["song"] == 0:
                return "Keep: " + (song_title(cur) if cur else "no song")
            if f["song"] == 1:
                return "No song"
            songs = self.ol_songs()
            return song_title(songs[f["song"] - 2]) if f["song"] - 2 < len(songs) else "?"
        if key == "lvl":
            return ("Keep the online one" if not f["lvl"]
                    else "Replace with: " + self.custom[f["lvl"] - 1].name)
        if key == "major":
            if not f["lvl"]:
                return "(only for a new level)"
            a, b = parse_version(v)
            return ("YES  -  v%s -> v%d.0" % (v, a + 1) if f["major"]
                    else "no  -  v%s -> v%d.%d" % (v, a, b + 1))
        if f["info"].get("main"):
            return "(a main level's difficulty is set by a mod)"
        return "No request" if not f["req"] else MAIN_DIFFICULTIES[f["req"] - 1]

    def ol_change(self, key, d):
        f = self.olform
        if key == "song":
            f["song"] = (f["song"] + d) % (len(self.ol_songs()) + 2)
        elif key == "lvl":
            f["lvl"] = (f["lvl"] + d) % (len(self.custom) + 1)
        elif key == "major":
            f["major"] = not f["major"]
        elif key == "req" and not f["info"].get("main"):
            f["req"] = (f["req"] + d) % (len(MAIN_DIFFICULTIES) + 1)

    def ol_geom(self):
        box = pygame.Rect(0, 0, 800, 420)
        box.center = (W // 2, H // 2 + 36)
        rows = [pygame.Rect(box.x + 24, box.y + 62 + i * 46, box.w - 48, 40)
                for i in range(len(self.OL_ROWS))]
        send = pygame.Rect(box.x + 24, box.bottom - 58, 220, 42)
        back = pygame.Rect(box.right - 164, box.bottom - 58, 140, 42)
        return box, rows, send, back

    def ol_send(self):
        f = self.olform
        if f["busy"]:
            return
        info = f["info"]
        body = {"path": info["path"], "name": " ".join(f["name"].split()),
                "description": f["desc"].strip(),
                "request": MAIN_DIFFICULTIES[f["req"] - 1] if f["req"] else "",
                "major": f["major"] and bool(f["lvl"])}
        songs = self.ol_songs()
        if f["song"] == 1:
            body["music"] = ""                                     # no song
        elif f["song"] >= 2 and f["song"] - 2 < len(songs):
            body["music"] = songs[f["song"] - 2]                   # a song from the repo
        if not body["name"]:
            f["err"] = "The level needs a name"
            return
        if f["lvl"]:
            data = self.custom[f["lvl"] - 1]
            data.author = self.account or ""
            try:
                body["level"], song = self.share(data)  # (its song: by name, or its own file)
                if song:
                    body["song"] = self.song_payload(song)
            except OSError:
                f["err"] = "Couldn't read that level"
                return
        f["busy"], f["err"] = True, ""
        token = self.server_user["token"] if self.server_user else None

        def send():
            try:
                r = server_call("POST", "/api/my_levels/update", body, token, timeout=120)
                f["result"] = (True, "Sent! A mod will check it"
                               + ("  (it'll be v%s)" % r["version"]
                                  if r.get("version") != info.get("version") else ""))
            except ServerError as ex:
                f["result"] = (False, str(ex))
        run_bg(send)

    def olform_event(self, e):
        f = self.olform
        n = len(self.OL_ROWS)
        box, rows, send_r, back_r = self.ol_geom()
        if e.type == pygame.MOUSEBUTTONDOWN and e.button == 1:
            if send_r.collidepoint(e.pos):
                self.ol_send()
            elif back_r.collidepoint(e.pos):
                self.go_myonline()
            for i, r in enumerate(rows):
                if r.collidepoint(e.pos):
                    f["sel"] = i
                    key = self.OL_ROWS[i][0]
                    if key in self.OL_CHOICES:             # click: left half back, right on
                        self.ol_change(key, -1 if e.pos[0] < r.right - 180 else 1)
            return
        if e.type != pygame.KEYDOWN:
            return
        k = e.key
        key = self.OL_ROWS[f["sel"]][0] if f["sel"] < n else None
        cmd = e.mod & (pygame.KMOD_CTRL | pygame.KMOD_META)
        if k == pygame.K_ESCAPE:
            self.go_myonline()
        elif k in (pygame.K_UP,):
            f["sel"] = (f["sel"] - 1) % (n + 1)
        elif k in (pygame.K_DOWN, pygame.K_TAB):
            f["sel"] = (f["sel"] + 1) % (n + 1)
        elif k in (pygame.K_RETURN, pygame.K_KP_ENTER):
            if f["sel"] == n:
                self.ol_send()
            else:
                f["sel"] += 1
        elif key in self.OL_CHOICES and k in (pygame.K_LEFT, pygame.K_RIGHT):
            self.ol_change(key, -1 if k == pygame.K_LEFT else 1)
        elif key in ("name", "desc"):
            limit = NAME_MAX if key == "name" else DESC_MAX
            if k == pygame.K_BACKSPACE:
                f[key] = f[key][:-1]
            elif cmd and k == pygame.K_v:
                f[key] = (f[key] + self.clipboard_text())[:limit]
            elif e.unicode and e.unicode.isprintable() and not cmd and len(f[key]) < limit:
                f[key] += e.unicode
            f["err"] = ""

    def draw_olform(self):
        s = self.screen
        f = self.olform
        info = f["info"]
        self.draw_menu_bg()
        t = self.big.render("CHANGE A MAIN LEVEL" if self.olform["info"].get("main")
                            else "CHANGE A LEVEL", True, (255, 255, 255))
        s.blit(t, (W // 2 - t.get_width() // 2, 4))
        box, rows, send_r, back_r = self.ol_geom()
        rating = info.get("rating") or "UNRATED"
        pygame.draw.rect(s, (20, 24, 50), box, border_radius=14)
        pygame.draw.rect(s, DIFF_COLOR.get(rating, (150, 155, 185)), box, 3, border_radius=14)
        head = "%s  -  v%s  -  %s  -  online as %s" % (info["name"], info.get("version", "1.0"),
                                                      rating, info["path"])
        ht = self.small.render(head, True, (170, 180, 220))
        s.blit(ht, (box.centerx - ht.get_width() // 2, box.y + 14))
        if f["err"]:
            et = self.font.render(f["err"], True, (255, 110, 110))
            s.blit(et, (box.centerx - et.get_width() // 2, box.y + 36))
        elif info.get("pending"):
            pt = self.small.render("You already asked for a change - sending again replaces it",
                                   True, (255, 200, 90))
            s.blit(pt, (box.centerx - pt.get_width() // 2, box.y + 38))
        cursor = "|" if (pygame.time.get_ticks() // 450) % 2 == 0 else ""
        for i, ((key, label), r) in enumerate(zip(self.OL_ROWS, rows)):
            on = i == f["sel"]
            dim = key == "major" and not f["lvl"]
            pygame.draw.rect(s, (40, 46, 90) if on else (16, 19, 42), r, border_radius=8)
            pygame.draw.rect(s, (255, 230, 90) if on else (60, 68, 120), r, 2, border_radius=8)
            s.blit(self.font.render(label, True, (120, 125, 160) if dim else (255, 255, 255)),
                   (r.x + 12, r.centery - 9))
            val = self.ol_value(key) + (cursor if on and key in ("name", "desc") else "")
            if key in self.OL_CHOICES:
                val = "<  %s  >" % val
            col = (120, 125, 160) if dim else (DIFF_COLOR.get(val.strip("<> "), (255, 230, 120))
                                                if key == "req" else (255, 230, 120))
            vt = self.font.render(val, True, col)
            while vt.get_width() > r.w - 230 and len(val) > 4:      # (long descriptions)
                val = val[:-2]
                vt = self.font.render(val + "...", True, col)
            s.blit(vt, (r.right - 12 - vt.get_width(), r.centery - 9))
        mx, my = pygame.mouse.get_pos()
        for r, label, col, i in ((send_r, "SENDING..." if f["busy"] else "SEND FOR REVIEW",
                                  (90, 230, 120), len(self.OL_ROWS)),
                                 (back_r, "BACK", (200, 205, 230), -1)):
            hov = r.collidepoint((mx, my)) or f["sel"] == i
            pygame.draw.rect(s, (34, 40, 80) if hov else (16, 19, 42), r, border_radius=10)
            pygame.draw.rect(s, col, r, 3 if hov else 2, border_radius=10)
            tt = self.font.render(label, True, col)
            s.blit(tt, (r.centerx - tt.get_width() // 2, r.centery - tt.get_height() // 2))
        h = self.small.render("UP/DOWN: choose   type: name / description   LEFT/RIGHT: change"
                              "   ENTER: next / send   ESC: back", True, (130, 140, 180))
        s.blit(h, (W // 2 - h.get_width() // 2, H - 20))
        self.present()

    def card_buttons(self, slot):
        r = self.card_rect(slot)
        return {"copy": pygame.Rect(r.right - 176, r.bottom - 34, 76, 24),
                "export": pygame.Rect(r.right - 94, r.bottom - 34, 78, 24)}

    def open_folder(self, path):
        try:
            os.makedirs(path, exist_ok=True)
            if sys.platform == "darwin":
                subprocess.Popen(["open", path])
            elif sys.platform.startswith("win"):
                os.startfile(path)
            else:
                subprocess.Popen(["xdg-open", path])
            return True
        except Exception:
            self.say("Couldn't open the folder: " + path)
            return False

    def import_level(self, path):
        """Copy a level .json (e.g. dragged onto the window) into the Other Levels folder."""
        try:
            if not path.lower().endswith(".json"):
                raise ValueError("not a .json file")
            with open(path) as f:
                j = json.load(f)
            if not isinstance(j, dict) or not ({"cells", "portals", "start_mode"} & set(j)):
                raise ValueError("not a Python Dash level")
            data = LevelData.from_json(j)
            if data.music and not music_path(data.music):   # its song, next to the file?
                beside = os.path.join(os.path.dirname(path), os.path.basename(data.music))
                if os.path.isfile(beside) and data.music.lower().endswith(MUSIC_EXTS):
                    os.makedirs(MUSIC_DIR, exist_ok=True)
                    with open(beside, "rb") as src, \
                            open(os.path.join(MUSIC_DIR, os.path.basename(data.music)),
                                 "wb") as out:
                        out.write(src.read())
            os.makedirs(OTHER_DIR, exist_ok=True)
            base = slugify(data.name)
            dest = os.path.join(OTHER_DIR, base + ".json")
            i = 2
            while os.path.exists(dest):
                dest = os.path.join(OTHER_DIR, "%s-%d.json" % (base, i))
                i += 1
            with open(dest, "w") as f:
                json.dump(data.to_json(), f)
        except Exception:
            self.say("Couldn't import that file")
            return
        self.say("Imported: " + data.name)
        if self.state == "select":
            self.go_select(0, DOWNLOADED_TAB)     # show it on the Downloaded Levels tab
        elif self.state == "mylevels" and self.my_page == "templates":
            self.go_mylevels("templates")

    def open_editor(self, data, named):
        self.editor = Editor(self, data, named)
        self.state = "editor"

    def list_activate(self, i):
        if not (0 <= i < len(self.items)):
            return
        if self.state == "select":
            if self.tab == ONLINE_TAB:
                self.online_activate(i)
            else:
                d = self.levels[i]
                if isinstance(d, RankStub):           # a ranked online level: get it first
                    self.get_ranked_online(d, i)
                    return
                if (d.key.startswith("other:") and d.path
                        and self.ask_update(os.path.basename(d.path), d.name, i)):
                    return                          # a newer version is online: ask first
                need = getattr(d, "need_coins", 0)
                if need and self.coin_count("main") < need:
                    self.say("%s is locked - collect %d coins in main levels (you have %d)"
                             % (d.name, need, self.coin_count("main")))
                    return
                self.open_info(i)
            return
        it = self.items[i]
        if it.get("type") == "admin_folder":
            self.open_folder(MAIN_DIR)
            return
        if it.get("type") == "submit_folder":
            self.open_folder(SUBMIT_DIR)
            return
        if it.get("type") in ("admin_level", "admin_builtin"):
            self.open_main_setup(it)
            return
        t = it["type"]
        if t == "setting":
            key = it["key"]
            if key == "merge_guest":
                self.merge_guest()
                self.items = self.settings_items()
                self.sel = min(self.sel, len(self.items) - 1)
                return
            if key == "account":
                if self.account:
                    self.sign_out()
                    self.open_settings(self.settings_return)
                else:
                    self.open_account("signin", back="settings")
                return
            self.settings[key] = not self.settings[key]
            if key == "fullscreen":
                self.apply_fullscreen()
            self.save_settings()
            self.items = self.settings_items()
            return
        if t == "new":
            self.open_editor(LevelData("My Level"), named=False)
        elif t == "templates":
            self.go_mylevels("templates")
        elif t == "myonline":
            self.go_myonline("online")
        elif t == "mymain":
            self.go_myonline("main")
        elif t == "my_online":
            self.open_olform(it["info"])
        elif t == "custom":
            self.open_editor(it["data"], named=True)
        elif t == "template":
            data = level_to_data(Level(it["level"]), ("Copy of " + it["level"].name)[:28])
            self.open_editor(data, named=False)
            self.editor.dirty = True

    def list_back(self):
        if self.state == "settings":
            self.close_settings()
        elif self.state == "mylevels" and self.my_page == "templates":
            self.go_mylevels("list")
        elif self.state == "admin":
            self.go_home()
        elif self.state == "myonline":
            self.go_mylevels("list", 3 if self.my_kind == "main" else 2)
        else:
            self.go_home()

    def delete_selected(self):
        """DELETE twice removes a level file (yours or imported) - never a built-in."""
        if self.state not in ("select", "mylevels") or not (0 <= self.sel < len(self.items)):
            return
        if self.state == "mylevels" and self.my_page != "list":
            return
        path = self.items[self.sel].get("path")
        if not path:
            return
        if self.confirm_del == self.sel:
            try:
                os.remove(path)
            except OSError:
                pass
            self.say("Level deleted")
            if self.state == "select":
                self.go_select(max(0, self.sel - 1))
            else:
                self.go_mylevels("list", self.sel - 1)
        else:
            self.confirm_del = self.sel

    # ---- level flow ---------------------------------------------------------------
    def begin_play(self, level):
        self.level = level
        self.palette = list(level.palette)
        self.paused = False
        self.new_unlocks = []
        self.attempt = 1
        self.particles = []
        self.state = "play"
        first = level.sections[0][0]
        self._sprite_cache = {}         # (zoomed-out / grown objects, drawn for this level)
        self.bg = list(VAULT_BG if level.theme == "vault" else BG[first])
        self.accent = list(VAULT_GOLD if level.theme == "vault" else ACCENT[first])
        self.input_lock = True          # ignore the key that started the level

    def start_level(self, idx, from_online=False):
        self.play_from_online = from_online
        self.play_from_events = False
        self.level_idx = idx
        self.practice = self.settings["default_practice"]
        self.playtest = False
        self.playtest_sec, self.playtest_x = 0, None
        self.assisted = False
        d = self.levels[idx]
        if d.key.startswith("other:") and not self.save.get(d.key + "#played"):
            self.save[d.key + "#played"] = True      # (playing an online level lets you vote)
            write_save(self.save)
        self.begin_play(Level(d))
        self.spawn(0)

    def start_playtest(self, data, from_x=None):
        defn = LevelDef(data.name or "Untitled", "CUSTOM", "", lambda lv, d=data: d.build(lv))
        level = Level(defn)
        self.playtest = True
        self.practice = True
        sec, px = 0, None
        if from_x is not None:
            px = max(float(from_x), 3.0 * B)
            sec = max(0, bisect.bisect_right(level.starts_px, px) - 1)
        self.playtest_sec, self.playtest_x = sec, px
        self.assisted = False
        self.begin_play(level)
        self.spawn(sec)

    def back_from_play(self):
        self.particles = []
        self.stop_music()
        if self.playtest:
            self.state = "editor"
        elif getattr(self, "play_from_events", False):   # back to EVENTS
            self.play_from_events = False
            self.state = "events"
            self.reload_levels()
        elif self.play_from_online:           # back to the Online tab, where you were
            self.play_from_online = False
            self.online_typing = False
            self.go_select(self.online_sel.get(self.online_sec, 0), ONLINE_TAB)
        else:
            self.go_select(self.level_idx)

    def spawn(self, sec):
        self.cp_section = sec
        self.finished = False
        p = self.player
        kept = p.coins
        p.respawn(self.level, sec)
        if self.playtest_x is not None and sec == self.playtest_sec:
            p.x = self.playtest_x
            p.speed_mult = self.level.speed_at(p.x)
        else:
            row = self.level.checkpoints[sec].get("row") if sec < len(
                self.level.checkpoints) else None
            if row is not None:                # a checkpoint placed in this portal
                half = p.h / 2
                top = FLOOR - (row + 1) * B
                if p.mode in ("cube", "robot", "ball", "spider"):   # standing in its cell
                    p.y = top + B - half
                    p.on_ground = True
                else:
                    p.y = top + B / 2
                    p.on_ground = False
                p.y = max(self.level.ceil_y + half, min(FLOOR - half, p.y))
        p.wave_hold = self.settings["wave_hold"]
        if self.practice:          # practice keeps the coins you got before the checkpoint
            p.coins = frozenset(k for k in kept if k[0] * B < p.x)
        self.after_spawn()

    def after_spawn(self):
        """Everything that follows putting the player somewhere new."""
        p = self.player
        self.twin = None
        if self.level.dual_at(p.x):            # inside a symmetry section: two of you
            self.set_dual(True)
        self.level.reset_runtime(p.x)
        self.follow_camera(snap=True)
        self.start_level_music()

    # ---- dual mode (symmetry portals) and checkpoints ----------------------------
    def set_dual(self, on):
        """Symmetry portal: a second you on the other side, in the same game mode with
        inverse gravity; both move on the same clicks.  Unsymmetry portal: back to one."""
        p = self.player
        if not on:
            self.twin = None
            return
        if self.twin:
            return
        t = p.clone()
        t.twin = True
        t.g = -p.g
        t.y = self.level.ceil_y + FLOOR - p.y          # (mirrored top to bottom)
        t.vy = -p.vy
        t.dash = 0
        t.on_ground = False
        self.twin = t
        self.burst(p.x, t.y, (255, 150, 60), 14)

    def warp_to(self, i):
        """Warp (1-9) to checkpoint i: 0 is the start (R), so 1 is the first mode portal
        - at the checkpoint placed in it, if there is one."""
        self.spawn(self.level.checkpoints[i]["sec"])

    # ---- music ----------------------------------------------------------------------
    def mixer_ready(self):
        if self.music_ok is None:
            try:
                if not pygame.mixer.get_init():
                    pygame.mixer.init()
                self.music_ok = True
            except pygame.error:
                self.music_ok = False
        return self.music_ok

    def play_music(self, path, start=0.0, force=False):
        if not path or not (force or self.settings["music"]) or not self.mixer_ready():
            return False
        try:
            if self.music_on != path:
                pygame.mixer.music.load(path)
                self.music_on = path
            try:
                pygame.mixer.music.play(start=max(0.0, start))
            except pygame.error:                     # some formats can't seek
                pygame.mixer.music.play()
            return True
        except pygame.error:
            self.music_on = None
            self.say("Couldn't play the song")
            return False

    def get_missing_song(self):
        """The level's song isn't in your music folder: try to download it from the
        repo's music folder; it starts playing when it arrives."""
        lv = self.level
        name = os.path.basename(getattr(lv, "music_name", "") or "")
        if not name or lv.music or name in self.songs_asked:
            return
        self.songs_asked.add(name)

        def get():
            try:
                path = download_song(name)
            except Exception:
                return                              # (not in the repo either)
            self.song_arrived = (lv, path)
        run_bg(get)

    def start_level_music(self):
        if self.level and not self.level.music and getattr(self.level, "music_name", ""):
            self.get_missing_song()
        if self.level and self.level.music and self.settings["music"]:
            self.play_music(self.level.music, self.level.time_at(self.player.x))
        else:
            self.stop_music()

    def stop_music(self):
        if self.music_on and self.music_ok:
            try:
                pygame.mixer.music.stop()
            except pygame.error:
                pass

    def pause_music(self):
        if self.music_on and self.music_ok:
            try:
                pygame.mixer.music.pause()
            except pygame.error:
                pass

    def resume_music(self):
        if self.music_on and self.music_ok:
            try:
                pygame.mixer.music.unpause()
            except pygame.error:
                pass

    @staticmethod
    def clipboard_text():
        try:
            if hasattr(pygame, "scrap"):
                if not pygame.scrap.get_init():
                    pygame.scrap.init()
                t = pygame.scrap.get_text() if hasattr(pygame.scrap, "get_text") else None
                if t is None:
                    raw = pygame.scrap.get("text/plain;charset=utf-8") or \
                        pygame.scrap.get(pygame.SCRAP_TEXT)
                    t = raw.decode("utf-8", "ignore") if raw else ""
                return t.replace("\x00", "").strip()
        except Exception:
            pass
        return ""

    def follow_camera(self, snap=False):
        """Tall levels: the view slides up and down to keep the player on screen.  A
        level whose ceiling fits on screen never moves (camy stays 0)."""
        lv = self.level
        top = max(0.0, CEIL - lv.ceil_y)              # how far up the view can go
        shift = getattr(lv, "cam_dy", 0.0) * B         # (camera triggers: + = look up)
        if top <= 0:
            self.camy = shift
            return
        target = max(0.0, min(top, H * 0.48 - self.player.y)) + shift
        if snap:
            self.camy = target
        else:
            self.camy += (target - self.camy) * 0.18

    def respawn(self):
        self.attempt += 1
        if not self.practice:               # a fresh attempt from the start: clean again
            self.assisted = False           # (practice respawns at a checkpoint: still not)
        # practice: back to the last mode portal you passed (at its checkpoint, if one is
        # placed in it)
        self.spawn(self.cp_section if self.practice else self.playtest_sec)

    def progress_pct(self):
        total = self.level.end_col * B
        return max(0, min(100, int(self.player.x / total * 100)))

    def record_best(self, pct):
        # practice runs, editor playtests and assisted attempts (noclip / warping / any
        # practice mode during the attempt) never count toward best % or completion
        if self.practice or self.playtest or self.assisted:
            return
        key = self.levels[self.level_idx].key
        if pct > self.save.get(key, 0):
            self.save[key] = pct
            write_save(self.save)

    def record_coins(self):
        """Coins only count when you finish the level in normal mode."""
        if self.practice or self.playtest or self.assisted or not self.player.coins:
            return
        key = self.levels[self.level_idx].key + "#coins"
        have = {tuple(c) for c in self.save.get(key, [])}
        new = have | set(self.player.coins)
        if new != have:
            self.save[key] = sorted(list(c) for c in new)
            write_save(self.save)
            self.say("Coins saved: %d / %d" % (len(new), len(self.level.coins)))

    def burst(self, x, y, color, n=10, size=0):
        for _ in range(n):
            ang = random.uniform(0, math.tau)
            spd = random.uniform(1.5, 5)
            pt = [x, y, math.cos(ang) * spd, math.sin(ang) * spd, random.randint(12, 20), color]
            if size:
                pt += [0.4, size]                   # (gravity as usual, its own size)
            self.particles.append(pt)

    def kill(self):
        p = self.player
        if self.noclip or not p.alive:
            return
        p.alive = False
        self.dead_timer = 40
        self.stop_music()
        self.record_best(self.progress_pct())
        col = ACCENT[p.mode]
        who = self.twin if (self.killer == "twin" and self.twin) else p   # (who crashed)
        for _ in range(36):
            ang = random.uniform(0, math.tau)
            spd = random.uniform(2, 9)
            self.particles.append([who.x, who.y, math.cos(ang) * spd,
                                   math.sin(ang) * spd - 2,
                                   random.randint(25, 45), col])

    def is_held(self):
        keys = pygame.key.get_pressed()
        raw = bool(keys[pygame.K_SPACE] or keys[pygame.K_UP] or keys[pygame.K_w]
                   or pygame.mouse.get_pressed()[0])
        if self.input_lock:
            if raw:
                return False
            self.input_lock = False
        return raw

    # ---- events -----------------------------------------------------------------
    def handle_event(self, e):
        if e.type == pygame.QUIT:
            self.quit()
        if e.type == pygame.FINGERDOWN:
            self.touch_seen = True
        elif e.type == pygame.KEYDOWN and not getattr(e, "virtual", False):
            self.keys_seen = True             # (not the web version's phone keyboard)
        if e.type == pygame.DROPFILE:               # drag a level .json onto the window
            if self.state == "admin" and e.file.lower().endswith(".json"):
                self.admin_import(e.file)
            elif self.state == "editor" and e.file.lower().endswith(MUSIC_EXTS):
                if self.editor.attach_music(e.file) and self.editor.modal == "songs":
                    self.editor.rescan_songs()
            elif e.file.lower().endswith(MUSIC_EXTS):
                self.say("Open a level in the editor, then drop a song on it to attach it")
            else:
                self.import_level(e.file)
            return
        if e.type == pygame.KEYDOWN and self.is_fullscreen_hotkey(e):
            self.toggle_fullscreen()
            return
        if (e.type == pygame.MOUSEBUTTONDOWN and e.button == 1 and self.state != "play"
                and FS_BUTTON.collidepoint(e.pos)):
            self.toggle_fullscreen()
            return
        st = self.state
        if st == "home":
            self.home_event(e)
        elif st == "mainsetup":
            self.msetup_event(e)
        elif st == "olform":
            self.olform_event(e)
        elif st in ("select", "mylevels", "settings", "admin", "myonline"):
            self.list_event(e)
        elif st == "editor":
            self.editor.handle(e)
        elif st == "skins":
            self.skins_event(e)
        elif st == "skindesign":
            self.designer_event(e)
        elif st == "events":
            self.events_event(e)
        elif st == "levelinfo":
            self.info_event(e)
        elif st == "account":
            self.account_event(e)
        else:
            self.play_event(e)

    def home_rect(self, i):
        r = pygame.Rect(0, 0, 340, 38)
        r.midtop = (W // 2, 184 + i * 42)
        return r

    def home_activate(self, i):
        if i == 0:
            self.go_select()
        elif i == 1:
            self.go_mylevels()
        elif i == 2:
            self.open_skins()
        elif i == 3:
            self.open_events()
        elif i == 4:
            if self.open_folder(MUSIC_DIR):
                self.say("Put .mp3 / .ogg / .wav files in this folder, then pick them "
                         "in the editor with SONGS")
        elif i == 5:
            self.open_settings("home")
        else:
            self.quit()

    def account_buttons(self):
        """Top-left of the home screen: SIGN IN + SIGN UP, or SIGN OUT when signed in."""
        if self.account:
            b = {"signout": pygame.Rect(12, 8, 110, 32),
                 "password": pygame.Rect(128, 8, 120, 32)}
            if self.is_admin():
                b["admin"] = pygame.Rect(254, 8, 140, 32)
            return b
        return {"signin": pygame.Rect(12, 8, 104, 32), "signup": pygame.Rect(122, 8, 104, 32)}

    def home_event(self, e):
        n = len(HOME_BUTTONS)
        if (e.type == pygame.MOUSEBUTTONDOWN and e.button == 1
                and self.event_banner()[0].collidepoint(e.pos)) or (
                e.type == pygame.KEYDOWN and e.key == pygame.K_e):
            self.open_events()
            return
        if e.type == pygame.MOUSEBUTTONDOWN and e.button == 1:
            for key, r in self.account_buttons().items():
                if r.collidepoint(e.pos):
                    if key == "signout":
                        self.sign_out()
                    elif key == "admin":
                        self.go_admin()
                    elif key == "password":
                        self.open_account("password")
                    else:
                        self.open_account(key)
                    return
        if e.type == pygame.KEYDOWN:
            if e.key in (pygame.K_UP, pygame.K_w):
                self.sel = (self.sel - 1) % n
            elif e.key in (pygame.K_DOWN, pygame.K_s):
                self.sel = (self.sel + 1) % n
            elif e.key in (pygame.K_RETURN, pygame.K_KP_ENTER, pygame.K_SPACE):
                self.home_activate(self.sel)
            elif e.key == pygame.K_ESCAPE:
                self.quit()
        elif e.type == pygame.MOUSEMOTION:
            for i in range(n):
                if self.home_rect(i).collidepoint(e.pos):
                    self.sel = i
        elif e.type == pygame.MOUSEBUTTONDOWN and e.button == 1:
            for i in range(n):
                if self.home_rect(i).collidepoint(e.pos):
                    self.home_activate(i)

    def card_geom(self):
        """(top, card height, gap): the level-select screen has a tab bar above its cards."""
        if self.state == "select":
            return (166, 64, 4) if self.tab in (ONLINE_TAB, RANKS_TAB) else (134, 64, 4)
        return (CARD_TOP, CARD_H, CARD_GAP)

    def card_rect(self, slot):
        top, h, gap = self.card_geom()
        return pygame.Rect(CARD_X, top + slot * (h + gap), CARD_W, h)

    def card_at(self, pos):
        for slot in range(VISIBLE_CARDS):
            i = self.scroll + slot
            if i < len(self.items) and self.card_rect(slot).collidepoint(pos):
                return i
        return None

    def tab_rect(self, i):
        w = (W - 100) // len(TAB_NAMES)
        return pygame.Rect(50 + i * w, 98, w - 6, 28)

    @staticmethod
    def online_sec_rect(i):
        """The Online tab's section buttons (BROWSE, NEWEST 20), the search box, and
        (i = 3) the difficulty sorter."""
        if i < 2:
            return pygame.Rect(50 + i * 150, 132, 144, 28)
        if i == 2:
            return pygame.Rect(350, 132, 344, 28)
        return pygame.Rect(700, 132, W - 750, 28)

    def diff_label(self):
        picked = [d for d in DIFF_CHECKS if d in self.online_diffs]
        if not picked:
            label = "DIFFICULTY: ALL"
        elif len(picked) <= 2:
            label = ", ".join(picked)
        else:
            label = "%d DIFFICULTIES" % len(picked)
        return label + ("  " + {"easy_first": "(easy 1st)", "hard_first": "(hard 1st)"}
                        .get(self.online_sort, "")).rstrip()

    def diff_panel_rects(self):
        """The open checklist: its box, the sort buttons, then a row per rating."""
        top = self.online_sec_rect(3)
        box = pygame.Rect(top.x, top.bottom + 4, top.w, 74 + len(DIFF_CHECKS) * 28 + 40)
        sw = (box.w - 20) // len(DIFF_SORTS)
        sorts = [pygame.Rect(box.x + 10 + i * sw, box.y + 22, sw - 4, 24)
                 for i in range(len(DIFF_SORTS))]
        rows = [pygame.Rect(box.x + 8, box.y + 72 + i * 28, box.w - 16, 26)
                for i in range(len(DIFF_CHECKS))]
        clear = pygame.Rect(box.x + 12, box.bottom - 34, box.w - 24, 26)
        return box, sorts, rows, clear

    def toggle_diff(self, d):
        self.online_diffs ^= {d}
        self.online_sel[self.online_sec] = 0
        self.go_select(0, ONLINE_TAB)

    def set_sort(self, key):
        self.online_sort = key
        self.online_sel[self.online_sec] = 0
        self.go_select(0, ONLINE_TAB)

    def diff_panel_event(self, e):
        """Clicks and keys while the difficulty checklist is open."""
        box, sorts, rows, clear = self.diff_panel_rects()
        if e.type == pygame.MOUSEBUTTONDOWN and e.button in (1, 3):
            for (key, _), r in zip(DIFF_SORTS, sorts):
                if r.collidepoint(e.pos):
                    self.set_sort(key)
                    return
            for d, r in zip(DIFF_CHECKS, rows):
                if r.collidepoint(e.pos):
                    self.diff_panel = DIFF_CHECKS.index(d)
                    self.toggle_diff(d)
                    return
            if clear.collidepoint(e.pos):
                self.online_diffs = set()
                self.go_select(0, ONLINE_TAB)
                return
            if not box.collidepoint(e.pos):    # clicked outside: close it
                self.diff_panel = None
            return
        if e.type == pygame.MOUSEWHEEL:
            return
        if e.type != pygame.KEYDOWN:
            return
        k, n = e.key, len(DIFF_CHECKS)
        if k in (pygame.K_ESCAPE, pygame.K_t, pygame.K_RETURN, pygame.K_KP_ENTER):
            self.diff_panel = None
        elif k in (pygame.K_UP, pygame.K_w):
            self.diff_panel = (self.diff_panel - 1) % n
        elif k in (pygame.K_DOWN, pygame.K_s):
            self.diff_panel = (self.diff_panel + 1) % n
        elif k in (pygame.K_SPACE, pygame.K_x):
            self.toggle_diff(DIFF_CHECKS[self.diff_panel])
        elif k in (pygame.K_LEFT, pygame.K_RIGHT, pygame.K_a, pygame.K_d):
            keys = [key for key, _ in DIFF_SORTS]
            step = -1 if k in (pygame.K_LEFT, pygame.K_a) else 1
            self.set_sort(keys[(keys.index(self.online_sort) + step) % len(keys)])
        elif k == pygame.K_c:
            self.online_diffs = set()
            self.go_select(0, ONLINE_TAB)

    def draw_diff_panel(self):
        s = self.screen
        box, sorts, rows, clear = self.diff_panel_rects()
        mx, my = pygame.mouse.get_pos()
        sh = box.move(4, 5)
        pygame.draw.rect(s, (4, 4, 12), sh, border_radius=10)
        pygame.draw.rect(s, (20, 24, 50), box, border_radius=10)
        pygame.draw.rect(s, (255, 230, 90), box, 2, border_radius=10)
        t = self.tiny.render("SORT", True, (170, 180, 220))
        s.blit(t, (box.x + 12, box.y + 6))
        for (key, label), r in zip(DIFF_SORTS, sorts):
            on = key == self.online_sort
            pygame.draw.rect(s, (40, 46, 90) if on or r.collidepoint((mx, my)) else (16, 19, 42),
                             r, border_radius=6)
            pygame.draw.rect(s, (255, 230, 90) if on else (60, 68, 120), r, 2, border_radius=6)
            tt = self.micro.render(label, True, (255, 255, 255) if on else (160, 170, 210))
            s.blit(tt, (r.centerx - tt.get_width() // 2, r.centery - tt.get_height() // 2))
        t = self.tiny.render("SHOW  (none ticked = all)", True, (170, 180, 220))
        s.blit(t, (box.x + 12, rows[0].y - 20))
        for i, (d, r) in enumerate(zip(DIFF_CHECKS, rows)):
            hov = r.collidepoint((mx, my)) or i == self.diff_panel
            if hov:
                pygame.draw.rect(s, (40, 46, 90), r, border_radius=6)
            cb = pygame.Rect(r.x + 6, r.centery - 9, 18, 18)
            pygame.draw.rect(s, (8, 8, 20), cb, border_radius=4)
            pygame.draw.rect(s, DIFF_COLOR[d], cb, 2, border_radius=4)
            if d in self.online_diffs:                     # a tick
                pygame.draw.lines(s, DIFF_COLOR[d], False, [(cb.x + 3, cb.centery),
                                                            (cb.x + 7, cb.bottom - 4),
                                                            (cb.right - 3, cb.y + 3)], 3)
            n = sum(1 for lv in self.online.get("levels", [])
                    if (lv.get("rating") or "UNRATED") == d) \
                if self.online.get("status") == "ok" else None
            tt = self.small.render(d, True, DIFF_COLOR[d])
            s.blit(tt, (cb.right + 10, r.centery - tt.get_height() // 2))
            if n is not None:
                ct = self.tiny.render(str(n), True, (150, 160, 200))
                s.blit(ct, (r.right - ct.get_width() - 8, r.centery - ct.get_height() // 2))
        hov = clear.collidepoint((mx, my))
        pygame.draw.rect(s, (40, 46, 90) if hov else (16, 19, 42), clear, border_radius=6)
        pygame.draw.rect(s, (200, 205, 230), clear, 1, border_radius=6)
        tt = self.micro.render("C: CLEAR (SHOW ALL)", True, (220, 225, 245))
        s.blit(tt, (clear.centerx - tt.get_width() // 2, clear.centery - tt.get_height() // 2))

    def migrate_accounts(self):
        """Copy accounts made before accounts went online (on this computer, or in a folder
        picked by hand in an older version) into the shared folder, with their progress.
        A name that already exists online is left alone."""
        self.known_salts = {}
        sources = [(_read_local_accounts()["users"], None)]
        old = self.settings.get("accounts_folder")
        old_root = online_root(old) if old else None
        if old_root and os.path.abspath(old_root) != os.path.abspath(self.acc_root):
            sources.append((load_accounts(old_root)["users"], old_root))
        try:
            for sub in ("users", "progress"):
                os.makedirs(os.path.join(self.acc_root, sub), exist_ok=True)
        except OSError:
            return
        online = load_accounts(self.acc_root)
        for users, src_root in sources:
            for key, u in users.items():
                if not _user_ok(u):
                    continue
                self.known_salts.setdefault(key, set()).add(u["salt"])
                if key in online["users"]:
                    continue
                online["users"][key] = u
                if save_new_account(online, key, self.acc_root):
                    continue
                src = account_save_path(u, src_root)
                dst = account_save_path(u, self.acc_root)
                try:
                    if os.path.isfile(src) and not os.path.exists(dst):
                        with open(src, "rb") as fi, open(dst, "wb") as fo:
                            fo.write(fi.read())
                except OSError:
                    pass
        for key, u in online["users"].items():          # accounts already online
            self.known_salts.setdefault(key, set()).add(u["salt"])

    NEED_ONLINE = ("Accounts only work when Python Dash is in a shared online folder "
                   "(Google Drive, Dropbox or OneDrive) - move python_dash.py there")

    def list_event(self, e):
        if self.update_prompt and self.state == "select":
            self.update_prompt_event(e)
            return
        if (self.state == "select" and self.tab == RANKS_TAB and e.type == pygame.MOUSEBUTTONDOWN
                and e.button == 1 and self.ranks_bar_rect().collidepoint(e.pos)):
            self.reload_ranks()
            return
        n = len(self.items)
        online = self.state == "select" and self.tab == ONLINE_TAB
        if online and self.online_typing and e.type == pygame.KEYDOWN:
            self.online_type_event(e)
            return
        if online and self.diff_panel is not None:   # the difficulty checklist is open
            if e.type == pygame.MOUSEBUTTONDOWN and e.button == 1 \
                    and self.online_sec_rect(3).collidepoint(e.pos):
                self.diff_panel = None               # (its button closes it again)
                return
            self.diff_panel_event(e)
            return
        if online and e.type == pygame.KEYDOWN and e.key in (pygame.K_b, pygame.K_n,
                                                             pygame.K_f, pygame.K_SLASH):
            self.set_online_sec({pygame.K_b: "browse", pygame.K_n: "recent"}.get(
                e.key, "search"), typing=e.key in (pygame.K_f, pygame.K_SLASH))
            return
        if online and e.type == pygame.MOUSEBUTTONDOWN and e.button == 1:
            for i, (key, _) in enumerate(ONLINE_SECTIONS):
                if self.online_sec_rect(i).collidepoint(e.pos):
                    self.set_online_sec(key, typing=key == "search")
                    return
            if self.online_sec_rect(3).collidepoint(e.pos):
                self.online_typing = False
                self.diff_panel = 0                  # open the difficulty checklist
                return
            self.online_typing = False
        if online and e.type == pygame.KEYDOWN and e.key == pygame.K_t:
            self.diff_panel = 0
            return
        if e.type == pygame.KEYDOWN:
            k = e.key
            if k in (pygame.K_DELETE, pygame.K_BACKSPACE):
                self.delete_selected()
            else:
                self.confirm_del = None
                sel_state = self.state == "select"
                if k == pygame.K_ESCAPE or (k == pygame.K_TAB and self.state == "settings"):
                    self.list_back()
                elif sel_state and k in (pygame.K_LEFT, pygame.K_a):
                    self.set_tab((self.tab - 1) % len(TAB_NAMES))
                elif sel_state and k in (pygame.K_RIGHT, pygame.K_d, pygame.K_TAB):
                    self.set_tab((self.tab + 1) % len(TAB_NAMES))
                elif sel_state and k == pygame.K_o:
                    self.open_folder(OTHER_DIR)
                elif self.state == "mylevels" and k == pygame.K_c:
                    self.copy_selected()
                elif self.state == "mylevels" and k == pygame.K_e:
                    self.export_selected()
                elif self.state == "mylevels" and k == pygame.K_u:
                    self.upload_selected()
                elif self.state == "myonline" and k == pygame.K_r:
                    self.go_myonline()
                elif n == 0:
                    pass
                elif k in (pygame.K_UP, pygame.K_w):
                    self.sel = (self.sel - 1) % n
                elif k in (pygame.K_DOWN, pygame.K_s):
                    self.sel = (self.sel + 1) % n
                elif k in (pygame.K_RETURN, pygame.K_KP_ENTER, pygame.K_SPACE):
                    self.list_activate(self.sel)
                elif sel_state and self.tab == ONLINE_TAB and k == pygame.K_r:
                    self.fetch_online(force=True)
                    self.go_select(self.sel, ONLINE_TAB)
                elif sel_state and self.tab == RANKS_TAB and k == pygame.K_r:
                    self.reload_ranks()
                elif sel_state and self.tab == ONLINE_TAB:
                    pass
                elif sel_state and pygame.K_1 <= k <= pygame.K_9 and k - pygame.K_1 < n:
                    self.sel = k - pygame.K_1
                    self.list_activate(k - pygame.K_1)
            if self.state in ("select", "mylevels", "settings", "myonline"):
                self.fix_scroll()
        elif e.type == pygame.MOUSEMOTION:
            i = self.card_at(e.pos)
            if i is not None:
                if i != self.sel:
                    self.confirm_del = None
                self.sel = i
        elif e.type == pygame.MOUSEBUTTONDOWN and e.button == 1:
            if self.state == "select":
                for t in range(len(TAB_NAMES)):
                    if self.tab_rect(t).collidepoint(e.pos):
                        self.set_tab(t)
                        return
            if self.state == "mylevels" and self.my_page == "list":
                for slot in range(VISIBLE_CARDS):
                    i = self.scroll + slot
                    if i < n and self.items[i].get("type") == "custom":
                        btn = self.card_buttons(slot)
                        if btn["copy"].collidepoint(e.pos):
                            self.sel = i
                            self.copy_selected()
                            return
                        if btn["export"].collidepoint(e.pos):
                            self.sel = i
                            self.export_selected()
                            return
            i = self.card_at(e.pos)
            if i is not None:
                self.sel = i
                self.list_activate(i)
        elif e.type == pygame.MOUSEWHEEL:
            self.scroll = max(0, min(self.scroll - e.y, max(0, n - VISIBLE_CARDS)))

    # ---- pause menu ---------------------------------------------------------------------
    def text_entry_active(self):
        """Is a text box waiting for typing?  (The web version opens a phone's on-screen
        keyboard while it is.)"""
        st = self.state
        if st in ("account", "olform", "mainsetup"):
            return True
        if st == "skindesign":
            return bool(getattr(self, "des", {}).get("typing"))
        if st == "select":
            return bool(getattr(self, "online_typing", False))
        if st == "editor":
            ed = getattr(self, "editor", None)
            return bool(ed and ed.modal in ("save", "rename", "desc", "text", "group",
                                            "props"))
        return False

    def no_keyboard(self):
        """Playing by touch (a phone or tablet) without a keyboard: the P key's practice
        mode gets a button in the pause menu."""
        return (TOUCH_SCREEN or self.touch_seen) and not self.keys_seen

    def pause_labels(self):
        labels = ["RESUME", "RETRY"]
        if self.no_keyboard():
            labels.append("NORMAL MODE" if self.practice else "PRACTICE MODE")
        return labels + ["RETURN TO EDITOR" if self.playtest else "RETURN TO LEVEL SELECT"]

    def pause_rect(self, i):
        r = pygame.Rect(0, 0, 400, 56)
        if len(self.pause_labels()) > 3:
            r.midtop = (W // 2, 238 + i * 64)
        else:
            r.midtop = (W // 2, 250 + i * 72)
        return r

    def toggle_practice(self):
        self.practice = not self.practice
        if (not self.practice and self.assisted and not self.playtest
                and self.player.alive and not self.finished):
            self.say("Normal mode - but this attempt used practice, so it won't "
                     "count. Restart for a run that counts")

    def pause(self):
        if self.finished or self.paused:
            return
        self.paused = True
        self.pause_sel = 0
        self.pause_music()

    def resume(self):
        self.paused = False
        self.input_lock = True          # the click / key that resumed isn't a jump
        if self.player.alive:
            self.resume_music()

    def pause_activate(self, i):
        label = self.pause_labels()[i]
        if label == "RESUME":
            self.resume()
        elif label == "RETRY":                # start again (like R)
            self.paused = False
            self.input_lock = True
            self.restart()
        elif label in ("PRACTICE MODE", "NORMAL MODE"):   # (like P) and carry on
            self.toggle_practice()
            self.resume()
        else:
            self.paused = False
            self.back_from_play()

    def restart(self):
        """Start the level again from the beginning (R, RETRY, REPLAY)."""
        self.attempt += 1
        self.assisted = False
        self.spawn(self.playtest_sec)

    def finish_buttons(self):
        """The level-complete screen's buttons (so it works by touch too)."""
        a = pygame.Rect(0, 0, 220, 48)
        b = pygame.Rect(0, 0, 260, 48)
        y = H // 2 + (84 if self.run_tainted_msg() else 54)   # under the attempts count
        a.topright = (W // 2 - 10, y)
        b.topleft = (W // 2 + 10, y)
        return {"replay": a, "back": b}

    def run_tainted_msg(self):
        """The finish screen says the run doesn't count (practice / noclip / warping)."""
        return self.assisted and not self.practice and not self.playtest

    def pause_event(self, e):
        n = len(self.pause_labels())
        self.pause_sel = min(self.pause_sel, n - 1)   # (the PRACTICE button can go away)
        if e.type == pygame.KEYDOWN:
            if e.key in (pygame.K_ESCAPE, pygame.K_p):
                self.resume()
            elif e.key in (pygame.K_UP, pygame.K_w):
                self.pause_sel = (self.pause_sel - 1) % n
            elif e.key in (pygame.K_DOWN, pygame.K_s, pygame.K_TAB):
                self.pause_sel = (self.pause_sel + 1) % n
            elif e.key in (pygame.K_RETURN, pygame.K_KP_ENTER, pygame.K_SPACE):
                self.pause_activate(self.pause_sel)
        elif e.type == pygame.MOUSEMOTION:
            for i in range(n):
                if self.pause_rect(i).collidepoint(e.pos):
                    self.pause_sel = i
        elif e.type == pygame.MOUSEBUTTONDOWN and e.button == 1:
            for i in range(n):
                if self.pause_rect(i).collidepoint(e.pos):
                    self.pause_activate(i)
                    return

    def draw_pause(self):
        s = self.screen
        veil = pygame.Surface((W, H), pygame.SRCALPHA)
        veil.fill((70, 72, 82, 170))                   # translucent grey
        s.blit(veil, (0, 0))
        name = self.big.render(self.level.name, True, (255, 255, 255))
        if name.get_width() > W - 40:
            name = pygame.transform.smoothscale(
                name, (W - 40, int(name.get_height() * (W - 40) / name.get_width())))
        shadow = self.big.render(self.level.name, True, (20, 20, 30))
        if shadow.get_size() != name.get_size():
            shadow = pygame.transform.smoothscale(shadow, name.get_size())
        s.blit(shadow, (W // 2 - name.get_width() // 2 + 3, 63))
        s.blit(name, (W // 2 - name.get_width() // 2, 60))
        sub = self.mid.render("PAUSED", True, (225, 228, 240))
        s.blit(sub, (W // 2 - sub.get_width() // 2, 140))
        info = self.font.render("%d%%   attempt %d   %s" % (
            self.progress_pct(), self.attempt, "practice" if self.practice else "normal"),
            True, (205, 210, 225))
        s.blit(info, (W // 2 - info.get_width() // 2, 186))
        mx, my = pygame.mouse.get_pos()
        for i, label in enumerate(self.pause_labels()):
            r = self.pause_rect(i)
            on = i == self.pause_sel
            colr = (90, 230, 120) if i == 0 else (255, 210, 90)
            pygame.draw.rect(s, (52, 56, 72) if on else (36, 38, 50), r, border_radius=14)
            pygame.draw.rect(s, colr if on else (150, 152, 165), r, 4 if on else 2,
                             border_radius=14)
            t = self.mid.render(label, True, colr if on else (235, 236, 245))
            s.blit(t, (r.centerx - t.get_width() // 2, r.centery - t.get_height() // 2))
        h = self.small.render("ESC: resume    UP/DOWN + ENTER, or click", True, (200, 204, 220))
        s.blit(h, (W // 2 - h.get_width() // 2, H - 34))
        ver = self.small.render("v" + GAME_VERSION, True, (200, 204, 220))
        s.blit(ver, (W - ver.get_width() - 14, H - 34))

    def draw_pause_button(self):
        r = PAUSE_BUTTON
        hov = r.collidepoint(pygame.mouse.get_pos())
        pygame.draw.rect(self.screen, (40, 46, 90) if hov else (16, 19, 42), r, border_radius=6)
        pygame.draw.rect(self.screen, (200, 205, 230), r, 2, border_radius=6)
        for dx in (-5, 3):
            pygame.draw.rect(self.screen, (230, 232, 245), (r.centerx + dx, r.y + 7, 4, r.h - 14))

    def play_click(self):
        """A click while playing (count triggers can count them)."""
        if self.player.alive and not self.finished and not self.input_lock:
            self.level.click()

    def play_event(self, e):
        if self.paused:
            self.pause_event(e)
            return
        if e.type == pygame.MOUSEBUTTONDOWN and e.button == 1:
            if PAUSE_BUTTON.collidepoint(e.pos) and not self.finished:
                self.pause()
                return
            if self.finished:                         # level complete: its two buttons
                btn = self.finish_buttons()
                if btn["replay"].collidepoint(e.pos):
                    self.restart()
                elif btn["back"].collidepoint(e.pos):
                    self.back_from_play()
                return
            self.player.buffer = BUFFER_FRAMES
            if self.twin:
                self.twin.buffer = BUFFER_FRAMES
            self.play_click()
        if e.type == pygame.KEYDOWN:
            if e.key == pygame.K_ESCAPE:
                if self.finished:
                    self.back_from_play()
                else:
                    self.pause()
            elif e.key in (pygame.K_SPACE, pygame.K_UP, pygame.K_w):
                self.player.buffer = BUFFER_FRAMES
                if self.twin:
                    self.twin.buffer = BUFFER_FRAMES
                self.play_click()
            elif e.key in (pygame.K_RETURN, pygame.K_KP_ENTER) and self.finished:
                self.back_from_play()
            elif e.key == pygame.K_p:
                self.toggle_practice()
            elif e.key == pygame.K_h:
                self.show_hitboxes = not self.show_hitboxes
                self.save_settings()
            elif e.key == pygame.K_TAB:
                self.open_settings("play")
            elif e.key == pygame.K_n:
                self.say("Noclip is in Settings (TAB)")
            elif e.key == pygame.K_r:
                self.restart()
            elif pygame.K_1 <= e.key <= pygame.K_9:
                idx = e.key - pygame.K_1 + 1    # 1 = the second checkpoint (R restarts)
                if not self.settings["warp"]:
                    self.say("Level warping is off - enable it in Settings (TAB)")
                elif idx < len(self.level.checkpoints):
                    self.warp_to(idx)
                    self.assisted = True        # warped: this attempt won't count
                else:
                    self.say("This level has %d checkpoint%s to warp to" % (
                        len(self.level.checkpoints) - 1,
                        "" if len(self.level.checkpoints) == 2 else "s"))

    # ---- update -------------------------------------------------------------------
    def update(self):
        self.menu_t += 1
        self.server_sync_update()
        if self.song_arrived:                     # a missing song finished downloading
            lv, path = self.song_arrived
            self.song_arrived = None
            if lv is self.level:
                lv.music = path
                if self.state == "play" and self.player.alive and not self.finished:
                    self.start_level_music()
        self.remember_online_files()
        if self.state == "myonline" and self.my_online_shown != (
                id(self.my_online), self.my_online.get("status")):
            self.show_myonline(self.sel)          # (the list arrived from the server)
        if self.state == "olform" and self.olform.get("result"):
            ok, msg = self.olform["result"]
            self.olform["result"] = None
            self.olform["busy"] = False
            if ok:
                self.say(msg)
                self.go_myonline()
            else:
                self.olform["err"] = msg
        if self.hardest["status"] == "ok" and not self.hardest_applied:
            self.hardest_applied = True
            if set_ranks(self.hardest.get("ranks", [])):
                self.ranks_time = time.time()
                self.online_seen = None     # (look up ranked online levels again)
                self.check_top1()           # the Top 1 demon may have changed
                if self.ranks_reload_asked:
                    self.say("Ranks reloaded")
            elif self.ranks_reload_asked:
                self.say("The hardest-levels list on GitHub has no levels in it")
            self.ranks_reload_asked = False
            if self.state == "select" and self.tab == RANKS_TAB:
                self.go_select(self.sel, RANKS_TAB)
        if self.hardest["status"] == "error" and self.ranks_reload_asked:
            self.ranks_reload_asked = False
            self.say("Couldn't reload the ranks - check your internet connection")
        if (self.state == "select" and self.tab == RANKS_TAB
                and self.online.get("status") in ("ok", "error")
                and self.online_seen != self.online.get("status")
                and any(r.get("kind") == "online" for r in RANKED_LEVELS)):
            self.online_seen = self.online.get("status")      # (ranked online levels found)
            self.go_select(self.sel, RANKS_TAB)
            self.check_top1()
        if (self.state == "select" and self.tab == ONLINE_TAB
                and self.items and self.items[0].get("type") == "online_msg"
                and self.online["status"] in ("ok", "error")
                and self.items[0].get("name") != self.online_items()[0].get("name")):
            self.go_select(self.sel, ONLINE_TAB)
        if self.repo_main["status"] == "ok" and not self.repo_main_applied:
            self.repo_main_applied = True     # new main levels from the repo arrived
            self._mode_cache.clear()
            if self.state == "select" and self.tab != ONLINE_TAB:
                self.go_select(self.sel)
        if self.events_dl["status"] == "ok" and not self.events_applied:
            self.events_applied = True        # events.json arrived
            set_events(self.events_dl["data"])
            if self.state == "events":
                self.ev_sel = min(getattr(self, "ev_sel", 0), max(0, len(EVENTS) - 1))
        if self.repo_skins["status"] == "ok" and not self.repo_skins_applied:
            self.repo_skins_applied = True    # player-made skins from the repo arrived
            set_custom_skins(read_skin_folder(REPO_SKINS_DIR))
            if self.state == "skins":
                self.set_skin_mode(self.skin_mode)
            before = getattr(self, "skins_reloading", None)
            if before is not None:            # (the player pressed RELOAD)
                self.skins_reloading = None
                n = custom_skin_types() - before
                self.say("%d new skin%s!" % (n, "" if n == 1 else "s") if n > 0 else
                         "Skins are up to date")
        if self.repo_skins["status"] == "error" and getattr(self, "skins_reloading", None) \
                is not None:
            self.skins_reloading = None
            self.say("Couldn't reach GitHub - showing the skins you have")
        if self.toast_t > 0:
            self.toast_t -= 1
        if self.state == "admin":             # notice files dropped into the folder
            self.admin_scan += 1
            if self.admin_scan % 60 == 0 and len(load_custom_levels(MAIN_DIR)) != self.admin_files:
                self.go_admin(self.sel)
        if self.state == "editor":
            self.editor.update()
            return
        if self.state != "play" or self.paused:
            return
        for pt in self.particles:
            pt[0] += pt[2]
            pt[1] += pt[3]
            pt[3] += pt[6] if len(pt) > 6 else 0.4
            pt[4] -= 1
        self.particles = [pt for pt in self.particles if pt[4] > 0]
        if self.finished:
            return
        p = self.player
        if not p.alive:
            self.dead_timer -= 1
            if self.dead_timer <= 0:
                self.respawn()
            return
        if self.noclip or self.practice:
            self.assisted = True            # any noclip / practice use taints the attempt
        self.level.update(p.x, p.y)
        if self.level.spawned:                    # particle triggers
            acc = self.col(self.accent)
            for ex, ey, cfg in self.level.spawned:
                colr = slot_color(self.palette, cfg["color"], acc)
                ang = random.uniform(0, math.tau)
                spd = random.uniform(0.3, 1.0) * cfg["spread"] * B / 30.0
                self.particles.append([ex + random.uniform(-6, 6), ey + random.uniform(-6, 6),
                                       math.cos(ang) * spd, math.sin(ang) * spd,
                                       random.randint(30, 60), colr, cfg["gravity"],
                                       cfg["size"]])
            self.level.spawned = []
            if len(self.particles) > 1500:
                del self.particles[:len(self.particles) - 1500]
        held = self.is_held()
        p.step(held, self)
        t = self.twin
        if t and p.alive:                     # dual mode: the second you, same clicks
            self.killer = "twin"
            try:
                t.step(held, self)
            finally:
                self.killer = None
            t.x = p.x                         # (always side by side)
            if t.coins != p.coins:            # coins either of you grabs count
                p.coins = t.coins = p.coins | t.coins
        if p.alive:
            self.level.follow(p.x, p.y)       # (lock-to-player triggers)
        self.follow_camera()
        if p.alive and p.x >= self.level.end_col * B:
            self.finished = True
            if not self.practice:
                locked = {(m, sk["id"]) for m in MODE_ORDER for sk in SKINS[m]
                          if not self.skin_unlocked(sk)}
                self.record_best(100)
                self.record_coins()
                self.check_top1()
                self.note_event_beat(self.levels[self.level_idx])
                new = [(m, sk) for m in MODE_ORDER for sk in SKINS[m]
                       if (m, sk["id"]) in locked and self.skin_unlocked(sk)]
                self.new_unlocks = new
                if new:
                    groups = {}                   # (one entry per skin type, not per colour)
                    for m, sk in new:
                        groups.setdefault((m, sk["type"]), []).append(sk)
                    self.say("Unlocked: " + ", ".join(
                        "%s (%s)" % (g[0]["name"], m) if len(g) == 1 else
                        "%s (%s, %d colours)" % (g[0]["type_name"], m, len(g))
                        for (m, _), g in groups.items()) + " - see SKINS")

    # ---- drawing: shared pieces -----------------------------------------------------
    def col(self, c):
        return tuple(int(v) for v in c)

    def draw_menu_bg(self):
        grid = getattr(self, "_menu_grid", None)
        if grid is None:                       # drawn once, then just moved each frame
            grid = self._menu_grid = pygame.Surface((W + 160, H))
            grid.fill((10, 12, 30))
            for x in range(0, W + 160, 80):
                pygame.draw.line(grid, (20, 24, 52), (x, 0), (x, H), 1)
            for y in range(0, H, 80):
                pygame.draw.line(grid, (20, 24, 52), (0, y), (W + 160, y), 1)
        off = int((self.menu_t * 1.5) % 80)
        self.screen.blit(grid, (-80 - off, 0))

    def portal_icon(self, mode):
        """The game mode's look (with your skin), small enough to sit in a portal."""
        m = "wave" if mode == "miniwave" else mode
        sk = self.skin_for(m) if m in SKINS else None
        key = (mode, sk["id"] if sk else "")
        if key not in self.portal_icons:
            dummy = Player()
            dummy.mode, dummy.on_ground = m, True
            spr = make_sprite(dummy, sk)
            self.portal_icons[key] = pygame.transform.smoothscale(
                spr, (24, 24) if mode == "miniwave" else (34, 34))
        return self.portal_icons[key]

    def portal_rect(self, key, sx, w=46):
        """Where a portal is drawn: 3 blocks tall at screen x sx, at the height its maker
        chose or (if they didn't) the middle of the open space in its column.
        key: "grav:57" etc.  Returns (rect, top, bottom) - the column's ends on screen."""
        top = int(self.view_ceil + self.camy)
        bottom = int(FLOOR + self.camy)
        if self.state == "editor" and self.editor is not None:
            cy = portal_row_y(self.editor.data.portal_center_row(key))
        else:
            cy = getattr(self.level, "portal_cy", {}).get(key, (self.view_ceil + FLOOR) / 2)
            sx += getattr(self.level, "portal_dx", {}).get(key, 0)   # (shares a column)
        half = int(1.5 * B)
        cy = max(top + half, min(bottom - half, int(cy + self.camy)))
        r = pygame.Rect(0, 0, w, 3 * B)
        r.center = (int(sx), cy)
        return r, top, bottom

    def draw_portal_frame(self, r, top, bottom, colr, fill):
        """The look every portal shares: a faint dashed beam down its whole column (all
        of it works), a soft glow, and the portal ring."""
        s = self.screen
        beam = pygame.Surface((6, max(1, bottom - top)), pygame.SRCALPHA)
        for y in range(0, beam.get_height(), 14):
            pygame.draw.rect(beam, tuple(colr) + (90,), (2, y, 2, 8))
        s.blit(beam, (r.centerx - 3, top))
        glow = pygame.Surface(r.inflate(16, 16).size, pygame.SRCALPHA)
        pygame.draw.ellipse(glow, tuple(colr) + (50,), glow.get_rect())
        s.blit(glow, r.inflate(16, 16))
        pygame.draw.ellipse(s, fill, r)
        pygame.draw.ellipse(s, colr, r, 4)
        pygame.draw.ellipse(s, tuple(min(255, c + 60) for c in colr), r.inflate(-10, -10), 1)

    def draw_grav_portal(self, r, top, bottom, up, frame=True):
        """A gravity portal: yellow arrow up, or blue arrow down."""
        colr = (255, 225, 30) if up else (60, 170, 255)
        if frame:
            self.draw_portal_frame(r, top, bottom, colr, (20, 18, 34))
        cx, cy = r.centerx, r.centery
        d = -1 if up else 1
        pygame.draw.polygon(self.screen, colr, [(cx - 10, cy - 9 * d), (cx + 10, cy - 9 * d),
                                                (cx, cy + 12 * d)])

    def draw_portal_label(self, r, text, colr, font=None):
        """A small label just above (or, with no room, below) a portal."""
        lab = (font or self.tiny).render(text, True, colr)
        lr = lab.get_rect(midbottom=(r.centerx, r.top - 6))
        if lr.top < self.view_ceil + self.camy + 2:
            lr.midtop = (r.centerx, r.bottom + 6)
        pygame.draw.rect(self.screen, (8, 8, 20), lr.inflate(8, 4), border_radius=4)
        self.screen.blit(lab, lr)

    def draw_mode_portal(self, mode, x, label_y, col):
        """A mode portal (column col, at screen x): the new mode's icon in a portal, with
        its name under the floor."""
        s = self.screen
        if -60 < x < W + 60:
            acc = ACCENT[mode]
            r, top, bottom = self.portal_rect("mode:%d" % col, x)
            self.draw_portal_frame(r, top, bottom, acc, BG[mode])
            icon = self.portal_icon(mode)
            s.blit(icon, icon.get_rect(center=r.center))
            txt = self.small.render("MINI WAVE" if mode == "miniwave" else mode.upper(),
                                    True, acc)
            s.blit(txt, (x - txt.get_width() // 2, label_y))

    # ---- drawing: home -----------------------------------------------------------------
    def draw_home(self):
        s = self.screen
        self.draw_menu_bg()
        gy = 482
        pygame.draw.rect(s, (8, 8, 20), (0, gy, W, H - gy))
        pygame.draw.line(s, ACCENT["cube"], (0, gy), (W, gy), 3)
        t = self.menu_t
        phase = t % 72
        for k in range(-1, 4):               # scrolling spikes the cube hops over
            sx = 200 + (38 - phase) * 5 + k * 360
            pts = [(sx - 20, gy), (sx, gy - 40), (sx + 20, gy)]
            pygame.draw.polygon(s, (6, 6, 14), pts)
            pygame.draw.polygon(s, (255, 255, 255), pts, 2)
        hop, rot = 0.0, 0.0
        if 20 <= phase < 56:
            u = (phase - 20) / 36.0
            hop, rot = 4 * u * (1 - u) * 90, -360 * u
        dummy = Player()
        dummy.mode = "cube"
        spr = pygame.transform.rotozoom(make_sprite(dummy, self.skin_for("cube")), rot, 1.0)
        s.blit(spr, spr.get_rect(center=(200, int(gy - 18 - hop))))

        title = "PYTHON DASH"
        shadow = self.huge.render(title, True, (6, 8, 20))
        main = self.huge.render(title, True, (255, 255, 255))
        x = W // 2 - main.get_width() // 2
        s.blit(shadow, (x + 5, 47))
        s.blit(main, (x, 42))
        sub = self.small.render("a Geometry Dash-style runner  -  play it, then build your own",
                                True, (150, 160, 210))
        s.blit(sub, (W // 2 - sub.get_width() // 2, 160))

        for i, (label, colr) in enumerate(HOME_BUTTONS):
            r = self.home_rect(i)
            sel = i == self.sel
            pygame.draw.rect(s, (34, 40, 80) if sel else (16, 19, 42), r, border_radius=14)
            pygame.draw.rect(s, colr, r, 4 if sel else 2, border_radius=14)
            txt = self.mid.render(label, True, colr if sel else (220, 225, 245))
            s.blit(txt, (r.centerx - txt.get_width() // 2, r.centery - txt.get_height() // 2))
        mx, my = pygame.mouse.get_pos()
        for key, r in self.account_buttons().items():
            label = {"signin": "SIGN IN", "signup": "SIGN UP", "signout": "SIGN OUT",
                     "admin": "MAIN LEVELS", "password": "PASSWORD"}[key]
            colr = {"signup": (90, 230, 120), "admin": (255, 210, 90)}.get(key, (120, 230, 255))
            hov = r.collidepoint((mx, my))
            pygame.draw.rect(s, (34, 40, 80) if hov else (16, 19, 42), r, border_radius=8)
            pygame.draw.rect(s, colr, r, 3 if hov else 2, border_radius=8)
            tt = self.font.render(label, True, colr)
            s.blit(tt, (r.centerx - tt.get_width() // 2, r.centery - tt.get_height() // 2))
        who = ("Signed in as " + self.account) if self.account else (
            "Playing as Guest" if (self.acc_root or SERVER_ON)
            else "Guest - accounts need an online folder")
        wt = self.small.render(who, True, (190, 200, 235))
        last = max(r.right for r in self.account_buttons().values())
        s.blit(wt, (last + 12, 16))
        r, lines, colr = self.event_banner()                 # EVENTS
        hov = r.collidepoint((mx, my))
        pulse = 2 + (self.menu_t // 20) % 2 if lines[0].startswith("EVENT ON") else 2
        pygame.draw.rect(s, (34, 40, 80) if hov else (16, 19, 42), r, border_radius=12)
        pygame.draw.rect(s, colr, r, pulse + (1 if hov else 0), border_radius=12)
        for j, ln in enumerate(lines):
            f = self.font if j == 0 else self.small
            lt = f.render(ln if f.size(ln)[0] < r.w - 10 else ln[:18] + "...", True,
                          colr if j == 0 else (220, 225, 245))
            s.blit(lt, (r.centerx - lt.get_width() // 2, r.y + 6 + j * 19))
        hint = self.small.render("UP/DOWN + ENTER, or click   E: events   F11: fullscreen", True,
                                 (110, 120, 170))
        s.blit(hint, (W // 2 - hint.get_width() // 2, H - 26))
        ver = self.small.render("v" + GAME_VERSION, True, (110, 120, 170))
        s.blit(ver, (W - ver.get_width() - 12, H - 26))
        self.present()

    # ---- drawing: card lists (level select / my levels) ------------------------------
    def draw_tabs(self):
        s = self.screen
        for i, name in enumerate(TAB_NAMES):
            r = self.tab_rect(i)
            on = i == self.tab
            hover = r.collidepoint(pygame.mouse.get_pos())
            pygame.draw.rect(s, (40, 46, 90) if (on or hover) else (16, 19, 42), r,
                             border_radius=8)
            pygame.draw.rect(s, (255, 230, 90) if on else (60, 68, 120), r, 3 if on else 2,
                             border_radius=8)
            col = (255, 255, 255) if on else (160, 170, 210)
            label = name if i == ONLINE_TAB else "%s (%d)" % (name, len(self.tab_lists[i]))
            if self.small.size(label)[0] > r.w - 8:
                label = name
            f = self.small if self.small.size(label)[0] <= r.w - 8 else self.tiny
            t = f.render(label, True, col)
            s.blit(t, (r.centerx - t.get_width() // 2, r.centery - t.get_height() // 2))

    def draw_online_sections(self):
        s = self.screen
        mx, my = pygame.mouse.get_pos()
        for i, (key, label) in enumerate(ONLINE_SECTIONS):
            r = self.online_sec_rect(i)
            on = key == self.online_sec
            hov = r.collidepoint((mx, my))
            pygame.draw.rect(s, (40, 46, 90) if (on or hov) else (16, 19, 42), r,
                             border_radius=8)
            pygame.draw.rect(s, (120, 230, 255) if on else (60, 68, 120), r, 2,
                             border_radius=8)
            if key == "search":
                q = self.online_query
                caret = "|" if self.online_typing and (pygame.time.get_ticks() // 450) % 2 \
                    == 0 else ""
                text = ("SEARCH:  " + q + caret) if (q or self.online_typing) else \
                    "SEARCH  (click or press F, then type)"
                colr = (255, 255, 255) if (q or self.online_typing) else (160, 170, 210)
            else:
                text, colr = label, (255, 255, 255) if on else (160, 170, 210)
            t = self.small.render(text, True, colr)
            x = r.x + 12 if key == "search" else r.centerx - t.get_width() // 2
            s.blit(t, (x, r.centery - t.get_height() // 2))
        r = self.online_sec_rect(3)                  # the difficulty checklist button
        on = bool(self.online_diffs) or self.online_sort != "all"
        picked = [d for d in DIFF_CHECKS if d in self.online_diffs]
        colr = (DIFF_COLOR[picked[0]] if len(picked) == 1 else (255, 230, 90)) if on \
            else (160, 170, 210)
        pygame.draw.rect(s, (40, 46, 90) if (on or self.diff_panel is not None
                                             or r.collidepoint((mx, my))) else (16, 19, 42),
                         r, border_radius=8)
        pygame.draw.rect(s, colr if on else (60, 68, 120), r, 2, border_radius=8)
        label = self.diff_label() + ("  ^" if self.diff_panel is not None else "  v")
        f = self.small if self.small.size(label)[0] <= r.w - 12 else self.tiny
        t = f.render(label, True, colr)
        s.blit(t, (r.centerx - t.get_width() // 2, r.centery - t.get_height() // 2))

    def draw_list(self, title, subtitle, hint):
        s = self.screen
        self.draw_menu_bg()
        t = self.big.render(title, True, (255, 255, 255))
        s.blit(t, (W // 2 - t.get_width() // 2, 16))
        sub = self.small.render(subtitle, True, (150, 160, 200))
        s.blit(sub, (W // 2 - sub.get_width() // 2, 78))
        if self.state == "select":
            self.draw_tabs()
            if self.tab == ONLINE_TAB:
                self.draw_online_sections()
            elif self.tab == RANKS_TAB:
                self.draw_ranks_bar()
        top, ch, gap = self.card_geom()

        for slot in range(VISIBLE_CARDS):
            i = self.scroll + slot
            if i >= len(self.items):
                break
            it = self.items[i]
            r = self.card_rect(slot)
            sel = i == self.sel
            dcol = it["col"]
            warn = self.confirm_del == i
            border = (255, 80, 80) if warn else (dcol if sel else (50, 56, 100))
            pygame.draw.rect(s, (28, 32, 66) if sel else (16, 19, 42), r, border_radius=10)
            pygame.draw.rect(s, border, r, 3 if (sel or warn) else 2, border_radius=10)
            num = self.mid.render(str(i + 1) if self.state == "select" else ">", True, dcol)
            s.blit(num, (r.x + 16, r.y + (ch - num.get_height()) // 2))
            s.blit(self.mid.render(it["name"], True, (255, 255, 255)), (r.x + 56, r.y + 4))
            sub = ("Press DELETE again to permanently delete this level (any other key cancels)"
                   if warn else it["sub"])
            coins = it.get("coins")
            room = (r.right - 210 - (coins[1] * 18 if coins and coins[1] else 0)) - (r.x + 66)
            if not warn and self.small.size(sub)[0] > room:       # keep clear of the coins
                while sub and self.small.size(sub + "...")[0] > room:
                    sub = sub[:-1]
                sub = sub.rstrip(" -") + "..."
            s.blit(self.small.render(sub, True, (255, 150, 150) if warn else (160, 170, 210)),
                   (r.x + 56, r.y + 30))
            if it.get("sub2"):                  # Ranks tab: a second info line
                s.blit(self.small.render(it["sub2"], True, (255, 215, 120)),
                       (r.x + 56, r.y + ch - 20))
            else:
                for j, mode in enumerate(it["modes"][:30]):
                    pygame.draw.rect(s, ACCENT[mode], (r.x + 56 + j * 20, r.y + ch - 14, 16, 9),
                                     border_radius=3)
            tag = self.font.render(it["tag"], True, dcol)
            s.blit(tag, (r.right - tag.get_width() - 16, r.y + 6))
            if it.get("type") == "custom":                   # copy / export buttons
                for label, rect in (("COPY", self.card_buttons(slot)["copy"]),
                                    ("EXPORT", self.card_buttons(slot)["export"])):
                    hov = rect.collidepoint(pygame.mouse.get_pos())
                    pygame.draw.rect(s, (40, 46, 90) if hov else (20, 24, 52), rect,
                                     border_radius=6)
                    pygame.draw.rect(s, (255, 230, 90) if hov else (90, 100, 160), rect, 2,
                                     border_radius=6)
                    bt = self.small.render(label, True, (255, 255, 255))
                    s.blit(bt, (rect.centerx - bt.get_width() // 2,
                                rect.centery - bt.get_height() // 2))
            coins = it.get("coins")
            if coins and coins[1]:
                got, tot = coins[:2]
                flags = coins[2] if len(coins) > 2 else [k < got for k in range(tot)]
                cx0 = r.right - 210 - tot * 18
                for k in range(tot):                 # (in the order they come in the level)
                    cc = (cx0 + k * 18, r.y + ch - 27)
                    on = flags[k] if k < len(flags) else False
                    pygame.draw.circle(s, (255, 205, 50) if on else (60, 60, 80), cc, 7)
                    pygame.draw.circle(s, (255, 250, 200) if on else (110, 110, 140), cc,
                                       7, 1)
            best = it["best"]
            if best is not None:
                bar = pygame.Rect(r.right - 196, r.y + ch - 32, 180, 10)
                pygame.draw.rect(s, (8, 8, 20), bar, border_radius=5)
                if best:
                    fill = bar.copy()
                    fill.width = max(6, int(bar.width * best / 100))
                    pygame.draw.rect(s, (90, 230, 120) if best >= 100 else dcol, fill,
                                     border_radius=5)
                txt = "COMPLETE" if best >= 100 else "best %d%%" % best
                bt = self.small.render(txt, True, (200, 210, 240))
                s.blit(bt, (r.right - bt.get_width() - 16, r.y + ch - 20))

        if not self.items and self.empty_lines:          # an empty tab explains itself
            y = top + 70
            for n, line in enumerate(self.empty_lines):
                col = (255, 255, 255) if n == 0 else (160, 170, 210)
                f = self.mid if n == 0 else self.small
                tl = f.render(line, True, col)
                s.blit(tl, (W // 2 - tl.get_width() // 2, y))
                y += 44 if n == 0 else 26

        if self.scroll > 0:                              # more cards above / below
            pygame.draw.polygon(s, (200, 200, 230), [(14, top + 22), (38, top + 22),
                                                     (26, top + 8)])
        if self.scroll + VISIBLE_CARDS < len(self.items):
            yb = top + VISIBLE_CARDS * (ch + gap) - gap
            pygame.draw.polygon(s, (200, 200, 230), [(14, yb - 22), (38, yb - 22),
                                                     (26, yb - 8)])
        h = self.small.render(hint, True, (130, 140, 180))
        s.blit(h, (W // 2 - h.get_width() // 2, H - 26))
        if self.update_prompt and self.state == "select":
            self.draw_update_prompt()
        if self.diff_panel is not None and self.state == "select" and self.tab == ONLINE_TAB:
            self.draw_diff_panel()
        self.present()

    # ---- drawing: gameplay -----------------------------------------------------------
    def draw(self):
        global SHIP_RIDER
        SHIP_RIDER = self.skin_for("cube")         # (every ship carries your cube icon)
        st = self.state
        if st != "play":                  # menus are drawn without the level camera
            self.camy, self.view_ceil, self.tints = 0.0, CEIL, {}
        if st == "home":
            self.draw_home()
            return
        if st == "admin":
            self.draw_list("MAIN LEVELS", "Mod only: rename, re-rate or hide any main "
                           "level - and add new ones through the folder",
                           "ENTER / click: set up    ESC: back")
            return
        if st == "select":
            if self.tab == ONLINE_TAB:
                self.draw_list("SELECT A LEVEL", "online levels from github.com/" + REPO,
                               "B / N / F: browse, newest, search   T: difficulty   "
                               "UP/DOWN: choose   ENTER: download / play   R: refresh")
            elif self.tab == RANKS_TAB:
                self.draw_list("SELECT A LEVEL", "the official hardest levels, hardest first - "
                               "the #1 earns the Crown",
                               "LEFT/RIGHT: tab   UP/DOWN: choose   ENTER: play / download   "
                               "R: reload ranks   ESC: back")
            else:
                self.draw_list("SELECT A LEVEL", "built-in levels, levels you built, and levels "
                               "you downloaded",
                               "LEFT/RIGHT: tab   UP/DOWN: choose   ENTER: play   DELETE: remove "
                               "(yours / downloaded)   O: levels folder   ESC: back")
            return
        if st == "settings":
            self.draw_list("SETTINGS", "noclip or warping marks an attempt as assisted: it won't "
                           "count toward your best %",
                           "ENTER / click: change    UP/DOWN or mouse wheel: scroll    "
                           "ESC or TAB: back")
            return
        if st == "mylevels":
            if self.my_page == "list":
                self.draw_list("BUILD LEVELS", "create a new level or edit one of yours",
                               "ENTER: edit   C: copy   E: export   U: upload"
                               "   DELETE: remove   ESC: back")
            else:
                self.draw_list("COPY A LEVEL", "pick a built-in, main or imported level to use "
                               "as a template",
                               "ENTER / click: copy into the editor    drag a .json here to "
                               "import it    ESC: back")
            return
        if st == "editor":
            self.editor.draw()
            return
        if st == "skins":
            self.draw_skins()
            return
        if st == "skindesign":
            self.draw_designer()
            return
        if st == "events":
            self.draw_events()
            return
        if st == "levelinfo":
            self.draw_info()
            return
        if st == "account":
            self.draw_account()
            return
        if st == "mainsetup":
            self.draw_msetup()
            return
        if st == "myonline":
            if self.my_kind == "main":
                self.draw_list("MY MAIN LEVELS", "your levels that are main levels - every "
                               "change is checked by a mod first",
                               "ENTER / click: view and change   R: refresh   ESC: back")
            else:
                self.draw_list("MY ONLINE LEVELS", "your levels that are online now - every "
                               "change is checked by a mod first",
                               "ENTER / click: view and change   R: refresh   ESC: back")
            return
        if st == "olform":
            self.draw_olform()
            return

        s = self.screen
        p = self.player
        lv = self.level
        cam = p.x - CAM_OFFSET + lv.cam_dx * B           # (camera triggers shift the view)
        shx, shy = lv.shake_offset("camera")              # (shake triggers on the camera)
        cam += shx
        camy_kept = self.camy                  # (put back after drawing - it's smoothed)
        self.camy += shy
        camy = self.camy
        self.jitter = lv.group_jitter() if lv.shakes else {}   # (shaking groups)
        self.view_ceil = lv.ceil_y
        self.tints = lv.group_tints() if lv.pulses else {}

        self.hitbox_queue = []                  # (filled while drawing, drawn on top)
        tb, ta = BG[p.mode], ACCENT[p.mode]
        if lv.theme == "vault":                 # a gold vault: everything turns gold
            tb, ta = VAULT_BG, VAULT_GOLD
        for i in range(3):
            self.bg[i] += (tb[i] - self.bg[i]) * 0.06
            self.accent[i] += (ta[i] - self.accent[i]) * 0.06
        bg = self.col(self.bg)
        acc = self.col(self.accent)
        s.fill(bg)

        # the background: the level's theme, then any background areas with their own
        self.draw_theme(lv.theme, cam, camy, bg, (lv.ceil_y + FLOOR) / 2 + camy)
        for c0, r0, c1, r1, th in lv.theme_zones:
            area = pygame.Rect(int(c0 * B - cam), int(FLOOR - (r1 + 1) * B + camy),
                               (c1 - c0 + 1) * B, (r1 - r0 + 1) * B)
            if lv.cam_zoom < 0.999:               # (zoomed out: where it is now)
                area = self.zoom_rect(area, lv.cam_zoom, cam, camy)
            if area.colliderect(s.get_rect()):
                s.set_clip(area)
                s.fill(bg)
                self.draw_theme(th, cam, camy, bg, area.centery)
                s.set_clip(None)

        zoomed_out = lv.cam_zoom < 0.999          # camera trigger: zoomed out
        if zoomed_out:
            self.draw_zoomed_out(lv.cam_zoom, cam, camy, acc)
        else:
            # ceiling (every mode has one: one block above the highest object)
            secs = self.level.sections
            ceil_s = int(lv.ceil_y + camy)
            if ceil_s > 0:
                pygame.draw.rect(s, (8, 8, 20), (0, 0, W, ceil_s))
            if ceil_s > -4:
                pygame.draw.line(s, acc, (0, ceil_s), (W, ceil_s), 3)

            # rows on screen (tall levels: only draw what can be seen)
            r_lo = int((camy - (H - FLOOR)) // B) - 2
            r_hi = int((FLOOR + camy) // B) + 2

            # background layer (decoration - drawn behind everything, never collides)
            c0 = int(cam // B) - 1
            c1 = c0 + W // B + 3
            for c in range(c0, c1):
                for o in lv.bg_cols.get(c, ()):
                    if not o.hidden and r_lo <= o.row <= r_hi:
                        self.draw_obj(o, cam, acc, layer="bg")
            for o in lv.bg_dyn:
                if not o.hidden and -B < o.rect.x - cam < W + B:
                    self.draw_obj(o, cam, acc, layer="bg")

            # ground
            floor_s = int(FLOOR + camy)
            if floor_s < H:
                pygame.draw.rect(s, (30, 20, 6) if lv.theme == "vault" else (8, 8, 20),
                                 (0, floor_s, W, H - floor_s))
                pygame.draw.line(s, acc, (0, floor_s), (W, floor_s), 3)
                goff = cam % B
                for i in range(W // B + 2):
                    x = int(i * B - goff)
                    pygame.draw.line(s, (60, 42, 14) if lv.theme == "vault" else (22, 22, 44),
                                     (x, floor_s + 3), (x, H), 1)

            # level objects
            for c in range(c0, c1):
                for o in lv.cols.get(c, ()):
                    if not o.hidden and (r_lo <= o.row <= r_hi or o.kind in ("grav", "speed")
                                         or o.kind in DUAL_PORTALS):
                        self.draw_obj(o, cam, acc)
            for o in lv.dyn:
                if not o.hidden and -B < o.rect.x - cam < W + B:
                    self.draw_obj(o, cam, acc)
            for t in lv.texts:
                if not t.hidden and not t.front and c0 - 8 <= t.col + t.ox / B <= c1 + 8:
                    self.draw_text_obj(t, cam)

            # mode portals + labels (the portal rides along at your height)
            for mode, col in secs[1:]:
                look = lv.portal_look.get("mode:%d" % col)
                if look in ("grav_down", "grav_up"):             # drawn as a gravity portal
                    r, top, bottom = self.portal_rect("mode:%d" % col, col * B - cam, w=40)
                    self.draw_grav_portal(r, top, bottom, look == "grav_up")
                else:
                    self.draw_mode_portal(mode, col * B - cam, min(H - 24, floor_s + 14), col)

            # finish line
            fx = self.level.end_col * B - cam
            if -40 < fx < W:
                top = max(0, ceil_s) - (max(0, ceil_s) - ceil_s) % 20
                for i in range(top, min(floor_s, H), 20):
                    for j in range(2):
                        colr = (255, 255, 255) if ((i - ceil_s) // 20 + j) % 2 == 0 else (30, 30, 30)
                        pygame.draw.rect(s, colr, (fx + j * 20, i, 20, 20))

            for pl in [p] + ([self.twin] if self.twin else []):     # (dual mode: both)
                # wave trail
                if len(pl.trail) >= 2:
                    pts = [(tx - cam, ty + camy) for tx, ty in pl.trail]
                    pygame.draw.lines(s, (20, 20, 40), False, pts, 8)
                    pygame.draw.lines(s, self.skin_for("wave")["b"], False, pts, 4)
                # player
                if p.alive:
                    spr = make_sprite(pl, self.skin_for(pl.mode))
                    if pl.mini:                             # the mini wave is drawn smaller
                        spr = pygame.transform.rotozoom(spr, 0, 0.7)
                    if pl.mode in FLIPPABLE and pl.g == -1:
                        spr = pygame.transform.flip(spr, False, True)
                    ang, zm = pl.angle(), pl.zoom()
                    if abs(ang) > 0.01 or zm != 1.0:
                        spr = pygame.transform.rotozoom(spr, ang, zm)
                    s.blit(spr, spr.get_rect(center=(int(pl.x - cam), int(pl.y + camy))))
                    if self.show_hitboxes:
                        self.hitbox_queue.append(((0, 255, 0), "rect",
                                                  pl.rect().move(-int(cam), int(camy))))

            # foreground layer (decoration in front of the player)
            for c in range(c0, c1):
                for o in lv.fg_cols.get(c, ()):
                    if not o.hidden and r_lo <= o.row <= r_hi:
                        self.draw_obj(o, cam, acc, layer="fg")
            for o in lv.fg_dyn:
                if not o.hidden and -B < o.rect.x - cam < W + B:
                    self.draw_obj(o, cam, acc, layer="fg")
            for t in lv.texts:                      # text in front of the player
                if not t.hidden and t.front and c0 - 8 <= t.col + t.ox / B <= c1 + 8:
                    self.draw_text_obj(t, cam)

            for hb in self.hitbox_queue:            # hitboxes: over everything else
                self.draw_hitbox(hb)
            self.hitbox_queue = []

            # particles
            for pt in self.particles:
                x, y, life, colr = pt[0], pt[1], pt[4], pt[5]
                sz = pt[7] if len(pt) > 7 and pt[7] else max(2, life // 6)
                pygame.draw.rect(s, colr, (x - cam - sz / 2, y + camy - sz / 2, sz, sz))

        # pulse trigger: the whole screen flashes a colour
        sp = lv.screen_pulse() if lv.pulses else None
        if sp and sp[1] > 0.01:
            veil = pygame.Surface((W, H), pygame.SRCALPHA)
            veil.fill(tuple(sp[0]) + (int(200 * sp[1]),))
            s.blit(veil, (0, 0))

        self.draw_light(p.x - cam, p.y + camy)
        if lv.cam_zoom > 1.001:                 # camera trigger zoom: around the player
            z = lv.cam_zoom
            px, py = p.x - cam, p.y + camy
            vw, vh = int(W / z), int(H / z)
            vx = int(max(0, min(W - vw, px - px / z)))
            vy = int(max(0, min(H - vh, py - py / z)))
            view = pygame.transform.smoothscale(s.subsurface((vx, vy, vw, vh)), (W, H))
            s.blit(view, (0, 0))
        if abs(lv.cam_rot) > 0.05:              # camera trigger: the view turned
            view = pygame.transform.rotate(s, lv.cam_rot)
            s.fill(bg)
            s.blit(view, view.get_rect(center=(W // 2, H // 2)))
        self.camy = camy_kept
        self.jitter = {}
        self.draw_hud(acc)
        if self.paused:
            self.draw_pause()
        elif not self.finished:
            self.draw_pause_button()
        sx, sy = lv.shake_offset("screen")      # shake trigger: the whole screen
        if sx or sy:
            frame = s.copy()
            s.fill((0, 0, 0))
            s.blit(frame, (int(sx), int(sy)))
        self.present()

    # ---- skins -------------------------------------------------------------------------
    def level_beaten(self, name):
        for d in LEVELS:
            if d.name == name:
                return self.save.get(d.key, 0) >= 100
        d = getattr(self, "main_by_name", {}).get(name)       # a main level
        return bool(d) and self.save.get(d.key, 0) >= 100

    def skin_unlocked(self, sk):
        u = sk["unlock"]
        got = self.save.get("__unlocks__")
        if isinstance(got, dict) and (got.get("reward:" + sk["id"])
                                      or got.get("reward:" + sk["type"])):
            return True                       # an event reward
        if isinstance(u, str) and u.split(":")[0] == "EVENT":
            return False                      # only from an event
        if u == "TOP1":
            return self.crown_earned()
        need = coin_unlock(u)
        if need:
            return self.coin_count(need[0]) >= need[1]
        if isinstance(u, str) and u.split(":")[0] in SKIN_TASK_KINDS:
            return self.task_done(u)
        return u is None or self.level_beaten(u)

    # ---- skin tasks ("BEATN:5", "ALL:HARD", "DEMONS:2", "TOP:10", "UPLOADS:3") ----------
    def task_done(self, task):
        """A task for a skin colour - kept for good once done (in the save's unlocks), so
        it stays unlocked even if the ranks or the main levels change later."""
        u = self.save.get("__unlocks__")
        if isinstance(u, dict) and u.get("task:" + task):
            return True
        have, need = self.task_progress(task)
        if have < need:
            return False
        u = dict(u) if isinstance(u, dict) else {}
        u["task:" + task] = True
        self.save["__unlocks__"] = u
        write_save(self.save)
        return True

    def beaten_keys(self):
        """Save keys of the levels you've beaten (100%) - not your own levels."""
        return {k for k, v in self.save.items()
                if isinstance(v, (int, float)) and not isinstance(v, bool) and v >= 100
                and not k.startswith(("__", "custom:")) and "#" not in k}

    def level_difficulties(self):
        """Save key -> difficulty of every level the game knows (built-in, main,
        downloaded)."""
        out = {d.key: d.difficulty for d in LEVELS}
        for lst in getattr(self, "tab_lists", [])[:4]:
            for d in lst:
                if getattr(d, "key", None):
                    out.setdefault(d.key, d.difficulty)
        return out

    def main_levels_of(self, diff):
        """Every main level (built-in or in main_levels/) of a difficulty."""
        out = [d for d in LEVELS if d.difficulty == diff]
        out += [d for d in getattr(self, "main_by_name", {}).values() if d.difficulty == diff]
        return out

    def ranked_beaten(self, r):
        """You've beaten this level from the hardest-levels list."""
        if r.get("kind") == "online":
            if not hasattr(self, "other"):
                return False
            found = self.find_online(r["id"])
            return bool(found) and self.save.get("other:" + found["file"], 0) >= 100
        return self.level_beaten(r["id"])

    def my_upload_count(self):
        """How many of your levels are online or main levels (needs the Online list)."""
        if not self.account or self.online.get("status") != "ok":
            return 0
        me = account_key(self.account)
        n = sum(1 for lv in self.online.get("levels", [])
                if account_key(lv.get("author") or "") == me)
        n += sum(1 for d in getattr(self, "main_by_name", {}).values()
                 if account_key(getattr(d, "author", "") or "") == me)
        return n

    def task_progress(self, task):
        """(how far you are, what's needed) for a task."""
        kind, _, arg = task.partition(":")
        if kind == "BEATN":
            return len(self.beaten_keys()), int(arg)
        if kind == "ALL":
            lv = self.main_levels_of(arg)
            done = sum(1 for d in lv if self.save.get(d.key, 0) >= 100)
            return done, max(1, len(lv))
        if kind == "DEMONS":
            diffs = self.level_difficulties()
            return sum(1 for k in self.beaten_keys() if diffs.get(k) == "DEMON"), int(arg)
        if kind == "TOP":
            n = int(arg)
            return int(any(self.ranked_beaten(r) for r in RANKED_LEVELS[:n])), 1
        if kind == "UPLOADS":
            return self.my_upload_count(), int(arg)
        if kind == "ONLINE":
            return len(self.online_beaten()), int(arg)
        if kind == "online":
            found = self.find_online(arg.strip()) if hasattr(self, "other") else None
            return int(bool(found) and self.save.get("other:" + found["file"], 0) >= 100), 1
        return 0, 1

    def online_beaten(self):
        """Save keys of online levels you've beaten - not ones you made yourself."""
        me = account_key(self.account) if self.account else None
        mine = {"other:" + os.path.basename(d.path or "") for d in getattr(self, "other", [])
                if me and account_key(getattr(d, "author", "") or "") == me}
        online = {lv["file"] for lv in self.online.get("levels", [])
                  if lv.get("author") and me and account_key(lv["author"]) == me} \
            if self.online.get("status") == "ok" else set()
        return {k for k in self.beaten_keys() if k.startswith("other:") and k not in mine
                and k[6:] not in online}

    def task_text(self, task):
        """What a task asks, with your progress."""
        kind, _, arg = task.partition(":")
        have, need = self.task_progress(task)
        plural = "" if arg == "1" else "s"
        if kind == "BEATN":
            return "Beat %s level%s (you've beaten %d)" % (arg, plural, min(have, need))
        if kind == "ALL":
            return "Beat every %s main level (%d of %d)" % (arg, have, need)
        if kind == "DEMONS":
            return "Beat %s demon level%s (you've beaten %d)" % (arg, plural, min(have, need))
        if kind == "TOP":
            return "Beat a level in the Top %s on the Ranks tab" % arg
        if kind == "UPLOADS":
            if not self.account:
                return "Have %s of your levels online - sign in first" % arg
            return "Have %s of your levels online (now: %d)" % (arg, min(have, need))   # (also
            #                                                   counts your main levels)
        if kind == "ONLINE":
            return "Beat %s online level%s (you've beaten %d)" % (arg, plural,
                                                                  min(have, need))
        if kind == "online":
            found = self.find_online(arg.strip()) if hasattr(self, "other") else None
            return "Beat %s on the Online tab to unlock it" % (
                found["name"] if found else arg.strip())
        return task

    def coin_count(self, kind):
        """Coins you've collected: kind "main" = in main levels (the built-in ones and the
        repo's main levels), "user" = in user-made levels you downloaded or imported
        (not your own levels - you could fill those with coins - and not AUTO levels,
        which collect their coins by themselves)."""
        builtin = {d.key for d in LEVELS}
        counted = self.user_coin_levels() if kind == "user" else ()
        n = 0
        for k, v in self.save.items():
            if not (k.endswith("#coins") and isinstance(v, list)):
                continue
            base = k[:-len("#coins")]
            if kind == "main":
                ok = base in builtin or base.startswith("main:")
            else:
                ok = base in counted
            n += min(len(v), MAX_COINS) if ok else 0     # (older levels could have more)
        return n

    def user_coin_levels(self):
        """Save keys ("other:<file>") of the downloaded levels whose coins count toward
        the user-made coin skins: every one you still have that isn't AUTO - and, unless
        it is an online level, has an author who isn't blank and isn't you.  (A level
        you deleted can't be checked, so its coins stop counting until you get it again.)
        Remembered until the downloaded levels, your account or the online levels change."""
        other = getattr(self, "other", [])
        online = self.online_files()
        me = (self.account or "").strip().lower()
        stamp = (id(other), me, len(online))
        if getattr(self, "_ucl_for", None) != stamp:
            self._ucl_for = stamp
            keep = set()
            for d in other:
                if not d.path or level_rating(d) == "AUTO":
                    continue
                fn = os.path.basename(d.path)
                who = (d.author or "").strip().lower()
                if fn not in online and (not who or who == me):
                    continue                 # (not online: blank author, or made by you)
                keep.add("other:" + fn)
            self._ucl = keep
        return self._ucl

    def online_files(self):
        """File names of levels that are (or were) in the Online list.  Remembered in the
        save file, so this works offline too."""
        known = self.save.get("__online_files__")
        files = set(known) if isinstance(known, list) else set()
        if self.online.get("status") == "ok":
            files |= {lv["file"] for lv in self.online.get("levels", []) if lv.get("file")}
        return files

    def remember_online_files(self):
        """Store the Online list's file names in the save (once each time it loads)."""
        if (self.online.get("status") != "ok"
                or getattr(self, "_online_noted", None) is self.online):
            return
        self._online_noted = self.online
        files = self.online_files()
        known = self.save.get("__online_files__")
        if not isinstance(known, list) or set(known) != files:
            self.save["__online_files__"] = sorted(files)
            write_save(self.save)

    def crown_earned(self):
        """The Crown is kept for good once earned, even if the Top 1 demon changes."""
        u = self.save.get("__unlocks__")
        return isinstance(u, dict) and bool(u.get("crown"))

    def top1_beaten(self):
        if not RANKED_LEVELS:
            return False
        r = RANKED_LEVELS[0]
        if r.get("kind") == "online":                # an online level: your download of it
            if not hasattr(self, "other"):
                return False
            found = self.find_online(r["id"])
            return bool(found) and self.save.get("other:" + found["file"], 0) >= 100
        return self.level_beaten(r["id"])

    def check_top1(self):
        """Beating whatever level is the Top 1 demon right now earns the Crown."""
        if self.top1_beaten() and not self.crown_earned():
            u = self.save.get("__unlocks__")
            u = dict(u) if isinstance(u, dict) else {}
            u["crown"] = True
            self.save["__unlocks__"] = u
            write_save(self.save)

    def unlock_hint(self, sk):
        """How to unlock a skin, e.g. "Beat Sky High to unlock it"."""
        u = sk["unlock"]
        for ev in EVENTS:                     # a reward in an event that isn't over
            for rw in ev["rewards"]:
                if rw["skin"] in (sk["id"], sk["type"]) and event_state(ev) != "ended":
                    txt = reward_text(ev, rw)
                    if event_state(ev) == "upcoming" and rw.get("levels"):
                        txt = "Beat level " + " + ".join(str(ev["levels"].index(x) + 1)
                                                         for x in rw["levels"])
                    return "Event reward: %s in the %s (see EVENTS)" % (
                        txt[0].lower() + txt[1:], ev["name"])
        if isinstance(u, str) and u.split(":")[0] == "EVENT":
            return "An event reward - it comes back in a future event"
        if u == "TOP1":
            return "Beat the Top 1 demon (now: %s) to unlock it" % (
                TOP_DEMONS[0] if TOP_DEMONS else "none")
        need = coin_unlock(u)
        if need:
            where = "main levels" if need[0] == "main" else "non-AUTO user-made levels"
            return "Collect %d coins in %s (you have %d)" % (
                need[1], where, min(need[1], self.coin_count(need[0])))
        if isinstance(u, str) and u.split(":")[0] in SKIN_TASK_KINDS:
            return self.task_text(u)
        return "Beat %s to unlock it" % u

    def skin_for(self, mode):
        sk = find_skin(mode, self.skins.get(mode, "classic"))
        return sk if self.skin_unlocked(sk) else SKINS[mode][0]

    def open_skins(self):
        self.state = "skins"
        self.fetch_online()                    # (for the "levels online" tasks)
        self.set_skin_mode(0)

    def skin_tab_rect(self, i):
        return pygame.Rect(24 + i * 114, 96, 108, 30)

    SKIN_TYPES_SHOWN = 5             # type cards in view at once (more: they scroll)

    def skin_type_off(self, n):
        """The first type card in view, keeping the highlighted one in view."""
        vis = min(n, self.SKIN_TYPES_SHOWN)
        off = getattr(self, "_skin_off", 0)
        off = min(max(off, self.skin_type - vis + 1), self.skin_type)
        self._skin_off = max(0, min(off, n - vis))
        return self._skin_off

    def skin_type_rect(self, i, n):
        """The skin type cards (Default, Grin, ...), centred in a row (scrolling when
        there are more than fit)."""
        w, gap = 150, 12
        vis = min(n, self.SKIN_TYPES_SHOWN)
        j = i - self.skin_type_off(n)
        if not 0 <= j < vis:
            return pygame.Rect(-1000, 140, w, 122)          # (scrolled out of view)
        x0 = (W - (vis * w + (vis - 1) * gap)) // 2
        return pygame.Rect(x0 + j * (w + gap), 140, w, 122)

    def skin_credit(self, sk):
        """"by AXO" for a player-made skin ("Your skin" for the player who made it)."""
        c = sk.get("creator") or ""
        if not c:
            return ""
        mine = self.account and " ".join(c.lower().split()) == " ".join(
            str(self.account).lower().split())
        return ("Your skin - by %s" if mine else "by %s") % c

    CREATE_SKIN_BTN = pygame.Rect(W - 346, 12, 140, 36)
    RELOAD_SKIN_BTN = pygame.Rect(W - 196, 12, 140, 36)

    def reload_skins(self):
        """Download the repo's skins again (new player-made skins show up straight away)."""
        if self.repo_skins.get("status") == "loading":
            self.say("Already checking for new skins...")
            return
        self.skins_reloading = custom_skin_types()
        self.repo_skins = {"status": "loading"}
        self.repo_skins_applied = False
        run_bg(fetch_repo_skins, self.repo_skins)
        self.say("Checking for new skins...")

    SKIN_COLORS_PER_ROW = 7

    def skin_color_rows(self, n):
        return max(1, -(-n // self.SKIN_COLORS_PER_ROW))

    def skin_color_rect(self, i, n):
        """The colour options of the highlighted type, centred under the cards (in two
        rows, a bit shorter, when there are more than fit in one)."""
        w, gap = 120, 10
        rows = self.skin_color_rows(n)
        per = -(-n // rows)                          # (rows as even as possible)
        row, k = divmod(i, per)
        in_row = min(per, n - row * per)
        x0 = (W - (in_row * w + (in_row - 1) * gap)) // 2
        if rows == 1:
            return pygame.Rect(x0 + k * (w + gap), 278, w, 40)
        return pygame.Rect(x0 + k * (w + gap), 274 + row * 38, w, 34)

    def skin_pick(self, mode, type_i):
        """The colour to highlight in a type: the equipped one, else the first unlocked."""
        cols = skin_types(mode)[type_i][2]
        eq = self.skin_for(mode)["id"]
        for k, sk in enumerate(cols):
            if sk["id"] == eq:
                return k
        return next((k for k, sk in enumerate(cols) if self.skin_unlocked(sk)), 0)

    def set_skin_mode(self, i):
        self.skin_mode = i % len(MODE_ORDER)
        m = MODE_ORDER[self.skin_mode]
        eq = self.skin_for(m)["type"]
        types = skin_types(m)
        self.skin_type = next((k for k, t in enumerate(types) if t[0] == eq), 0)
        self.skin_color = self.skin_pick(m, self.skin_type)

    def set_skin_type(self, i):
        m = MODE_ORDER[self.skin_mode]
        self.skin_type = i % len(skin_types(m))
        self.skin_color = self.skin_pick(m, self.skin_type)

    def cur_skin(self):
        m = MODE_ORDER[self.skin_mode]
        cols = skin_types(m)[self.skin_type][2]
        return cols[min(self.skin_color, len(cols) - 1)]

    def equip_skin(self, sk=None):
        m = MODE_ORDER[self.skin_mode]
        sk = sk or self.cur_skin()
        if not self.skin_unlocked(sk):
            self.say("%s is locked - %s" % (sk["name"], self.unlock_hint(sk)))
            return
        self.skins[m] = sk["id"]
        self.save["__skins__"] = dict(self.skins)
        write_save(self.save)

    def skins_event(self, e):
        m = MODE_ORDER[self.skin_mode]
        types = skin_types(m)
        cols = types[self.skin_type][2]
        if e.type == pygame.KEYDOWN:
            k = e.key
            if k == pygame.K_ESCAPE:
                self.go_home()
                self.sel = 2
            elif k in (pygame.K_LEFT, pygame.K_a):
                self.set_skin_type(self.skin_type - 1)
            elif k in (pygame.K_RIGHT, pygame.K_d):
                self.set_skin_type(self.skin_type + 1)
            elif k in (pygame.K_UP, pygame.K_w):
                self.skin_color = (self.skin_color - 1) % len(cols)
            elif k in (pygame.K_DOWN, pygame.K_s):
                self.skin_color = (self.skin_color + 1) % len(cols)
            elif k == pygame.K_TAB:
                self.set_skin_mode(self.skin_mode + (-1 if e.mod & pygame.KMOD_SHIFT else 1))
            elif k in (pygame.K_RETURN, pygame.K_KP_ENTER, pygame.K_SPACE):
                self.equip_skin()
            elif pygame.K_1 <= k <= pygame.K_8:
                self.set_skin_mode(k - pygame.K_1)
            elif k == pygame.K_c:
                self.open_designer()
            elif k == pygame.K_r:
                self.reload_skins()
        elif e.type == pygame.MOUSEWHEEL:
            self.set_skin_type(max(0, min(len(types) - 1, self.skin_type - e.y + e.x)))
        elif e.type == pygame.MOUSEMOTION:
            for i in range(len(types)):
                if self.skin_type_rect(i, len(types)).collidepoint(e.pos) and i != self.skin_type:
                    self.set_skin_type(i)
        elif e.type == pygame.MOUSEBUTTONDOWN and e.button == 1:
            if self.CREATE_SKIN_BTN.collidepoint(e.pos):
                self.open_designer()
                return
            if self.RELOAD_SKIN_BTN.collidepoint(e.pos):
                self.reload_skins()
                return
            for i in range(len(MODE_ORDER)):
                if self.skin_tab_rect(i).collidepoint(e.pos):
                    self.set_skin_mode(i)
                    return
            for i in range(len(types)):
                if self.skin_type_rect(i, len(types)).collidepoint(e.pos):
                    self.set_skin_type(i)
                    self.equip_skin()
                    return
            for i in range(len(cols)):
                if self.skin_color_rect(i, len(cols)).collidepoint(e.pos):
                    self.skin_color = i
                    self.equip_skin()
                    return

    # ---- EVENTS: limited-time levels with skin rewards ------------------------------------
    def event_level(self, ref):
        """The level an event names ("ingame:<name>" / "online:<file or name>"), or None
        (an online level that isn't downloaded yet)."""
        if not hasattr(self, "by_name"):
            self.reload_levels()
        kind, _, name = ref.partition(":")
        name = name.strip()
        if kind == "online":
            found = self.find_online(name)
            return next((t for t in self.theirs_defs if found and t.path
                         and os.path.basename(t.path) == found["file"]), None)
        d = self.by_name.get(name)
        if d is None:
            d = next((v for k, v in self.by_name.items() if k.lower() == name.lower()), None)
        return d

    def event_ref_matches(self, ref, d):
        kind, _, name = ref.partition(":")
        name = name.strip().lower()
        if kind == "online":
            if not d.key.startswith("other:") or not d.path:
                return False
            found = self.find_online(name)
            return (bool(found) and os.path.basename(d.path) == found["file"]) \
                or d.name.lower() == name
        return getattr(d, "base_name", d.name).lower() == name and not d.key.startswith(
            ("custom:", "other:"))

    def event_beaten(self, ev, ref):
        u = self.save.get("__unlocks__")
        return isinstance(u, dict) and bool(u.get("event:%s:%s" % (event_run_id(ev), ref)))

    def event_count(self, ev):
        return sum(1 for r in ev["levels"] if self.event_beaten(ev, r))

    def event_reward_skin(self, ref):
        """(mode, skin) for a reward's skin id or skin type, or None."""
        for m in MODE_ORDER:
            for sk in SKINS[m]:
                if ref in (sk["id"], sk["type"]):
                    return m, sk
        return None

    def note_event_beat(self, d):
        """You beat a level (a run that counts): if a running event has it, mark it and
        hand out the rewards you've now earned."""
        if self.practice or self.playtest or self.assisted:
            return
        got = []
        u = self.save.get("__unlocks__")
        u = dict(u) if isinstance(u, dict) else {}
        for ev in EVENTS:
            if event_state(ev) != "active":
                continue
            for ref in ev["levels"]:
                if self.event_ref_matches(ref, d):
                    u["event:%s:%s" % (event_run_id(ev), ref)] = True
            beaten = lambda r, ev=ev: bool(u.get("event:%s:%s" % (event_run_id(ev), r)))
            for rw in ev["rewards"]:
                if reward_earned(ev, rw, beaten) and not u.get("reward:" + rw["skin"]):
                    u["reward:" + rw["skin"]] = True
                    got.append(rw["skin"])
        if u != self.save.get("__unlocks__"):
            self.save["__unlocks__"] = u
            write_save(self.save)
        return got

    def sorted_events(self):
        """The events the EVENTS screen shows: on now, upcoming (soonest first), then
        past (latest first).  Upcoming ones more than EVENT_SOON_DAYS away aren't shown."""
        order = {"now": 0, "upcoming": 1, "past": 2}
        shown = [(event_section(ev), event_span(ev), ev) for ev in EVENTS]
        shown = [x for x in shown if x[0]]
        return [ev for sec, span, ev in sorted(
            shown, key=lambda x: (order[x[0]], x[1][0] if x[0] != "past"
                                  else str(99999999 - int(x[1][1].replace("-", "")))))]

    def open_events(self):
        self.state = "events"
        self.ev_sel = 0
        self.reload_levels()
        if any(r.startswith("online:") for ev in EVENTS for r in ev["levels"]):
            self.fetch_online()

    EV_SECTIONS = {"now": ("ON NOW", (120, 240, 150)), "upcoming": ("UPCOMING", (255, 220, 110)),
                   "past": ("PAST EVENTS", (160, 165, 200))}

    def ev_tab_rect(self, i, n):
        """Tab i of the event tabs, in groups (on now / upcoming / past) with a gap
        between groups."""
        secs = [event_section(ev) for ev in self.sorted_events()]
        if len(secs) != n:
            secs = ["now"] * n
        gaps = sum(1 for k in range(1, n) if secs[k] != secs[k - 1])
        w = max(60, min(190, (W - 40 - gaps * 26) // max(1, n) - 8))
        total = n * (w + 8) - 8 + gaps * 26
        x = W // 2 - total // 2 + i * (w + 8) + 26 * sum(
            1 for k in range(1, i + 1) if secs[k] != secs[k - 1])
        return pygame.Rect(x, 94, w, 30)

    def ev_level_rect(self, i):
        return pygame.Rect(30, 262 + i * 42, 440, 38)

    def ev_reward_rect(self, i, n=1):
        if n > 6:                                  # (up to 8 rewards, smaller still)
            return pygame.Rect(492, 260 + i * 31, 440, 29)
        if n > 4:                                  # (up to 6 rewards, a bit smaller)
            return pygame.Rect(492, 262 + i * 42, 440, 38)
        return pygame.Rect(492, 262 + i * 56, 440, 50)

    def play_event_level(self, ev, ref):
        if event_state(ev) == "upcoming":
            self.say("This level unlocks when the event starts")
            return
        if event_state(ev) == "ended" and ev.get("only_during"):
            self.say("This level closed when the event ended")
            return
        d = self.event_level(ref)
        if d is None:
            self.say("Get %s from the Online tab first" % ref.partition(":")[2])
            return
        need = getattr(d, "need_coins", 0)
        if need and self.coin_count("main") < need:
            self.say("%s is locked - collect %d coins in main levels" % (d.name, need))
            return
        self.go_select(0, 3)                          # (All Levels: every level is there)
        i = next((k for k, t in enumerate(self.levels) if t.key == d.key), None)
        if i is None:
            self.say("Couldn't find %s" % d.name)
            self.state = "events"
            return
        self.start_level(i)
        self.play_from_events = True

    # ---------------------------------------------------------- the level info screen
    def open_info(self, i, from_online=False):
        """The screen a level opens on: its rating, your best and coins, PLAY - and for
        an online level, players' difficulty votes."""
        d = self.levels[i]
        cells = self.level_info(d)[2]          # (once: building a big level takes a while)
        self.info = {"i": i, "votes": {"status": "none"}, "online_tab": from_online,
                     "coins": cells}
        self.state = "levelinfo"
        if self.info_online(d) and SERVER_URLS:
            self.info["votes"] = {"status": "loading"}
            run_bg(self.fetch_votes, self.info["votes"], os.path.basename(d.path),
                   (self.server_user or {}).get("token"))

    @staticmethod
    def info_online(d):
        return d.key.startswith("other:") and bool(d.path)

    def info_level(self):
        i = self.info["i"]
        return self.levels[i] if 0 <= i < len(self.levels) else None

    @staticmethod
    def fetch_votes(box, level, token):
        try:
            box["data"] = server_call("GET", "/api/votes?level=" + urllib.parse.quote(level),
                                      token=token)
            box["status"] = "ok"
        except ServerError as ex:
            box["err"], box["status"] = str(ex), "error"
        except Exception:
            box["err"], box["status"] = "Couldn't reach the server", "error"

    @staticmethod
    def send_vote(box, level, diff, token):
        try:
            box["data"] = server_call("POST", "/api/vote", {"level": level,
                                                           "difficulty": diff}, token=token)
            box["status"], box["said"] = "ok", (diff or "")
        except ServerError as ex:
            box["err"], box["status"] = str(ex), "error"
        except Exception:
            box["err"], box["status"] = "Couldn't reach the server", "error"

    def info_vote(self, diff):
        d = self.info_level()
        box = self.info["votes"]
        if not d or not self.info_online(d) or box.get("status") in ("loading", "sending"):
            return
        if not (self.server_user and self.server_user.get("token")):
            self.say("Sign in to vote on a level's difficulty")
            return
        if not self.info_played(d):
            self.say("Play the level to vote on its difficulty")
            return
        mine = (box.get("data") or {}).get("mine")
        diff = "" if diff == mine else diff                # (clicking your vote takes it back)
        box["status"] = "sending"
        run_bg(self.send_vote, box, os.path.basename(d.path), diff, self.server_user["token"])

    def info_played(self, d):
        best = self.save.get(d.key, 0)
        return bool(self.save.get(d.key + "#played")) or (
            isinstance(best, (int, float)) and best > 0)

    def info_vote_kinds(self, d):
        """What players vote on: the difficulty - or, for a demon, what kind of demon."""
        return DEMON_VOTES if d.difficulty == "DEMON" else VOTE_DIFFS

    def info_play_rect(self):
        r = pygame.Rect(0, 0, 270, 82)
        r.center = (W // 2 + 30, 222)
        return r

    def info_vote_rect(self, k, n=5):
        return pygame.Rect(W // 2 - 24 - (n - 1) * 33 + k * 66, 448, 48, 48)

    def info_back(self):
        if self.info.get("online_tab"):        # back to where you were in the Online tab
            self.go_select(self.online_sel.get(self.online_sec, 0), ONLINE_TAB)
            return
        self.state = "select"
        self.sel = self.info["i"]

    def info_start(self):
        self.start_level(self.info["i"], from_online=bool(self.info.get("online_tab")))

    def info_event(self, e):
        d = self.info_level()
        if d is None:
            return self.info_back()
        if e.type == pygame.KEYDOWN:
            if e.key in (pygame.K_ESCAPE, pygame.K_BACKSPACE):
                self.info_back()
            elif e.key in (pygame.K_RETURN, pygame.K_KP_ENTER, pygame.K_SPACE):
                self.info_start()
            elif (self.info_online(d) and pygame.K_1 <= e.key
                  < pygame.K_1 + len(self.info_vote_kinds(d))):
                self.info_vote(self.info_vote_kinds(d)[e.key - pygame.K_1])
        elif e.type == pygame.MOUSEBUTTONDOWN and e.button == 1:
            if self.info_play_rect().collidepoint(e.pos):
                self.info_start()
                return
            if self.info_online(d):
                kinds = self.info_vote_kinds(d)
                for k, v in enumerate(kinds):
                    if self.info_vote_rect(k, len(kinds)).collidepoint(e.pos):
                        self.info_vote(v)
                        return

    def draw_info(self):
        s = self.screen
        d = self.info_level()
        if d is None:
            return self.info_back()
        self.draw_menu_bg()
        name = d.name
        font = self.big if self.big.size(name)[0] < W - 60 else self.mid
        t = font.render(name, True, (255, 255, 255))
        s.blit(t, (W // 2 - t.get_width() // 2, 34 if font is self.big else 56))
        by = d.author or next((r["maker"] for r in RANKED_LEVELS
                               if r["name"] == getattr(d, "base_name", d.name)
                               and r["maker"] != "unknown"), "")
        if by:
            t = self.mid.render("by " + by, True, (225, 228, 255))
            s.blit(t, (W // 2 - t.get_width() // 2, 112))
        rating = d.difficulty if d.difficulty in FACE_LOOK else ""
        kind = getattr(d, "demon", "") if rating == "DEMON" else ""
        draw_face(s, (132, 222), 42, kind + "_DEMON" if kind else rating)  # (its kind's face)
        t = self.font.render(FACE_LOOK[kind + "_DEMON"][1] if kind else FACE_LOOK[rating][1],
                             True, (255, 255, 255))
        s.blit(t, (132 - t.get_width() // 2, 272))
        # PLAY
        r = self.info_play_rect()
        hot = r.collidepoint(pygame.mouse.get_pos())
        pygame.draw.rect(s, (225, 225, 225) if hot else (204, 204, 204), r)
        pygame.draw.rect(s, (110, 110, 120), r, 2)
        t = self.mid.render("Play!", True, (0, 0, 0))
        s.blit(t, t.get_rect(center=r.center))
        # your best and the coins
        panel = pygame.Rect(260, 300, 640, 84)
        pygame.draw.rect(s, (30, 32, 70), panel)
        best = self.save.get(d.key, 0)
        best = best if isinstance(best, (int, float)) else 0
        bar = pygame.Rect(panel.x + 18, panel.y + 18, 410, 22)
        pygame.draw.rect(s, (18, 20, 48), bar, border_radius=10)
        if best > 0:
            fill = bar.copy()
            fill.w = max(bar.h, round(bar.w * min(100, best) / 100))
            pygame.draw.rect(s, (92, 230, 120) if best >= 100 else (90, 170, 255), fill,
                             border_radius=10)
        t = self.mid.render("COMPLETE" if best >= 100 else "%d%%" % best
                            if best or self.info_played(d) else "NOT PLAYED YET", True,
                            (205, 208, 225))
        s.blit(t, (bar.right - t.get_width(), bar.bottom + 4))
        have = {tuple(c) for c in self.save.get(d.key + "#coins", [])
                if isinstance(c, (list, tuple))}
        flags = [c in have for c in self.info.get("coins", [])]
        total = len(flags)
        if total:
            for k, on in enumerate(flags[:5]):
                c = (panel.right - 40 - (len(flags[:5]) - 1 - k) * 56, panel.centery)
                if on:
                    pygame.draw.circle(s, (255, 205, 50), c, 22)
                    pygame.draw.circle(s, (255, 240, 150), c, 22, 2)
                else:
                    pygame.draw.circle(s, (60, 62, 100), c, 22, 3)
        else:
            t = self.small.render("no coins", True, (150, 155, 190))
            s.blit(t, (panel.right - 30 - t.get_width(), panel.centery - t.get_height() // 2))
        desc = (d.description or "").strip()
        if desc:
            t = self.small.render(desc[:110], True, (200, 205, 235))
            s.blit(t, (W // 2 - t.get_width() // 2, 391))
        # players' votes (online levels)
        if self.info_online(d):
            box = self.info["votes"]
            data = box.get("data") or {}
            counts = data.get("counts") or {}
            mine = data.get("mine")
            kinds = self.info_vote_kinds(d)
            total = sum(counts.get(v, 0) for v in kinds if isinstance(counts.get(v), int))
            if total:
                top = max(kinds, key=lambda v: (counts.get(v, 0), kinds.index(v)))
                head = "Players say %s (%d vote%s)" % (FACE_LOOK[top][1], total,
                                                      "" if total == 1 else "s")
            else:
                head = "No votes yet"
            st = box.get("status")
            note = {"loading": "loading votes...", "sending": "sending your vote...",
                    "error": box.get("err", "")}.get(st, "")
            if st == "none":
                note = "no server set up"
            elif st == "ok" and not note:
                note = ("your vote: %s (click it again to take it back)"
                        % FACE_LOOK[mine][1] if mine else
                        "click a face to vote" if self.info_played(d) else
                        "play it to vote")
            t = self.small.render("%s  -  %s  -  %s" % (
                "WHAT KIND OF DEMON?" if kinds is DEMON_VOTES else "VOTE DIFFICULTY",
                head, note), True,
                                  (225, 228, 255))
            s.blit(t, (W // 2 - t.get_width() // 2, 413))
            for k, v in enumerate(kinds):
                r = self.info_vote_rect(k, len(kinds))
                if v == mine:
                    pygame.draw.circle(s, (255, 255, 255), r.center, 27, 3)
                draw_face(s, r.center, 22, v)
                t = self.micro.render(FACE_LOOK[v][1].replace(" Demon", ""), True,
                                      (200, 205, 235))
                s.blit(t, (r.centerx - t.get_width() // 2, r.bottom + 1))
                n = counts.get(v, 0)
                if n:
                    t = self.micro.render(str(n), True, (255, 255, 255))
                    s.blit(t, (r.right - 4, r.y - 2))
        t = self.tiny.render("ENTER / click Play!: play     %sESC: back" % (
            "1-%d / click a face: vote     " % len(self.info_vote_kinds(d))
            if self.info_online(d) else ""), True,
            (170, 175, 210))
        s.blit(t, (W // 2 - t.get_width() // 2, H - 22))
        self.present()

    def events_event(self, e):
        evs = self.sorted_events()
        ev = evs[min(self.ev_sel, len(evs) - 1)] if evs else None
        if e.type == pygame.KEYDOWN:
            if e.key == pygame.K_ESCAPE:
                self.go_home()
                self.sel = 3
            elif e.key in (pygame.K_LEFT, pygame.K_a, pygame.K_TAB) and evs:
                self.ev_sel = (self.ev_sel - 1) % len(evs)
            elif e.key in (pygame.K_RIGHT, pygame.K_d) and evs:
                self.ev_sel = (self.ev_sel + 1) % len(evs)
            elif ev and pygame.K_1 <= e.key <= pygame.K_9:
                k = e.key - pygame.K_1
                if k < len(ev["levels"]):
                    self.play_event_level(ev, ev["levels"][k])
        elif e.type == pygame.MOUSEBUTTONDOWN and e.button == 1 and ev:
            for i in range(len(evs)):
                if self.ev_tab_rect(i, len(evs)).collidepoint(e.pos):
                    self.ev_sel = i
                    return
            for i, ref in enumerate(ev["levels"][:6]):
                if self.ev_level_rect(i).collidepoint(e.pos):
                    self.play_event_level(ev, ref)
                    return

    def draw_events(self):
        s = self.screen
        self.draw_menu_bg()
        t = self.big.render("EVENTS", True, (255, 255, 255))
        s.blit(t, (W // 2 - t.get_width() // 2, 12))
        evs = self.sorted_events()
        mx, my = pygame.mouse.get_pos()
        if not evs:
            m = self.mid.render("No events right now - check back soon!", True,
                                (200, 205, 235))
            s.blit(m, (W // 2 - m.get_width() // 2, 240))
        else:
            self.ev_sel = min(self.ev_sel, len(evs) - 1)
            secs = [event_section(e2) for e2 in evs]
            for i, sec in enumerate(secs):                 # section names over the tabs
                if i == 0 or secs[i - 1] != sec:
                    label, lc = self.EV_SECTIONS[sec]
                    r = self.ev_tab_rect(i, len(evs))
                    s.blit(self.tiny.render(label, True, lc), (r.x + 2, r.y - 17))
            if evs:
                for i, e2 in enumerate(evs):
                    r = self.ev_tab_rect(i, len(evs))
                    on = i == self.ev_sel
                    pygame.draw.rect(s, (40, 46, 90) if on else (16, 19, 42), r,
                                     border_radius=8)
                    pygame.draw.rect(s, (255, 230, 90) if on else (60, 68, 120), r,
                                     3 if on else 2, border_radius=8)
                    nf = self.small if self.small.size(e2["name"])[0] < r.w - 8 else self.tiny
                    nt = nf.render(e2["name"], True, (255, 255, 255))
                    s.blit(nt, nt.get_rect(center=r.center))
            ev = evs[self.ev_sel]
            st, today = event_state(ev), event_today()
            ev_start, ev_end = event_span(ev)
            if st == "ended" and ev_start > today:
                st = "upcoming"            # (a yearly event coming back soon)
            nice = lambda d: time.strftime("%b %d", time.strptime(d, "%Y-%m-%d")).replace(
                " 0", " ")
            if st == "active":
                left = event_days(today, ev_end)
                when = "ON NOW - %s (%s)" % ("last day!" if left == 0 else "ends in %d day%s"
                                            % (left, "" if left == 1 else "s"), nice(ev_end))
                col = (120, 240, 150)
            elif st == "upcoming":
                n = event_days(today, ev_start)
                when = "Starts in %d day%s (%s - %s)" % (n, "" if n == 1 else "s",
                                                         nice(ev_start), nice(ev_end))
                col = (255, 220, 110)
            else:
                when = ("Ended %s - its levels and rewards are over" if ev.get("only_during")
                        else "Ended %s - its levels stay, but rewards are over") % (
                    nice(ev_end) + (" " + ev_end[:4] if ev_end[:4] != today[:4] else ""))
                col = (160, 165, 200)
            if ev.get("yearly"):
                when += "   - every year"
            nt = self.mid.render(ev["name"], True, (255, 255, 255))
            s.blit(nt, (30, 136))
            s.blit(self.font.render(when, True, col), (32, 176))
            about = ev["description"][:110]
            if ev.get("only_during") and st != "ended":
                about = (about + "   " if about else "") + "(levels only open during the event)"
            if about:
                s.blit(self.small.render(about[:140], True, (170, 178, 220)), (32, 204))
            n = self.event_count(ev)
            s.blit(self.font.render("Levels  (%d of %d beaten during the event)" % (
                n, len(ev["levels"])), True, (220, 225, 245)), (30, 234))
            for i, ref in enumerate(ev["levels"][:6]):
                r = self.ev_level_rect(i)
                d = self.event_level(ref)
                done = self.event_beaten(ev, ref)
                hov = r.collidepoint((mx, my))
                pygame.draw.rect(s, (34, 40, 80) if hov else (16, 19, 42), r, border_radius=8)
                pygame.draw.rect(s, (120, 240, 150) if done else (60, 68, 120), r, 2,
                                 border_radius=8)
                if st == "upcoming":
                    label, diff = "???", ""
                elif st == "ended" and ev.get("only_during"):
                    label, diff = (d.name if d else ref.partition(":")[2]) + "  (closed)", ""
                else:
                    label = d.name if d else ref.partition(":")[2] + "  (download it)"
                    diff = getattr(d, "difficulty", "") if d else ""
                s.blit(self.font.render("%d. %s" % (i + 1, label), True, (255, 255, 255)),
                       (r.x + 12, r.y + 10))
                tag = "BEATEN" if done else diff
                if tag:
                    tc = (120, 240, 150) if done else DIFF_COLOR.get(diff, (200, 200, 220))
                    tt = self.small.render(tag, True, tc)
                    s.blit(tt, (r.right - tt.get_width() - 12, r.y + 11))
            s.blit(self.font.render("Rewards", True, (220, 225, 245)), (492, 234))
            dummy = Player()
            dummy.anim, dummy.on_ground = self.menu_t, True
            n_rw = min(8, len(ev["rewards"]))
            small = n_rw > 4
            tiny = n_rw > 6
            for i, rw in enumerate(ev["rewards"][:8]):
                r = self.ev_reward_rect(i, n_rw)
                found = self.event_reward_skin(rw["skin"])
                u = self.save.get("__unlocks__")
                earned = isinstance(u, dict) and bool(u.get("reward:" + rw["skin"]))
                pygame.draw.rect(s, (16, 19, 42), r, border_radius=8)
                pygame.draw.rect(s, (255, 220, 90) if earned else (60, 68, 120), r, 2,
                                 border_radius=8)
                if found:
                    m, sk = found
                    dummy.mode = m
                    sz = 26 if tiny else 34 if small else 44
                    spr = pygame.transform.smoothscale(make_sprite(dummy, sk), (sz, sz))
                    s.blit(spr, (r.x + 6, r.y + 2))
                    title = "%s  (%s)" % (sk["type_name"] if sk["type"] == rw["skin"]
                                          else sk["name"], m)
                    credit = self.skin_credit(sk)
                else:
                    title, credit = rw["skin"] + "  (coming soon)", ""
                if tiny:                              # (one line: skin - what to beat)
                    title += "  -  " + (reward_text(ev, rw) if not (
                        st == "upcoming" and rw.get("levels")) else "Beat level " + " + ".join(
                        str(ev["levels"].index(x) + 1) for x in rw["levels"]))
                s.blit((self.small if small else self.font).render(title, True, (255, 255, 255)),
                       (r.x + (40 if tiny else 58), r.y + (6 if tiny else 3 if small else 6)))
                need = reward_text(ev, rw)
                if st == "upcoming" and rw.get("levels"):      # (names stay a surprise)
                    need = "Beat level " + " + ".join(str(ev["levels"].index(x) + 1)
                                                      for x in rw["levels"])
                status = ("EARNED" if earned else "%d / %d" % reward_count(
                    ev, rw, lambda r, ev=ev: self.event_beaten(ev, r))
                          if st != "ended" else "missed")
                if not tiny:
                    s.blit(self.small.render(need + ("   " + credit if credit else ""), True,
                                             (170, 178, 220)),
                           (r.x + 58, r.y + (20 if small else 28)))
                stt = self.small.render(status, True, (255, 220, 90) if earned else
                                        (200, 205, 235))
                s.blit(stt, (r.right - stt.get_width() - 10, r.y + 6))
        h = self.small.render("click a level (or 1-%d) to play it   LEFT/RIGHT: other events   "
                              "ESC: back" % max(1, min(6, len(evs[self.ev_sel]["levels"])
                                                    if evs else 1)), True, (130, 140, 180))
        s.blit(h, (W // 2 - h.get_width() // 2, H - 26))
        self.present()

    def event_banner(self):
        """The home screen's EVENTS button: (rect, text, colour)."""
        evs = self.sorted_events()
        r = pygame.Rect(W - 200, 196, 180, 62)
        if not evs:
            return r, ["EVENTS", "none right now"], (120, 130, 190)
        ev, sec = evs[0], event_section(evs[0])
        st = {"now": "active", "upcoming": "upcoming"}.get(sec, "ended")
        if st == "active":
            left = event_days(event_today(), event_span(ev)[1])
            return r, ["EVENT ON NOW!", ev["name"], "last day!" if left == 0 else
                       "%d day%s left" % (left, "" if left == 1 else "s")], (120, 240, 150)
        if st == "upcoming":
            n = event_days(event_today(), event_span(ev)[0])
            return r, ["EVENT SOON", ev["name"], "in %d day%s" % (n, "" if n == 1 else "s")], \
                (255, 220, 110)
        return r, ["EVENTS", "see past events"], (120, 130, 190)

    # ---- SKIN DESIGNER: draw a 16 x 16 skin, save drafts, send it for review -------------
    DES_CELL, DES_X, DES_Y = 24, 20, 96
    DES_PAINTS = ["P", "S", "O", "W", "R", "Y", "B", "G", "N", "E", "."]   # (K = old black)
    DES_PAINT_NAMES = {"P": "Primary", "S": "Secondary", "O": "Outline", "W": "White",
                       "K": "Black", "R": "Red", "Y": "Yellow", "B": "Blue", "G": "Grey",
                       "N": "Brown", "E": "Green", ".": "Eraser"}

    def open_designer(self, mode=None):
        m = mode or MODE_ORDER[getattr(self, "skin_mode", 0)]
        self.des = {"mode": m, "pixels": [["."] * SKIN_GRID for _ in range(SKIN_GRID)],
                    "paint": "P", "fill": False, "mirror": False, "undo": [], "name": "",
                    "typing": False, "colors": ["classic"], "pv": "classic", "file": None,
                    "stroke": False}
        self.state = "skindesign"

    def des_rects(self):
        r = {"tabs": [pygame.Rect(20 + i * 78, 58, 72, 28) for i in range(len(MODE_ORDER))],
             "grid": pygame.Rect(self.DES_X, self.DES_Y, SKIN_GRID * self.DES_CELL,
                                 SKIN_GRID * self.DES_CELL),
             "paints": [pygame.Rect(424 + i * 42, 112, 36, 36)
                        for i in range(len(self.DES_PAINTS))],
             "colors": [pygame.Rect(424 + i * 46, 272, 40, 40)
                        for i in range(len(SKIN_COLOR_CHOICES))],
             "name": pygame.Rect(424, 210, 300, 34)}
        for i, k in enumerate(("fill", "mirror", "undo", "clear")):
            r[k] = pygame.Rect(424 + i * 104, 154, 96, 30)
        for i, k in enumerate(("new", "drafts", "save", "submit")):
            r[k] = pygame.Rect(424 + i * 130, 470, 120, 36)
        return r

    def des_cell(self, pos):
        g = self.des_rects()["grid"]
        if not g.collidepoint(pos):
            return None
        return (pos[0] - g.x) // self.DES_CELL, (pos[1] - g.y) // self.DES_CELL

    def des_push_undo(self):
        d = self.des
        d["undo"] = (d["undo"] + [[row[:] for row in d["pixels"]]])[-60:]

    def des_paint(self, cell, code):
        d = self.des
        x, y = cell
        px = d["pixels"]
        if d["fill"]:
            old = px[y][x]
            if old == code:
                return
            todo, seen = [(x, y)], set()
            while todo:
                cx, cy = todo.pop()
                if (cx, cy) in seen or not (0 <= cx < SKIN_GRID and 0 <= cy < SKIN_GRID):
                    continue
                seen.add((cx, cy))
                if px[cy][cx] != old:
                    continue
                px[cy][cx] = code
                if d["mirror"]:
                    px[cy][SKIN_GRID - 1 - cx] = code
                todo += [(cx + 1, cy), (cx - 1, cy), (cx, cy + 1), (cx, cy - 1)]
            return
        px[y][x] = code
        if d["mirror"]:
            px[y][SKIN_GRID - 1 - x] = code

    def des_skin(self):
        """The design as a skin file (None if it's empty)."""
        d = self.des
        return clean_skin({"name": d["name"] or "My skin", "mode": d["mode"],
                           "pixels": ["".join(r) for r in d["pixels"]],
                           "colors": d["colors"], "creator": self.account or ""})

    def des_drafts(self):
        try:
            return sorted(f for f in os.listdir(MY_SKINS_DIR) if f.endswith(".json"))
        except OSError:
            return []

    def des_save(self, quiet=False):
        sk = self.des_skin()
        if not sk:
            if not quiet:
                self.say("Draw something first")
            return False
        d = self.des
        try:
            os.makedirs(MY_SKINS_DIR, exist_ok=True)
            if not d["file"]:
                base, n = slugify(sk["name"]), 2
                d["file"] = base + ".json"
                while os.path.exists(os.path.join(MY_SKINS_DIR, d["file"])):
                    d["file"] = "%s-%d.json" % (base, n)
                    n += 1
            with open(os.path.join(MY_SKINS_DIR, d["file"]), "w") as f:
                json.dump(sk, f)
        except OSError:
            self.say("Couldn't save the draft")
            return False
        if not quiet:
            self.say("Saved the draft \"%s\"" % sk["name"])
        return True

    def des_open_next(self):
        files = self.des_drafts()
        if not files:
            self.say("No drafts yet - SAVE one first")
            return
        cur = self.des["file"]
        fn = files[(files.index(cur) + 1) % len(files)] if cur in files else files[0]
        try:
            with open(os.path.join(MY_SKINS_DIR, fn)) as f:
                sk = clean_skin(json.load(f))
        except (OSError, ValueError):
            sk = None
        if not sk:
            self.say("Couldn't open %s" % fn)
            return
        self.open_designer(sk["mode"])
        self.des.update(pixels=[list(r) for r in sk["pixels"]], name=sk["name"],
                        colors=sk["colors"], pv=sk["colors"][0], file=fn)
        self.say("Opened the draft \"%s\" (%d of %d)" % (sk["name"], files.index(fn) + 1,
                                                       len(files)))

    def des_submit(self):
        sk = self.des_skin()
        if not sk:
            self.say("Draw something first")
            return
        if not self.des["name"].strip():
            self.say("Give your skin a name first (click the Name box)")
            return
        if not self.server_user:
            self.say("Sign in first so the skin is sent under your name")
            return
        self.des_save(quiet=True)
        token = self.server_user["token"]
        self.say("Sending \"%s\"..." % sk["name"])

        def send():
            try:
                server_call("POST", "/api/skins/submit", {"skin": sk}, token, timeout=30)
                self.say("Sent \"%s\" - a mod will review it" % sk["name"])
            except ServerError as ex:
                if ex.status == 404:
                    self.say("This server can't take skins yet - ask a mod to "
                             "update it")
                else:
                    self.say("Couldn't send it: %s" % ex)
        run_bg(send)

    def designer_event(self, e):
        d = self.des
        r = self.des_rects()
        if e.type == pygame.KEYDOWN:
            k = e.key
            cmd = e.mod & (pygame.KMOD_CTRL | pygame.KMOD_META)
            if d["typing"]:
                if k in (pygame.K_ESCAPE, pygame.K_RETURN, pygame.K_KP_ENTER, pygame.K_TAB):
                    d["typing"] = False
                elif k == pygame.K_BACKSPACE:
                    d["name"] = d["name"][:-1]
                elif cmd and k == pygame.K_v:
                    d["name"] = (d["name"] + self.clipboard_text())[:SKIN_NAME_MAX]
                elif e.unicode and e.unicode.isprintable() and not cmd \
                        and len(d["name"]) < SKIN_NAME_MAX:
                    d["name"] += e.unicode
                return
            if k == pygame.K_ESCAPE:
                if self.des_skin():
                    self.des_save(quiet=True)          # (never lose a drawing)
                self.state = "skins"
                self.set_skin_mode(MODE_ORDER.index(d["mode"]))
            elif cmd and k == pygame.K_z:
                if d["undo"]:
                    d["pixels"] = d["undo"].pop()
            elif cmd and k == pygame.K_s:
                self.des_save()
            elif k == pygame.K_f:
                d["fill"] = not d["fill"]
            elif k == pygame.K_m:
                d["mirror"] = not d["mirror"]
            elif k == pygame.K_TAB:
                i = MODE_ORDER.index(d["mode"])
                d["mode"] = MODE_ORDER[(i + (-1 if e.mod & pygame.KMOD_SHIFT else 1))
                                       % len(MODE_ORDER)]
            elif pygame.K_1 <= k <= pygame.K_9 or k == pygame.K_0:
                i = 9 if k == pygame.K_0 else k - pygame.K_1
                d["paint"] = self.DES_PAINTS[min(i, len(self.DES_PAINTS) - 1)]
            elif k == pygame.K_e:
                d["paint"] = "."
        elif e.type == pygame.MOUSEBUTTONDOWN and e.button in (1, 3):
            pos = e.pos
            cell = self.des_cell(pos)
            if cell:
                self.des_push_undo()
                d["stroke"] = e.button
                self.des_paint(cell, d["paint"] if e.button == 1 else ".")
                return
            d["typing"] = r["name"].collidepoint(pos)
            if e.button != 1:
                return
            for i, t in enumerate(r["tabs"]):
                if t.collidepoint(pos):
                    d["mode"] = MODE_ORDER[i]
            for i, t in enumerate(r["paints"]):
                if t.collidepoint(pos):
                    d["paint"] = self.DES_PAINTS[i]
            for i, t in enumerate(r["colors"]):
                if t.collidepoint(pos):
                    pal = SKIN_COLOR_CHOICES[i]
                    if pal in d["colors"] and d["pv"] == pal and len(d["colors"]) > 1:
                        d["colors"] = [c for c in d["colors"] if c != pal]
                        d["pv"] = d["colors"][0]
                    else:
                        if pal not in d["colors"]:
                            d["colors"] = [c for c in SKIN_COLOR_CHOICES
                                           if c in d["colors"] or c == pal]
                        d["pv"] = pal
            if r["fill"].collidepoint(pos):
                d["fill"] = not d["fill"]
            elif r["mirror"].collidepoint(pos):
                d["mirror"] = not d["mirror"]
            elif r["undo"].collidepoint(pos) and d["undo"]:
                d["pixels"] = d["undo"].pop()
            elif r["clear"].collidepoint(pos):
                self.des_push_undo()
                d["pixels"] = [["."] * SKIN_GRID for _ in range(SKIN_GRID)]
            elif r["new"].collidepoint(pos):
                if self.des_skin():
                    self.des_save(quiet=True)
                self.open_designer(d["mode"])
            elif r["drafts"].collidepoint(pos):
                if self.des_skin():
                    self.des_save(quiet=True)
                self.des_open_next()
            elif r["save"].collidepoint(pos):
                self.des_save()
            elif r["submit"].collidepoint(pos):
                self.des_submit()
        elif e.type == pygame.MOUSEBUTTONUP:
            d["stroke"] = False
        elif e.type == pygame.MOUSEMOTION and d["stroke"]:
            cell = self.des_cell(e.pos)
            if cell and not d["fill"]:
                self.des_paint(cell, d["paint"] if d["stroke"] == 1 else ".")

    def des_guide(self, mode, size):
        """The outline of the mode's classic skin over the grid, so a drawing can match
        its size (robot / spider / swing: just the body part the grid stands for)."""
        cache = self.__dict__.setdefault("_des_guides", {})
        if (mode, size) in cache:
            return cache[(mode, size)]
        dummy = Player()
        dummy.mode, dummy.anim, dummy.on_ground = mode, 0, True
        spr = make_sprite(dummy, dict(SKINS[mode][0], style="classic"))
        if mode in CUSTOM_BODY_AT:
            px, x, y = CUSTOM_BODY_AT[mode]
            spr = spr.subsurface(pygame.Rect(x, y, SKIN_GRID * px, SKIN_GRID * px)).copy()
        big = pygame.transform.scale(spr, size)
        out = pygame.Surface(size, pygame.SRCALPHA)
        for part in pygame.mask.from_surface(big, 60).connected_components(30):
            pts = part.outline(2)
            if len(pts) > 2:
                pygame.draw.lines(out, (140, 230, 255, 150), True, pts, 2)
        cache[(mode, size)] = out
        return out

    def draw_designer(self):
        s = self.screen
        d = self.des
        r = self.des_rects()
        mx, my = pygame.mouse.get_pos()
        self.draw_menu_bg()
        s.blit(self.mid.render("SKIN DESIGNER", True, (255, 255, 255)), (20, 16))
        sub = self.small.render("Draw a 16 x 16 skin. P and S take the colours of each colour "
                                "option you pick.", True, (150, 160, 200))
        s.blit(sub, (270, 26))
        a, b = PALETTES[d["pv"]]
        for i, t in enumerate(r["tabs"]):                    # game mode tabs
            on = MODE_ORDER[i] == d["mode"]
            pygame.draw.rect(s, (40, 46, 90) if on else (16, 19, 42), t, border_radius=6)
            pygame.draw.rect(s, ACCENT[MODE_ORDER[i]] if on else (60, 68, 120), t,
                             3 if on else 2, border_radius=6)
            tt = self.tiny.render(MODE_ORDER[i].upper(), True, (255, 255, 255))
            s.blit(tt, tt.get_rect(center=t.center))
        g, c = r["grid"], self.DES_CELL                       # the grid
        for y in range(SKIN_GRID):
            for x in range(SKIN_GRID):
                cr = pygame.Rect(g.x + x * c, g.y + y * c, c, c)
                code = d["pixels"][y][x]
                if code == ".":
                    pygame.draw.rect(s, (34, 36, 58) if (x + y) % 2 else (26, 28, 48), cr)
                else:
                    s.fill(a if code == "P" else b if code == "S" else SKIN_PIXELS[code], cr)
        for i in range(SKIN_GRID + 1):
            col = (90, 96, 150) if i in (0, SKIN_GRID // 2, SKIN_GRID) else (46, 50, 84)
            pygame.draw.line(s, col, (g.x + i * c, g.y), (g.x + i * c, g.bottom))
            pygame.draw.line(s, col, (g.x, g.y + i * c), (g.right, g.y + i * c))
        s.blit(self.des_guide(d["mode"], g.size), g.topleft)    # the classic skin's outline
        if d["mirror"]:
            pygame.draw.line(s, (255, 220, 90), (g.centerx, g.y), (g.centerx, g.bottom), 2)
        cell = self.des_cell((mx, my))
        if cell:
            pygame.draw.rect(s, (255, 255, 255), (g.x + cell[0] * c, g.y + cell[1] * c, c, c), 2)
        s.blit(self.small.render("Paint (keys 1-9, 0;  E = eraser;  O = outline)", True,
                                 (200, 205, 235)), (424, 92))
        for i, t in enumerate(r["paints"]):                   # paints
            code = self.DES_PAINTS[i]
            if code == ".":
                pygame.draw.rect(s, (30, 32, 52), t)
                pygame.draw.line(s, (255, 90, 90), t.topleft, t.bottomright, 3)
            else:
                s.fill(a if code == "P" else b if code == "S" else SKIN_PIXELS[code], t)
                if code in "PSO":
                    lt = self.small.render(code, True, (255, 255, 255) if code == "O" else INK)
                    s.blit(lt, lt.get_rect(center=t.center))
            pygame.draw.rect(s, (255, 230, 90) if d["paint"] == code else (70, 76, 120), t,
                             3 if d["paint"] == code else 1)
        for k, label in (("fill", "FILL (F)"), ("mirror", "MIRROR (M)"), ("undo", "UNDO"),
                         ("clear", "CLEAR")):
            on = d.get(k) is True
            t = r[k]
            pygame.draw.rect(s, (50, 90, 70) if on else (30, 34, 70), t, border_radius=6)
            pygame.draw.rect(s, (120, 230, 150) if on else (80, 88, 140), t, 2, border_radius=6)
            lt = self.small.render(label, True, (255, 255, 255))
            s.blit(lt, lt.get_rect(center=t.center))
        s.blit(self.small.render("Name", True, (200, 205, 235)), (r["name"].x, r["name"].y - 18))
        nf = r["name"]
        pygame.draw.rect(s, (8, 8, 20), nf, border_radius=6)
        pygame.draw.rect(s, (255, 230, 90) if d["typing"] else (80, 88, 140), nf, 2,
                         border_radius=6)
        cur = "|" if d["typing"] and (pygame.time.get_ticks() // 450) % 2 == 0 else ""
        nt = self.font.render((d["name"] or ("" if d["typing"] else "click to name it")) + cur,
                              True, (255, 255, 255) if d["name"] else (120, 125, 160))
        s.blit(nt, (nf.x + 8, nf.centery - nt.get_height() // 2))
        s.blit(self.small.render("Colour options (click to add, click again to remove)", True,
                                 (200, 205, 235)), (424, 252))
        for i, t in enumerate(r["colors"]):                   # colour options
            pal = SKIN_COLOR_CHOICES[i]
            on = pal in d["colors"]
            pa, pb = PALETTES[pal]
            dim = (lambda col: col) if on else (lambda col: tuple(int(v * 0.3) for v in col))
            pygame.draw.circle(s, dim(pa), t.center, 17)
            pygame.draw.circle(s, dim(pb), t.center, 7)
            if pal == d["pv"]:
                pygame.draw.circle(s, (255, 230, 90), t.center, 20, 3)
        s.blit(self.small.render("Showing: %s   (%d colour option%s)" % (
            palette_name(d["pv"]), len(d["colors"]), "" if len(d["colors"]) == 1 else "s"),
            True, (160, 170, 210)), (424, 318))
        sk = self.des_skin()                                   # animated preview
        if sk:
            dummy = Player()
            dummy.mode, dummy.anim, dummy.on_ground = d["mode"], self.menu_t, True
            ent = custom_skin_entries("draft", dict(sk, colors=[d["pv"]]))[0]
            spr = pygame.transform.rotozoom(make_sprite(dummy, ent),
                                            -self.menu_t * 3 if d["mode"] == "cube" else 0, 2)
            s.blit(spr, spr.get_rect(center=(520, 392)))
            by = self.account or "you"
            s.blit(self.font.render("\"%s\" by %s" % (sk["name"], by), True,
                                    (255, 220, 120)), (620, 360))
            s.blit(self.small.render("%s skin - %s" % (d["mode"].upper(), (
                "the game draws the legs" if d["mode"] in ("robot", "spider") else
                "the game draws the propeller" if d["mode"] == "swing" else
                "fills the whole player")), True, (160, 170, 210)), (620, 392))
        else:
            s.blit(self.font.render("Your preview shows here", True, (120, 125, 160)),
                   (470, 380))
        for k, label in (("new", "NEW"), ("drafts", "DRAFTS (%d)" % len(self.des_drafts())),
                         ("save", "SAVE DRAFT"), ("submit", "SUBMIT")):
            t = r[k]
            hov = t.collidepoint((mx, my))
            col = (120, 240, 150) if k == "submit" else (120, 200, 255)
            pygame.draw.rect(s, (40, 60, 90) if hov else (24, 30, 60), t, border_radius=8)
            pygame.draw.rect(s, col, t, 2, border_radius=8)
            lt = self.small.render(label, True, (255, 255, 255))
            s.blit(lt, lt.get_rect(center=t.center))
        h = self.small.render("left click: paint   right click: erase   CTRL+Z: undo   "
                              "TAB: game mode   ESC: back (your drawing is saved as a draft)",
                              True, (130, 140, 180))
        s.blit(h, (W // 2 - h.get_width() // 2, H - 26))
        self.present()

    def draw_padlock(self, x, y, k=1.0):
        s = self.screen
        pygame.draw.arc(s, (230, 230, 240), (x - 9 * k, y - 20 * k, 18 * k, 22 * k), 0, math.pi,
                        max(2, int(3 * k)))
        pygame.draw.rect(s, (230, 230, 240), (x - 12 * k, y - 8 * k, 24 * k, 18 * k),
                         border_radius=3)
        pygame.draw.circle(s, (40, 40, 60), (int(x), int(y)), max(2, int(3 * k)))

    def draw_skins(self):
        s = self.screen
        self.draw_menu_bg()
        t = self.big.render("SKINS", True, (255, 255, 255))
        s.blit(t, (W // 2 - t.get_width() // 2, 16))
        sub = self.small.render("pick a skin type, then one of its colours - unlock them by "
                                "beating levels, collecting coins and other tasks",
                                True, (150, 160, 200))
        s.blit(sub, (W // 2 - sub.get_width() // 2, 72))
        mx, my = pygame.mouse.get_pos()
        for i, mode in enumerate(MODE_ORDER):            # one tab per game mode
            r = self.skin_tab_rect(i)
            on = i == self.skin_mode
            hov = r.collidepoint((mx, my))
            pygame.draw.rect(s, (40, 46, 90) if (on or hov) else (16, 19, 42), r,
                             border_radius=8)
            pygame.draw.rect(s, ACCENT[mode] if on else (60, 68, 120), r, 3 if on else 2,
                             border_radius=8)
            tt = self.font.render(mode.upper(), True, (255, 255, 255) if on else (160, 170, 210))
            s.blit(tt, (r.centerx - tt.get_width() // 2, r.centery - tt.get_height() // 2))
        m = MODE_ORDER[self.skin_mode]
        types = skin_types(m)
        equipped = self.skin_for(m)
        dummy = Player()
        dummy.mode, dummy.anim, dummy.on_ground = m, self.menu_t, True
        # the skin types
        for i, (tid, tname, cols) in enumerate(types):
            r = self.skin_type_rect(i, len(types))
            if r.x < 0:
                continue                                    # (scrolled out of view)
            sel, eq = i == self.skin_type, tid == equipped["type"]
            shown = cols[self.skin_color] if sel else cols[self.skin_pick(m, i)]
            ok = any(self.skin_unlocked(c) for c in cols)
            pygame.draw.rect(s, (34, 40, 80) if sel else (16, 19, 42), r, border_radius=10)
            pygame.draw.rect(s, (255, 230, 90) if eq else ACCENT[m] if sel else (50, 56, 100),
                             r, 3 if (sel or eq) else 2, border_radius=10)
            spr = make_sprite(dummy, shown)
            if not self.skin_unlocked(shown):
                spr.fill((40, 40, 60, 255), special_flags=pygame.BLEND_RGBA_MIN)
            s.blit(spr, spr.get_rect(center=(r.centerx, r.y + 44)))
            if not ok:
                self.draw_padlock(r.centerx, r.y + 46)
            nf = self.small if self.small.size(tname)[0] <= r.w - 8 else self.tiny
            nm = nf.render(tname, True, (255, 255, 255) if ok else (140, 140, 170))
            s.blit(nm, (r.centerx - nm.get_width() // 2, r.y + 82))
            n_ok = sum(1 for c in cols if self.skin_unlocked(c))
            tag = ("EQUIPPED" if eq else "LOCKED" if not ok else
                   "%d of %d colours" % (n_ok, len(cols)) if len(cols) > 1 else
                   self.skin_credit(cols[0]))
            if tag:
                tg = self.tiny.render(tag, True, (255, 230, 90) if eq else (255, 120, 120)
                                      if not ok else (160, 200, 255))
                s.blit(tg, (r.centerx - tg.get_width() // 2, r.y + 102))
        off, vis = self.skin_type_off(len(types)), min(len(types), self.SKIN_TYPES_SHOWN)
        for more, x in ((off > 0, 14), (off + vis < len(types), W - 34)):   # scroll arrows
            if more:
                d = -1 if x < W // 2 else 1
                pygame.draw.polygon(s, (220, 225, 255), [(x + 10 - 8 * d, 186), (x + 10 + 8 * d, 201),
                                                         (x + 10 - 8 * d, 216)])
        b = self.CREATE_SKIN_BTN                                # make your own skin
        hov = b.collidepoint((mx, my))
        pygame.draw.rect(s, (60, 120, 80) if hov else (34, 70, 50), b, border_radius=8)
        pygame.draw.rect(s, (120, 240, 150), b, 2, border_radius=8)
        bt = self.font.render("CREATE (C)", True, (255, 255, 255))
        s.blit(bt, bt.get_rect(center=b.center))
        b = self.RELOAD_SKIN_BTN                                # fetch new player skins
        hov = b.collidepoint((mx, my))
        busy = self.repo_skins.get("status") == "loading"
        pygame.draw.rect(s, (50, 80, 130) if hov else (34, 50, 90), b, border_radius=8)
        pygame.draw.rect(s, (130, 180, 255), b, 2, border_radius=8)
        bt = self.font.render("LOADING..." if busy else "RELOAD (R)", True, (255, 255, 255))
        s.blit(bt, bt.get_rect(center=b.center))
        # the highlighted type's colours
        cols = types[self.skin_type][2]
        for i, sk in enumerate(cols):
            r = self.skin_color_rect(i, len(cols))
            ok = self.skin_unlocked(sk)
            sel, eq = i == self.skin_color, sk["id"] == equipped["id"]
            pygame.draw.rect(s, (34, 40, 80) if sel else (16, 19, 42), r, border_radius=8)
            pygame.draw.rect(s, (255, 230, 90) if eq else ACCENT[m] if sel else (50, 56, 100),
                             r, 3 if (sel or eq) else 2, border_radius=8)
            cx, cy = r.x + 20, r.centery                       # the colour swatch
            dim = (lambda c: tuple(int(v * 0.35) for v in c)) if not ok else (lambda c: c)
            pygame.draw.circle(s, dim(sk["a"]), (cx, cy), 12)
            pygame.draw.circle(s, dim(sk["b"]), (cx, cy), 5)
            pygame.draw.circle(s, (20, 22, 40), (cx, cy), 12, 2)
            if not ok:
                self.draw_padlock(cx, cy + 2, 0.55)
            nf = self.small if self.small.size(sk["color"])[0] <= r.w - 44 else self.tiny
            nm = nf.render(sk["color"], True, (255, 255, 255) if ok else (140, 140, 170))
            s.blit(nm, (r.x + 38, r.centery - nm.get_height() // 2))
        # big preview of the highlighted colour
        sk = self.cur_skin()
        dummy.anim = self.menu_t
        down = 34 * (self.skin_color_rows(len(cols)) - 1)     # (room for a 2nd colour row)
        big = pygame.transform.rotozoom(make_sprite(dummy, sk), 0, 2.0 if down else 2.2)
        if not self.skin_unlocked(sk):
            big.fill((40, 40, 60, 255), special_flags=pygame.BLEND_RGBA_MIN)
        s.blit(big, big.get_rect(center=(W // 2 - 190, 412 + down)))
        lines = [sk["name"] + "  -  " + m.upper()]
        if self.skin_credit(sk):
            lines.append(self.skin_credit(sk))
        if self.skin_unlocked(sk):
            lines.append("Equipped" if sk["id"] == equipped["id"] else "Click or ENTER to equip")
        else:
            lines.append(self.unlock_hint(sk))
        for j, ln in enumerate(lines):
            f = self.mid if j == 0 else self.font
            img = f.render(ln, True, (255, 255, 255) if j == 0 else (255, 220, 120)
                           if ln == self.skin_credit(sk) else
                           ((150, 230, 160) if self.skin_unlocked(sk) else (255, 150, 150)))
            s.blit(img, (W // 2 - 80, 368 + down + j * (38 if down else 44)))
        h = self.small.render("LEFT/RIGHT: skin type   UP/DOWN: colour   ENTER / click: equip   "
                              "TAB or 1-8: game mode   C: create   R: reload   ESC: back", True,
                              (130, 140, 180))
        s.blit(h, (W // 2 - h.get_width() // 2, H - 26))
        self.present()

    # ---- backyard theme: a sunny garden full of puppies ----------------------------------
    def make_yard(self):
        sky = pygame.Surface((W, FLOOR))
        for y in range(FLOOR):
            u = y / FLOOR
            pygame.draw.line(sky, (int(105 + 70 * u), int(170 + 50 * u), int(235 - 5 * u)),
                             (0, y), (W, y))
        pygame.draw.circle(sky, (255, 240, 170), (820, 96), 46)       # sun
        pygame.draw.circle(sky, (255, 250, 210), (820, 96), 34)
        rnd = random.Random(4)
        trees = pygame.Surface((1600, FLOOR), pygame.SRCALPHA)      # trees + a doghouse
        x = 40
        n = 0
        while x < 1500:
            if n % 4 == 2:                                          # doghouse
                base = FLOOR - 52
                pygame.draw.rect(trees, (170, 95, 60, 200), (x, base - 50, 80, 50))
                pygame.draw.polygon(trees, (190, 60, 50, 210),
                                    [(x - 10, base - 48), (x + 40, base - 88), (x + 90, base - 48)])
                pygame.draw.ellipse(trees, (60, 35, 30, 220), (x + 26, base - 34, 28, 34))
                x += 160
            else:                                                   # a leafy tree
                th = rnd.randint(120, 200)
                pygame.draw.rect(trees, (120, 85, 55, 190), (x + 30, FLOOR - th + 40, 16, th))
                for _ in range(6):
                    cx = x + 38 + rnd.randint(-40, 40)
                    cy = FLOOR - th + 30 + rnd.randint(-30, 30)
                    pygame.draw.circle(trees, (80 + rnd.randint(0, 40), 160 + rnd.randint(0, 40),
                                               80, 175), (cx, cy), rnd.randint(28, 42))
                x += rnd.randint(150, 230)
            n += 1
        fence = pygame.Surface((240, FLOOR), pygame.SRCALPHA)       # one tile of fence
        top = FLOOR - 70
        pygame.draw.rect(fence, (230, 205, 160, 220), (0, top + 18, 240, 10))
        pygame.draw.rect(fence, (230, 205, 160, 220), (0, top + 48, 240, 10))
        for px in range(6, 240, 30):
            pygame.draw.rect(fence, (240, 220, 180, 230), (px, top, 22, 70))
            pygame.draw.polygon(fence, (240, 220, 180, 230),
                                [(px, top), (px + 11, top - 10), (px + 22, top)])
            pygame.draw.line(fence, (200, 175, 135, 230), (px + 21, top), (px + 21, FLOOR), 2)
        return sky, trees, fence

    def draw_backyard(self, cam):
        s = self.screen
        if self.yard is None:
            self.yard = self.make_yard()
        sky, trees, fence = self.yard
        s.blit(sky, (0, 0))
        t = self.menu_t
        for i in range(5):                                          # drifting clouds
            cx = (i * 260 + t * 0.15 - cam * 0.05) % (W + 300) - 150
            cy = 70 + (i * 37) % 110
            for dx, dy, r in ((0, 0, 24), (24, -10, 28), (50, 0, 22), (26, 8, 22)):
                pygame.draw.circle(s, (250, 252, 255), (int(cx + dx), int(cy + dy)), r)
        ox = (cam * 0.2) % trees.get_width()
        s.blit(trees, (-ox, 0))
        s.blit(trees, (trees.get_width() - ox, 0))
        fx = (cam * 0.4) % fence.get_width()
        for k in range(-1, W // fence.get_width() + 2):
            s.blit(fence, (k * fence.get_width() - fx, 0))
        pygame.draw.rect(s, (110, 185, 90), (0, FLOOR - 14, W, 14))     # lawn
        # puppies chasing tennis balls (faded so they never look like you)
        pack = pygame.Surface((W, FLOOR), pygame.SRCALPHA)
        coats = [((205, 150, 85), None), ((90, 70, 55), None), ((240, 240, 235), (50, 40, 35)),
                 ((180, 180, 185), None), ((230, 190, 120), (150, 100, 60)), ((60, 55, 60), None)]
        span = W + 300
        for i, (coat, spots) in enumerate(coats):
            d = -1 if i % 3 == 1 else 1
            speed = 1.3 + (i % 3) * 0.5
            x = (i * 210 + d * t * speed - cam * 0.45) % span - 150
            hop = abs(math.sin(t * 0.12 + i)) * (22 if i % 2 else 8)
            y = FLOOR - 28 - hop - (i % 2) * 6
            draw_dog(pack, x, y, 1.0 + (i % 3) * 0.2, coat, t + i * 9, flip=d < 0, spots=spots)
            if i % 2 == 0:                                          # the ball it's chasing
                bx = x + d * (60 + 20 * math.sin(t * 0.05 + i))
                by = FLOOR - 24 - abs(math.sin(t * 0.09 + i * 2)) * 70
                pygame.draw.circle(pack, (210, 240, 70), (int(bx), int(by)), 6)
                pygame.draw.arc(pack, (250, 255, 255), (bx - 5, by - 5, 10, 10), 0.5, 2.6, 1)
        pack.set_alpha(185)
        s.blit(pack, (0, 0))

    # ---- crystal theme: a glowing cavern ---------------------------------------------
    @staticmethod
    def make_crystals(width, seed, size, colors, alpha):
        """A wide strip of crystal clusters growing up from the floor and down from the
        ceiling.  Returns the strip and where its brightest crystals are (for glows)."""
        rnd = random.Random(seed)
        strip = pygame.Surface((width, FLOOR), pygame.SRCALPHA)
        glows = []
        x = rnd.randint(0, 60)
        while x < width - 80:
            col = colors[rnd.randrange(len(colors))]
            from_top = rnd.random() < 0.45
            for _ in range(rnd.randint(2, 4)):          # a cluster of a few crystals
                w = rnd.randint(10, 22) * size
                h = rnd.randint(40, 140) * size
                cx = x + rnd.randint(-18, 18) * size
                lean = rnd.uniform(-0.35, 0.35) * h
                base = CEIL if from_top else FLOOR
                d = 1 if from_top else -1
                pts = [(cx - w / 2, base), (cx - w / 2 + lean * 0.1, base + d * h * 0.75),
                       (cx + lean * 0.3, base + d * h), (cx + w / 2 + lean * 0.1,
                                                         base + d * h * 0.75),
                       (cx + w / 2, base)]
                pygame.draw.polygon(strip, col + (alpha,), pts)
                light = tuple(min(255, v + 70) for v in col) + (alpha,)
                pygame.draw.polygon(strip, light, [pts[0], pts[1], pts[2],
                                                   ((pts[0][0] + pts[4][0]) / 2, base)])
                pygame.draw.line(strip, (255, 255, 255, alpha), pts[2],
                                 ((pts[0][0] + pts[4][0]) / 2, base), 1)
                if rnd.random() < 0.4:
                    glows.append((cx + lean * 0.3, base + d * h * 0.8, col))
            x += rnd.randint(90, 200)
        return strip, glows

    def draw_crystal(self, cam):
        s = self.screen
        if self.cave is None:
            bg = pygame.Surface((W, FLOOR))
            for y in range(FLOOR):
                u = abs(y / FLOOR - 0.5) * 2          # darker towards floor and ceiling
                c = (int(26 - 14 * u), int(14 - 8 * u), int(52 - 28 * u))
                pygame.draw.line(bg, c, (0, y), (W, y))
            # kept dim and see-through so scenery never looks like real spikes
            far, _ = self.make_crystals(1500, 5, 0.8, [(60, 45, 120), (35, 75, 110),
                                                        (90, 45, 100)], 110)
            near, glows = self.make_crystals(1700, 9, 1.2, [(105, 70, 170), (65, 150, 160),
                                                             (150, 70, 140)], 130)
            self.cave = (bg, far, near, glows)
        bg, far, near, glows = self.cave
        s.blit(bg, (0, 0))
        t = self.menu_t
        ox = (cam * 0.15) % far.get_width()
        s.blit(far, (-ox, 0))
        s.blit(far, (far.get_width() - ox, 0))
        nx = (cam * 0.35) % near.get_width()
        glow = pygame.Surface((W, FLOOR), pygame.SRCALPHA)        # pulsing crystal light
        for i, (gx, gy, col) in enumerate(glows):
            for off in (0, near.get_width()):
                px = gx - nx + off
                if -60 < px < W + 60:
                    r = 34 + 8 * math.sin(t * 0.05 + i)
                    pygame.draw.circle(glow, col + (40,), (int(px), int(gy)), int(r))
                    pygame.draw.circle(glow, col + (40,), (int(px), int(gy)), int(r * 0.55))
        s.blit(glow, (0, 0))
        s.blit(near, (-nx, 0))
        s.blit(near, (near.get_width() - nx, 0))
        for i in range(30):                                       # drifting sparkles
            x = (i * 97 + t * (0.3 + (i % 4) * 0.15) - cam * 0.45) % W
            y = CEIL + 20 + (i * 53 + math.sin(t * 0.02 + i) * 30) % (FLOOR - CEIL - 40)
            if (t // 7 + i) % 5:
                c = ((200, 170, 255), (160, 255, 245), (255, 180, 240))[i % 3]
                pygame.draw.circle(s, c, (int(x), int(y)), 1 + (i % 3 == 0))

    # ---- gold vault theme: steel walls, round vault doors and stacks of gold ----------
    @staticmethod
    def make_vault_wall():
        """The back wall: dark bronze steel panels with rivets (tiles every 160 px)."""
        wall = pygame.Surface((W + 160, FLOOR))
        for y in range(FLOOR):
            u = y / FLOOR
            wall.fill((int(52 - 22 * u), int(36 - 16 * u), int(14 - 6 * u)), (0, y, W + 160, 1))
        for px in range(0, W + 160, 160):
            for py in range(0, FLOOR, 120):
                r = pygame.Rect(px + 4, py + 4, 152, 112)
                pygame.draw.rect(wall, (66, 48, 20), r, border_radius=6)
                pygame.draw.rect(wall, (30, 21, 8), r, 2, border_radius=6)
                pygame.draw.line(wall, (86, 64, 28), (r.x + 6, r.y + 3), (r.right - 6, r.y + 3))
                for rx, ry in ((r.x + 9, r.y + 9), (r.right - 10, r.y + 9),
                               (r.x + 9, r.bottom - 10), (r.right - 10, r.bottom - 10)):
                    pygame.draw.circle(wall, (110, 84, 36), (rx, ry), 3)
                    pygame.draw.circle(wall, (30, 21, 8), (rx + 1, ry + 1), 1)
        return wall

    @staticmethod
    def make_vault_shelves(width, seed):
        """Shelves of gold bars and coin stacks (see-through, so it never looks like
        something you can hit).  Tiles seamlessly."""
        rnd = random.Random(seed)
        strip = pygame.Surface((width, FLOOR), pygame.SRCALPHA)
        gold, light, dark = (235, 180, 50), (255, 230, 130), (150, 105, 25)
        x = 30
        while x < width - 260:
            sw = rnd.choice((180, 220, 260))
            for sy in (FLOOR - 150, FLOOR - 290):           # two shelves, one above the other
                if sy < CEIL + 40:
                    continue
                pygame.draw.rect(strip, (95, 70, 30), (x, sy, sw, 8))
                pygame.draw.rect(strip, (60, 42, 16), (x + 8, sy + 8, 6, 20))
                pygame.draw.rect(strip, (60, 42, 16), (x + sw - 14, sy + 8, 6, 20))
                if rnd.random() < 0.6:                       # a pyramid of gold bars
                    rows = rnd.choice((2, 3))
                    bx0 = x + 14 + rnd.randint(0, max(0, sw - 130))
                    for row in range(rows):
                        n = rows - row
                        for k in range(n):
                            bx = bx0 + row * 17 + k * 34
                            by = sy - 14 * (row + 1)
                            pygame.draw.polygon(strip, gold, [(bx, by + 14), (bx + 32, by + 14),
                                                              (bx + 26, by), (bx + 6, by)])
                            pygame.draw.line(strip, light, (bx + 7, by + 2), (bx + 25, by + 2), 2)
                            pygame.draw.polygon(strip, dark, [(bx, by + 14), (bx + 32, by + 14),
                                                              (bx + 26, by), (bx + 6, by)], 1)
                else:                                        # stacks of coins
                    for k in range(rnd.randint(2, 4)):
                        cx = x + 26 + k * 40 + rnd.randint(-4, 4)
                        for h in range(rnd.randint(2, 6)):
                            cy = sy - 5 - h * 6
                            pygame.draw.ellipse(strip, dark, (cx - 14, cy - 3, 28, 10))
                            pygame.draw.ellipse(strip, gold, (cx - 14, cy - 5, 28, 10))
                        pygame.draw.ellipse(strip, light, (cx - 8, cy - 4, 16, 5), 1)
            x += sw + rnd.randint(60, 160)
        strip.set_alpha(150)
        return strip

    def draw_vault_door(self, s, x, y, r, t):
        """A big round vault door with bolts and a turning handle wheel."""
        pygame.draw.circle(s, (40, 28, 10), (x, y), r + 10)           # the frame
        pygame.draw.circle(s, (120, 92, 40), (x, y), r + 10, 4)
        pygame.draw.circle(s, (96, 72, 30), (x, y), r)                # the door
        pygame.draw.circle(s, (130, 100, 44), (x, y), r, 3)
        pygame.draw.circle(s, (78, 58, 24), (x, y), int(r * 0.72), 3)
        for k in range(16):                                           # bolts round the rim
            a = k * math.tau / 16
            pygame.draw.circle(s, (160, 126, 60), (int(x + math.cos(a) * r * 0.86),
                                                   int(y + math.sin(a) * r * 0.86)), 4)
        spin = t * 0.01
        for k in range(6):                                            # handle wheel
            a = spin + k * math.tau / 6
            ex, ey = x + math.cos(a) * r * 0.42, y + math.sin(a) * r * 0.42
            pygame.draw.line(s, (170, 135, 60), (x, y), (int(ex), int(ey)), 5)
            pygame.draw.circle(s, (200, 165, 80), (int(ex), int(ey)), 6)
        pygame.draw.circle(s, (70, 52, 20), (x, y), int(r * 0.42), 3)
        pygame.draw.circle(s, (190, 150, 70), (x, y), 12)
        pygame.draw.circle(s, (90, 66, 26), (x, y), 12, 2)
        for k in range(12):                                           # combination dial marks
            a = -spin * 2 + k * math.tau / 12
            pygame.draw.line(s, (60, 44, 16), (int(x + math.cos(a) * 7), int(y + math.sin(a) * 7)),
                             (int(x + math.cos(a) * 11), int(y + math.sin(a) * 11)), 1)

    def draw_vault(self, cam):
        s = self.screen
        if self.vault is None:
            self.vault = (self.make_vault_wall(), self.make_vault_shelves(1900, 7))
        wall, shelves = self.vault
        t = self.menu_t
        s.blit(wall, (-((cam * 0.1) % 160), 0))
        doors = pygame.Surface((W, FLOOR), pygame.SRCALPHA)          # far: vault doors
        span = 1300
        for i in range(2):
            x = int((i * span / 2 + 380 - cam * 0.2) % span - 200)
            if -200 < x < W + 200:
                self.draw_vault_door(doors, x, int((CEIL + FLOOR) / 2 - 10), 120, t + i * 90)
        doors.set_alpha(120)
        s.blit(doors, (0, 0))
        sx = (cam * 0.35) % shelves.get_width()                       # mid: gold on shelves
        s.blit(shelves, (-sx, 0))
        s.blit(shelves, (shelves.get_width() - sx, 0))
        for i in range(26):                                           # glints of gold
            x = (i * 131 - cam * 0.45) % W
            y = CEIL + 20 + (i * 67) % (FLOOR - CEIL - 40)
            ph = (t * 0.06 + i * 0.9) % math.tau
            if ph < 1.6:
                r = int(2 + 5 * math.sin(ph / 1.6 * math.pi))
                c = (255, 235, 150)
                pygame.draw.line(s, c, (int(x - r), int(y)), (int(x + r), int(y)), 1)
                pygame.draw.line(s, c, (int(x), int(y - r)), (int(x), int(y + r)), 1)

    # ---- city theme: a night skyline with helicopters ---------------------------------
    @staticmethod
    def make_skyline(width, seed, base_h, var_h, body, lit, win_chance):
        """One wide strip of buildings (tiles seamlessly) with some windows lit."""
        rnd = random.Random(seed)
        strip = pygame.Surface((width, FLOOR), pygame.SRCALPHA)
        antennas = []
        x = 0
        while x < width:
            bw = rnd.choice((40, 56, 64, 72, 88))
            bw = min(bw, width - x)
            if bw < 24:
                break
            h = base_h + rnd.randint(0, var_h)
            top = FLOOR - h
            pygame.draw.rect(strip, body, (x, top, bw - 4, h))
            if rnd.random() < 0.3:                   # a stepped roof
                pygame.draw.rect(strip, body, (x + bw // 4, top - 18, bw // 2 - 4, 18))
            for wy in range(top + 8, FLOOR - 6, 14):
                for wx in range(x + 6, x + bw - 10, 10):
                    if rnd.random() < win_chance:
                        pygame.draw.rect(strip, lit[rnd.randrange(len(lit))], (wx, wy, 4, 6))
            if rnd.random() < 0.35:                  # rooftop antenna
                ax = x + bw // 2
                pygame.draw.line(strip, body, (ax, top), (ax, top - 30), 2)
                antennas.append((ax, top - 30))
            x += bw
        return strip, antennas

    def draw_heli(self, s, x, y, d, t, size=1.0, beam=False):
        """A background helicopter facing direction d (+1 right, -1 left)."""
        body = (30, 32, 55)

        def P(px, py):
            return int(x + px * d * size), int(y + py * size)
        if beam:                                         # searchlight sweeping below
            sw = math.sin(t * 0.02) * 40
            cone = pygame.Surface((W, FLOOR), pygame.SRCALPHA)
            pygame.draw.polygon(cone, (255, 250, 200, 34),
                                [P(6, 8), P(-30 + sw / size, 260), P(50 + sw / size, 260)])
            s.blit(cone, (0, 0))
        pygame.draw.line(s, body, P(-12, 0), P(-36, -3), max(2, int(4 * size)))   # tail
        tr = int(6 * abs(math.cos(t * 1.2)) * size) + 1
        pygame.draw.line(s, body, (P(-36, -3)[0], P(-36, -3)[1] - tr),
                         (P(-36, -3)[0], P(-36, -3)[1] + tr), 2)
        pygame.draw.ellipse(s, body, (min(P(-14, -9)[0], P(16, 9)[0]), P(-14, -9)[1],
                                      int(30 * size), int(18 * size)))
        pygame.draw.ellipse(s, (255, 220, 120), (min(P(4, -6)[0], P(13, 1)[0]), P(4, -6)[1],
                                                 int(9 * size), int(7 * size)))   # cockpit
        pygame.draw.line(s, body, P(-10, 11), P(12, 11), 2)                  # skid
        pygame.draw.line(s, body, P(0, -9), P(0, -13), 2)
        bw = int(30 * abs(math.cos(t * 0.9)) * size) + 3
        pygame.draw.line(s, (90, 95, 120), (P(0, -13)[0] - bw, P(0, -13)[1]),
                         (P(0, -13)[0] + bw, P(0, -13)[1]), 2)
        if (t // 20) % 2:                                                    # nav lights
            pygame.draw.circle(s, (255, 60, 60), P(-36, -3), 2)
            pygame.draw.circle(s, (80, 255, 120), P(14, 2), 2)

    def draw_city(self, cam):
        s = self.screen
        if self.city is None:
            sky = pygame.Surface((W, FLOOR))
            for y in range(FLOOR):
                u = y / FLOOR                       # deep night above, warm glow below
                c = (int(16 + 70 * u ** 2), int(14 + 26 * u ** 2), int(48 + 40 * u))
                pygame.draw.line(sky, c, (0, y), (W, y))
            rnd = random.Random(7)
            for _ in range(70):                     # stars
                sx, sy = rnd.randrange(W), rnd.randrange(FLOOR // 2)
                sky.set_at((sx, sy), (200, 200, 230))
            pygame.draw.circle(sky, (245, 240, 215), (760, 92), 26)        # moon
            far, _ = self.make_skyline(1600, 3, 110, 150, (34, 30, 70),
                                       [(120, 110, 70), (90, 100, 140)], 0.18)
            near, ants = self.make_skyline(1800, 11, 60, 190, (16, 14, 36),
                                           [(255, 215, 110), (255, 240, 170), (140, 200, 255)],
                                           0.28)
            self.city = (sky, far, near, ants)
        sky, far, near, ants = self.city
        s.blit(sky, (0, 0))
        t = self.menu_t
        ox = (cam * 0.12) % far.get_width()
        s.blit(far, (-ox, 0))
        s.blit(far, (far.get_width() - ox, 0))
        # helicopters weave between the two layers of buildings
        span = W + 400
        for i in range(5):
            d = 1 if i % 2 == 0 else -1
            speed = 1.4 + (i % 3) * 0.5
            x = (i * 260 + d * t * speed - cam * 0.2) % span - 200
            y = 70 + (i * 67) % 200 + math.sin(t * 0.03 + i * 2) * 10
            self.draw_heli(s, x, y, d, t + i * 11, 0.8 + (i % 3) * 0.25, beam=(i == 1))
        nx = (cam * 0.3) % near.get_width()
        s.blit(near, (-nx, 0))
        s.blit(near, (near.get_width() - nx, 0))
        if (t // 30) % 2 == 0:                      # blinking antenna lights
            for ax, ay in ants:
                for off in (0, near.get_width()):
                    px = ax - nx + off
                    if -5 < px < W + 5:
                        pygame.draw.circle(s, (255, 70, 70), (int(px), ay), 3)

    # ---- ocean theme: open blue water with dolphins ----------------------------------
    def draw_ocean(self, cam):
        s = self.screen
        if self.sea is None:                        # bright near the surface, deep below
            self.sea = pygame.Surface((W, FLOOR))
            for y in range(FLOOR):
                u = y / FLOOR
                c = (int(40 - 25 * u), int(150 - 90 * u), int(220 - 100 * u))
                pygame.draw.line(self.sea, c, (0, y), (W, y))
        s.blit(self.sea, (0, 0))
        t = self.menu_t
        # the surface shimmering just under the ceiling
        for i in range(-1, W // 60 + 2):
            x = i * 60 - (cam * 0.3 + t * 0.6) % 60
            y = CEIL + 8 + math.sin(t * 0.05 + i) * 3
            pygame.draw.arc(s, (150, 220, 255), (x, y, 60, 14), 0.3, 2.8, 2)
        rays = pygame.Surface((W, FLOOR), pygame.SRCALPHA)
        for i in range(6):
            x = (i * 190 - cam * 0.12) % (W + 260) - 130 + math.sin(t * 0.012 + i) * 25
            pygame.draw.polygon(rays, (210, 245, 255, 26),
                                [(x, 0), (x + 50, 0), (x + 190, FLOOR), (x + 110, FLOOR)])
        s.blit(rays, (0, 0))
        # sandy dunes on the sea floor
        pts = [(0, FLOOR)]
        for x in range(0, W + 41, 40):
            wx = x + cam * 0.4
            pts.append((x, FLOOR - 26 - 14 * math.sin(wx * 0.011) - 6 * math.sin(wx * 0.031)))
        pts.append((W, FLOOR))
        pygame.draw.polygon(s, (60, 110, 140), pts)
        # dolphins: a pod swimming past, some leaping in arcs (faded so they never look
        # like your own dolphin)
        haze = pygame.Surface((W, FLOOR), pygame.SRCALPHA)
        span = W + 360
        for i in range(7):
            d = -1 if i % 3 == 2 else 1
            speed = 1.1 + (i % 3) * 0.35
            x = (i * 173 + d * t * speed - cam * 0.3) % span - 180
            ph = t * 0.035 + i * 1.3
            y = 120 + (i * 53) % 230 + math.sin(ph) * 26
            ang = math.degrees(math.atan2(-math.cos(ph) * 26 * 0.035, speed)) * d
            size = 0.75 + (i % 3) * 0.25
            spr = pygame.Surface((int(90 * size) + 20, int(60 * size) + 20), pygame.SRCALPHA)
            draw_dolphin(spr, spr.get_width() // 2, spr.get_height() // 2, size,
                         (130, 165, 200), (210, 225, 240), t + i * 17, flip=d < 0)
            spr = pygame.transform.rotate(spr, ang)
            haze.blit(spr, spr.get_rect(center=(int(x), int(y))))
        haze.set_alpha(125)
        s.blit(haze, (0, 0))
        for i in range(18):                         # a few bubbles
            x = (i * 107 - cam * 0.5) % W + math.sin((t + i * 40) * 0.05) * 5
            y = FLOOR - ((t * (0.7 + (i % 3) * 0.3) + i * 71) % (FLOOR + 40))
            pygame.draw.circle(s, (210, 245, 255), (int(x), int(y)), 2 + i % 3, 1)

    def draw_theme(self, theme, cam, camy, bg, water_y):
        """One background theme over the screen (clip it to draw it in an area only).
        water_y: where the water's surface goes for the WATER SURFACE theme."""
        if theme == "underwater":
            self.draw_underwater(cam)
        elif theme == "ocean":
            self.draw_ocean(cam)
        elif theme == "city":
            self.draw_city(cam)
        elif theme == "crystal":
            self.draw_crystal(cam)
        elif theme == "backyard":
            self.draw_backyard(cam)
        elif theme == "surface":
            self.draw_surface(cam, water_y)
        elif theme == "vault":
            self.draw_vault(cam)
        elif theme == "winter":
            self.draw_winter(cam)
        elif theme in ("spring", "summer", "fall"):
            self.draw_season(theme, cam)
        else:                                    # NORMAL: a parallax grid
            s = self.screen
            grid = tuple(min(255, v + 14) for v in bg)
            off = (cam * 0.4) % 80
            for i in range(-1, W // 80 + 2):
                x = int(i * 80 - off)
                pygame.draw.line(s, grid, (x, 0), (x, FLOOR), 1)
            yoff = (camy * 0.4) % 80
            for i in range(-1, H // 80 + 2):
                y = int(i * 80 + yoff)
                pygame.draw.line(s, grid, (0, y), (W, y), 1)

    # ---- winter theme: a snowy night with pine trees and lights ---------------------------
    def make_winter(self):
        sky = pygame.Surface((W, FLOOR))
        for y in range(FLOOR):
            u = y / FLOOR
            pygame.draw.line(sky, (int(14 + 40 * u), int(22 + 50 * u), int(58 + 70 * u)),
                             (0, y), (W, y))
        rnd = random.Random(12)
        for _ in range(70):                                         # stars
            x, y = rnd.randrange(W), rnd.randrange(FLOOR // 2)
            sky.set_at((x, y), (230, 235, 255))
        pygame.draw.circle(sky, (250, 250, 230), (790, 90), 38)     # moon
        u = 80 / FLOOR
        pygame.draw.circle(sky, (int(14 + 40 * u), int(22 + 50 * u), int(58 + 70 * u)),
                           (806, 80), 34)
        layers = []
        for k, (col, base, amp, trees) in enumerate((((70, 90, 140), 150, 40, (40, 70, 90)),
                                                     ((120, 145, 190), 95, 30, (30, 60, 70)))):
            surf = pygame.Surface((1600, FLOOR), pygame.SRCALPHA)
            pts = [(0, FLOOR)]
            for x in range(0, 1601, 20):
                pts.append((x, FLOOR - base - amp * math.sin(x * 2 * math.pi / 800 + k * 2)
                            - amp * 0.4 * math.sin(x * 2 * math.pi / 400 + k)))
            pts.append((1600, FLOOR))
            pygame.draw.polygon(surf, col, pts)
            x = 30 + k * 60
            while x < 1580:                                         # pine trees
                hy = FLOOR - base - amp * math.sin(x * 2 * math.pi / 800 + k * 2) \
                    - amp * 0.4 * math.sin(x * 2 * math.pi / 400 + k)
                h = rnd.randint(50, 90) * (1 if k else 0.7)
                for j in range(3):
                    w = h * (0.45 - j * 0.11)
                    top = hy - h + j * h * 0.22
                    pygame.draw.polygon(surf, trees, [(x, top), (x - w, top + h * 0.5),
                                                      (x + w, top + h * 0.5)])
                    pygame.draw.polygon(surf, (235, 240, 255), [(x, top), (x - w * 0.35,
                                        top + h * 0.17), (x + w * 0.35, top + h * 0.17)])
                if k and rnd.random() < 0.6:                       # string lights
                    for j in range(5):
                        lc = ((255, 90, 90), (255, 220, 80), (90, 220, 120),
                              (90, 170, 255))[(j + int(x)) % 4]
                        pygame.draw.circle(surf, lc, (int(x - h * 0.25 + j * h * 0.12),
                                                      int(hy - h * 0.35 + (j % 2) * 4)), 2)
                x += rnd.randint(70, 170)
            layers.append(surf)
        return sky, layers

    def draw_winter(self, cam):
        s = self.screen
        if getattr(self, "winter_bits", None) is None:
            self.winter_bits = self.make_winter()
        sky, layers = self.winter_bits
        s.blit(sky, (0, 0))
        for k, layer in enumerate(layers):
            off = int(cam * (0.12 + 0.18 * k)) % 1600
            s.blit(layer, (-off, 0))
            if off > 1600 - W:
                s.blit(layer, (1600 - off, 0))
        t = self.menu_t
        for i in range(60):                                         # falling snow
            sp = 0.6 + (i % 4) * 0.35
            x = (i * 97 + math.sin((t + i * 30) * 0.03) * 14 - cam * 0.2 * sp) % W
            y = (i * 61 + t * sp) % FLOOR
            pygame.draw.circle(s, (240, 245, 255), (int(x), int(y)), 1 + i % 3)

    # ---- seasons: SPRING (blossom meadow), SUMMER (beach), FALL (autumn dusk) -------------
    SEASONS = {
        "spring": {"sky": ((120, 190, 245), (205, 235, 255)), "sun": (250, 245, 200),
                   "hills": ((120, 190, 120), (90, 165, 95)), "trunk": (110, 80, 60),
                   "leaves": ((255, 185, 215), (250, 160, 200), (255, 225, 240)),
                   "fall": ((255, 190, 220), (255, 235, 245)), "clouds": True},
        "summer": {"sky": ((60, 160, 240), (180, 230, 255)), "sun": (255, 235, 120),
                   "hills": ((40, 150, 200), (240, 215, 150)), "trunk": (150, 110, 70),
                   "leaves": ((60, 170, 80), (80, 190, 90), (50, 150, 70)),
                   "fall": None, "clouds": True, "palms": True},
        "fall": {"sky": ((60, 40, 90), (245, 150, 80)), "sun": (255, 225, 170),
                 "hills": ((110, 60, 60), (80, 45, 40)), "trunk": (70, 45, 35),
                 "leaves": ((235, 120, 40), (210, 70, 40), (240, 180, 60)),
                 "fall": ((235, 120, 40), (210, 70, 40), (240, 180, 60)), "clouds": False,
                 "pumpkins": True},
    }

    def make_season(self, kind):
        c = self.SEASONS[kind]
        sky = pygame.Surface((W, FLOOR))
        (r0, g0, b0), (r1, g1, b1) = c["sky"]
        for y in range(FLOOR):
            u = y / FLOOR
            pygame.draw.line(sky, (int(r0 + (r1 - r0) * u), int(g0 + (g1 - g0) * u),
                                   int(b0 + (b1 - b0) * u)), (0, y), (W, y))
        rnd = random.Random(len(kind) * 7)
        if kind == "fall":                                          # a big low moon
            pygame.draw.circle(sky, c["sun"], (760, 150), 54)
            pygame.draw.circle(sky, (250, 210, 150), (745, 140), 10)
            pygame.draw.circle(sky, (250, 210, 150), (780, 170), 7)
        else:
            pygame.draw.circle(sky, c["sun"], (800, 80), 42)
            if kind == "summer":
                for a in range(12):
                    ang = a * math.pi / 6
                    pygame.draw.line(sky, c["sun"], (800 + 52 * math.cos(ang),
                                                     80 + 52 * math.sin(ang)),
                                     (800 + 68 * math.cos(ang), 80 + 68 * math.sin(ang)), 4)
        layers = []
        for k in range(2):
            surf = pygame.Surface((1600, FLOOR), pygame.SRCALPHA)
            base, amp = (170, 30) if k == 0 else (90, 22)
            if kind == "summer" and k == 0:                         # the sea, then sand
                pygame.draw.rect(surf, c["hills"][0], (0, FLOOR - base, 1600, base))
                for x in range(0, 1600, 60):
                    pygame.draw.arc(surf, (230, 245, 255), (x, FLOOR - base - 6, 60, 14),
                                    0, math.pi, 2)
                layers.append(surf)
                continue
            hy = lambda x: FLOOR - base - amp * math.sin(x * 2 * math.pi / 800 + k * 2) \
                - amp * 0.4 * math.sin(x * 2 * math.pi / 400 + k)
            pts = [(0, FLOOR)] + [(x, hy(x)) for x in range(0, 1601, 20)] + [(1600, FLOOR)]
            pygame.draw.polygon(surf, c["hills"][k], pts)
            x = 40 + k * 70
            while x < 1560:
                y0 = hy(x)
                h = rnd.randint(60, 100) * (1 if k else 0.7)
                if c.get("palms") and k:                            # palm trees
                    pts2 = [(x + math.sin(j / 6) * 18, y0 - h * j / 6) for j in range(7)]
                    pygame.draw.lines(surf, c["trunk"], False, pts2, 7)
                    tx, ty = pts2[-1]
                    for a in range(6):
                        ang = math.pi + a * math.pi / 5
                        pygame.draw.line(surf, c["leaves"][a % 3], (tx, ty),
                                         (tx + 46 * math.cos(ang), ty - 18 * math.sin(ang)
                                          + 14), 6)
                    if rnd.random() < 0.5:                         # a beach ball
                        pygame.draw.circle(surf, (255, 90, 90), (int(x + 50), int(y0 - 9)), 9)
                        pygame.draw.circle(surf, (255, 255, 255), (int(x + 50), int(y0 - 9)),
                                           9, 3)
                elif not c.get("palms"):                            # round trees
                    pygame.draw.rect(surf, c["trunk"], (x - 4, y0 - h * 0.55, 8, h * 0.55))
                    for j in range(4):
                        pygame.draw.circle(surf, c["leaves"][j % 3],
                                           (int(x + (j - 1.5) * h * 0.14),
                                            int(y0 - h * 0.6 - (j % 2) * h * 0.12)),
                                           int(h * 0.22))
                    if c.get("pumpkins") and k and rnd.random() < 0.5:
                        px = int(x + 30)
                        pygame.draw.ellipse(surf, (240, 130, 30), (px - 11, y0 - 16, 22, 16))
                        pygame.draw.line(surf, (60, 110, 40), (px, y0 - 16), (px + 2, y0 - 21), 3)
                    if kind == "spring" and k:                     # flowers in the grass
                        for j in range(5):
                            fx = int(x + rnd.randint(-40, 40))
                            pygame.draw.circle(surf, ((255, 255, 255), (255, 220, 80),
                                                      (255, 150, 200))[j % 3],
                                               (fx, int(hy(fx) + 6)), 3)
                x += rnd.randint(80, 180)
            layers.append(surf)
        return sky, layers

    def draw_season(self, kind, cam):
        s = self.screen
        bits = self.__dict__.setdefault("_season_bits", {})
        if kind not in bits:
            bits[kind] = self.make_season(kind)
        sky, layers = bits[kind]
        s.blit(sky, (0, 0))
        t = self.menu_t
        c = self.SEASONS[kind]
        if c["clouds"]:
            for i in range(5):
                x = (i * 230 - cam * 0.05 - t * 0.2) % (W + 300) - 150
                y = 60 + (i * 47) % 110
                for dx, dy, r in ((0, 0, 20), (22, -8, 24), (48, 0, 18), (24, 6, 20)):
                    pygame.draw.circle(s, (250, 252, 255), (int(x + dx), int(y + dy)), r)
        for k, layer in enumerate(layers):
            off = int(cam * (0.12 + 0.18 * k)) % 1600
            s.blit(layer, (-off, 0))
            if off > 1600 - W:
                s.blit(layer, (1600 - off, 0))
        if c["fall"]:                                               # petals / leaves
            for i in range(36):
                sp = 0.5 + (i % 4) * 0.3
                x = (i * 113 + math.sin((t + i * 40) * 0.025) * 30 - cam * 0.25 * sp) % W
                y = (i * 71 + t * sp * 0.8) % FLOOR
                a = (t * 0.05 + i) % (2 * math.pi)
                pygame.draw.ellipse(s, c["fall"][i % len(c["fall"])],
                                    (int(x), int(y), 4 + int(3 * abs(math.cos(a))), 4))
        elif kind == "summer":                                      # sparkles on the sea
            for i in range(14):
                x = (i * 97 - cam * 0.12) % W
                if math.sin(t * 0.08 + i * 1.7) > 0.5:
                    pygame.draw.circle(s, (255, 255, 255), (int(x), FLOOR - 160 + (i * 37) % 60), 2)

    # ---- water surface theme ---------------------------------------------------------------
    def draw_surface(self, cam, wy):
        """The water's surface: sky above, waves rolling along the waterline, water below."""
        s = self.screen
        t = self.menu_t
        wy = int(wy)
        if self.surface_bits is None:              # gradients, made once
            sky = pygame.Surface((W, H))
            for y in range(H):
                u = y / H
                pygame.draw.line(sky, (int(120 + 90 * u), int(185 + 50 * u), int(240 + 10 * u)),
                                 (0, y), (W, y))
            deep = pygame.Surface((W, H), pygame.SRCALPHA)
            for y in range(H):                     # darker the deeper it goes
                pygame.draw.line(deep, (5, 25, 60, min(200, int(y * 0.55))), (0, y), (W, y))
            self.surface_bits = (sky, deep)
        sky, deep = self.surface_bits
        s.blit(sky, (0, min(0, wy - H // 2)))
        # sun and clouds (far away: they barely move)
        sun = (W - 150 - int(cam * 0.02) % 40, max(40, wy - 190))
        pygame.draw.circle(s, (255, 245, 200), sun, 34)
        pygame.draw.circle(s, (255, 250, 225), sun, 26)
        for i in range(5):
            x = (i * 230 - cam * 0.08 - t * 0.15) % (W + 300) - 150
            y = wy - 120 - (i * 47) % 110
            for dx, dy, r in ((0, 0, 22), (24, -8, 26), (52, 0, 20), (26, 6, 22)):
                pygame.draw.circle(s, (250, 252, 255), (int(x + dx), int(y + dy)), r)

        def wave(wx, k):
            return (wy + k * (6 * math.sin(wx * 0.018 + t * 0.045)
                              + 3 * math.sin(wx * 0.047 - t * 0.07)))
        # a lighter wave behind, then the water in front
        back = [(0, H)] + [(x, wave(x + cam * 0.5 + 300, 1.3) - 8)
                           for x in range(0, W + 17, 16)] + [(W, H)]
        pygame.draw.polygon(s, (70, 160, 215), back)
        front = [(x, wave(x + cam * 0.8, 1.0)) for x in range(0, W + 17, 16)]
        pygame.draw.polygon(s, (35, 120, 190), [(0, H)] + front + [(W, H)])
        s.blit(deep, (0, wy))
        rays = pygame.Surface((W, H), pygame.SRCALPHA)   # sunlight under the water
        for i in range(5):
            x = (i * 210 - cam * 0.15) % (W + 240) - 120 + math.sin(t * 0.01 + i) * 20
            pygame.draw.polygon(rays, (200, 240, 255, 22),
                                [(x, wy), (x + 40, wy), (x + 160, wy + 300), (x + 90, wy + 300)])
        s.blit(rays, (0, 0))
        pygame.draw.lines(s, (225, 245, 255), False, front, 3)     # foam on the waves
        for i in range(0, len(front) - 1, 3):
            fx, fy = front[i]
            if math.sin(fx * 0.05 + t * 0.03 + cam * 0.04) > 0.6:
                pygame.draw.circle(s, (240, 250, 255), (int(fx), int(fy) - 1), 3)
        for i in range(14):                        # bubbles rising under the surface
            x = (i * 97 - cam * 0.6) % W + math.sin((t + i * 30) * 0.05) * 4
            y = wy + 220 - ((t * (0.6 + (i % 3) * 0.3) + i * 53) % 210)
            pygame.draw.circle(s, (210, 240, 255), (int(x), int(y)), 2 + i % 2, 1)

    # ---- underwater theme ------------------------------------------------------------------
    def draw_underwater(self, cam):
        s = self.screen
        if self.ocean is None:                      # vertical gradient, made once
            self.ocean = pygame.Surface((W, FLOOR))
            for y in range(FLOOR):
                u = y / FLOOR
                c = (int(20 + 10 * (1 - u)), int(120 - 70 * u), int(160 - 70 * u))
                pygame.draw.line(self.ocean, c, (0, y), (W, y))
        s.blit(self.ocean, (0, 0))
        t = self.menu_t
        rays = pygame.Surface((W, FLOOR), pygame.SRCALPHA)      # sun rays from above
        for i in range(5):
            x = (i * 230 - cam * 0.1) % (W + 300) - 150 + math.sin(t * 0.01 + i) * 30
            pygame.draw.polygon(rays, (180, 240, 255, 22),
                                [(x, 0), (x + 70, 0), (x + 220, FLOOR), (x + 120, FLOOR)])
        s.blit(rays, (0, 0))
        # far rocks / kelp silhouettes
        for i in range(-1, W // 120 + 3):
            base = i * 120 - (cam * 0.35) % 120
            h = 60 + (int(cam * 0.35 // 120) + i) * 37 % 70
            for j in range(3):
                sw = math.sin(t * 0.03 + i + j) * 8
                x0 = base + j * 22
                pts = [(x0, FLOOR), (x0 + sw * 0.5, FLOOR - h * 0.5), (x0 + sw, FLOOR - h)]
                pygame.draw.lines(s, (20, 110, 90), False, pts, 5)
        # axolotls swimming about in the distance (faded, so they never look like you)
        span = W + 300
        haze = pygame.Surface((W, FLOOR), pygame.SRCALPHA)
        for i in range(6):
            speed = 0.5 + (i % 3) * 0.25
            d = -1 if i % 2 else 1
            x = (i * 197 + d * t * speed - cam * 0.25) % span - 150
            y = 90 + (i * 61) % 260 + math.sin(t * 0.03 + i) * 12
            colr = [(255, 150, 200), (255, 190, 220), (250, 220, 240), (190, 150, 255),
                    (255, 170, 160), (255, 150, 200)][i]
            draw_axolotl(haze, x, y, 0.8 + (i % 3) * 0.2, colr, (255, 90, 150), t + i * 20,
                         flip=i % 2 == 1)
        haze.fill((170, 190, 230, 255), special_flags=pygame.BLEND_RGBA_MIN)
        haze.set_alpha(120)
        s.blit(haze, (0, 0))
        # bubbles
        for i in range(26):
            x = (i * 83 - cam * 0.5) % W
            y = FLOOR - ((t * (0.6 + (i % 4) * 0.3) + i * 57) % (FLOOR + 40))
            x += math.sin((t + i * 30) * 0.05) * 6
            r = 2 + i % 4
            pygame.draw.circle(s, (200, 245, 255), (int(x), int(y)), r, 1)

    def text_images(self, text, f):
        """A text box's text (and its shadow) at size f (1 = normal), cached."""
        f = max(0.05, round(f, 2))
        key = (text, f)
        cache = self.__dict__.setdefault("_text_cache", {})
        if key not in cache:
            if len(cache) > 400:
                cache.clear()
            img = self.font.render(text, True, (255, 255, 255))
            sh = self.font.render(text, True, (0, 0, 0))
            if f != 1:
                size = (max(1, int(img.get_width() * f)), max(1, int(img.get_height() * f)))
                img = pygame.transform.smoothscale(img, size)
                sh = pygame.transform.smoothscale(sh, size)
            cache[key] = (img, sh)
        return cache[key]

    def obj_sprite(self, o, layer, acc, zoom):
        """An object drawn at normal detail, then shrunk / grown by `zoom` - a 3x3-block
        image with the object's cell in the middle.  Cached (zoom in 1/40 steps)."""
        zq = max(0.025, round(zoom * 40) / 40)
        tint = self.tints.get(o.group) if (o.group and self.state == "play") else None
        flag = ((o.col, o.row) in self.player.coins if o.kind == "coin" else
                (o.col, o.row) in self.player.used_orbs if o.kind in ORBS else False)
        key = (layer, o.kind, o.base_kind, o.flip, o.color, round(o.ang or 0), o.up, o.val,
               tint and (tuple(tint[0]), round(tint[1], 2)), flag, tuple(acc), zq)
        cache = self.__dict__.setdefault("_sprite_cache", {})
        img = cache.get(key)
        if img is None:
            if len(cache) > 3000:
                cache.clear()
            temp = pygame.Surface((3 * B, 3 * B), pygame.SRCALPHA)
            saved = self.screen, self.camy, len(self.hitbox_queue)
            self.screen, self._stamping = temp, True
            self.camy = B - (FLOOR - (o.row + 1) * B + o.oy)    # (its cell at (B, B))
            try:
                self.draw_obj(o, o.col * B + o.ox - B, acc, layer)
            finally:
                self.screen, self.camy = saved[0], saved[1]
                self._stamping = False
                del self.hitbox_queue[saved[2]:]
            size = max(1, int(3 * B * zq))
            img = temp if zq == 1 else pygame.transform.smoothscale(temp, (size, size))
            cache[key] = img
        return img

    def zoom_point(self, wx, wy, z, cam, camy):
        """Where world point (wx, wy) is on screen when zoomed out by z: the view
        shrinks around the player, who stays where they'd normally be."""
        p = self.player
        ay = (p.y + camy) * z + (H / 2) * (1 - z)     # (further out: closer to the middle)
        return (p.x - cam) + (wx - p.x) * z, ay + (wy - p.y) * z

    def zoom_rect(self, r, z, cam, camy):
        """A normal-view screen rect -> where it is when zoomed out by z."""
        x0, y0 = self.zoom_point(r.x + cam, r.y - camy, z, cam, camy)
        return pygame.Rect(int(x0), int(y0), max(1, int(r.w * z)), max(1, int(r.h * z)))

    def draw_zoomed_out(self, z, cam, camy, acc):
        """The level, zoomed out by camera triggers (z < 1): everything drawn smaller
        around the player.  Objects are drawn at normal detail once and shrunk."""
        s = self.screen
        lv = self.level
        p = self.player

        def pt(wx, wy):
            x, y = self.zoom_point(wx, wy, z, cam, camy)
            return int(x), int(y)

        # ceiling and ground
        ceil_y = pt(0, lv.ceil_y)[1]
        if ceil_y > 0:
            pygame.draw.rect(s, (8, 8, 20), (0, 0, W, ceil_y))
        pygame.draw.line(s, acc, (0, ceil_y), (W, ceil_y), max(1, int(3 * z)))
        floor_y = pt(0, FLOOR)[1]
        if floor_y < H:
            pygame.draw.rect(s, (30, 20, 6) if lv.theme == "vault" else (8, 8, 20),
                             (0, floor_y, W, H - floor_y))
            pygame.draw.line(s, acc, (0, floor_y), (W, floor_y), max(1, int(3 * z)))
        # what's on screen: columns and rows
        wx0 = p.x - (p.x - cam) / z
        wx1 = wx0 + W / z
        c0, c1 = int(wx0 // B) - 3, int(wx1 // B) + 3
        wy0 = p.y - ((p.y + camy) * z + (H / 2) * (1 - z)) / z
        r_hi = int((FLOOR - wy0) // B) + 3
        r_lo = int((FLOOR - (wy0 + H / z)) // B) - 3

        def on_screen(o):
            return wx0 - 3 * B < o.col * B + o.ox < wx1 + 3 * B

        def stamp(o, layer):
            if o.kind in ("grav", "speed") or o.kind in DUAL_PORTALS:
                self.draw_small_portal(o, z, pt)
                return
            img = self.obj_sprite(o, layer, acc, z * o.scale)
            if o.opts and o.opts.get("angle"):
                img = pygame.transform.rotate(img, o.opts["angle"])
            cx, cy = pt(o.col * B + o.ox + B / 2, FLOOR - (o.row + 1) * B + o.oy + B / 2)
            s.blit(img, img.get_rect(center=(cx, cy)))
            if self.show_hitboxes and layer == "main" and o.kind != "block":
                r = o.rect
                x0, y0 = pt(r.x, r.y)
                if o.kind in RAMPS:
                    pts = [pt(px, py) for px, py in ramp_points(o.kind, r.x, r.y, r.w, r.h)]
                    self.hitbox_queue.append(((255, 60, 60), "poly", pts))
                else:
                    self.hitbox_queue.append(((255, 60, 60), "rect", pygame.Rect(
                        x0, y0, max(1, int(r.w * z)), max(1, int(r.h * z)))))

        def layer_objs(cols, dyn, layer, front_texts=None):
            for c in range(c0, c1):
                for o in cols.get(c, ()):
                    if not o.hidden and (r_lo <= o.row <= r_hi or o.kind in ("grav", "speed")
                                         or o.kind in DUAL_PORTALS):
                        stamp(o, layer)
            for o in dyn:
                if not o.hidden and on_screen(o):
                    stamp(o, layer)
            if front_texts is not None:
                for t in lv.texts:
                    if not t.hidden and t.front == front_texts and \
                            wx0 - 8 * B < t.col * B + t.ox < wx1 + 8 * B:
                        self.draw_text_obj(t, cam, at=pt(t.col * B + t.ox + B / 2,
                                                         FLOOR - (t.row + 1) * B + t.oy + B / 2),
                                           zoom=z)

        layer_objs(lv.bg_cols, lv.bg_dyn, "bg")
        layer_objs(lv.cols, lv.dyn, "main", front_texts=False)
        # mode portals
        for mode, col in lv.sections[1:]:
            if not (wx0 - 3 * B < col * B < wx1 + 3 * B):
                continue
            key = "mode:%d" % col
            cx, cy = pt(col * B + lv.portal_dx.get(key, 0),
                        lv.portal_cy.get(key, (lv.ceil_y + FLOOR) / 2))
            look = lv.portal_look.get(key)
            colr = ((255, 225, 30) if look == "grav_up" else (60, 170, 255)) if look else \
                ACCENT[mode]
            r = pygame.Rect(0, 0, max(3, int(46 * z)), max(6, int(3 * B * z)))
            r.center = (cx, cy)
            pygame.draw.ellipse(s, BG.get(mode, (20, 18, 34)), r)
            pygame.draw.ellipse(s, colr, r, max(1, int(4 * z)))
            if not look and z >= 0.3:
                icon = self.portal_icon(mode)
                isz = max(4, int(icon.get_width() * z))
                s.blit(pygame.transform.smoothscale(icon, (isz, isz)),
                       pygame.transform.smoothscale(icon, (isz, isz)).get_rect(center=(cx, cy)))
        # finish line
        fx, _ = pt(lv.end_col * B, 0)
        if -40 < fx < W:
            cell = max(2, int(20 * z))
            y = ceil_y
            k = 0
            while y < floor_y:
                for j in range(2):
                    colr = (255, 255, 255) if (k + j) % 2 == 0 else (30, 30, 30)
                    pygame.draw.rect(s, colr, (fx + j * cell, y, cell, min(cell, floor_y - y)))
                y += cell
                k += 1
        # players
        for pl in [p] + ([self.twin] if self.twin else []):
            if len(pl.trail) >= 2:
                pts = [pt(tx, ty) for tx, ty in pl.trail]
                pygame.draw.lines(s, self.skin_for("wave")["b"], False, pts, max(1, int(4 * z)))
            if p.alive:
                spr = make_sprite(pl, self.skin_for(pl.mode))
                if pl.mode in FLIPPABLE and pl.g == -1:
                    spr = pygame.transform.flip(spr, False, True)
                spr = pygame.transform.rotozoom(spr, pl.angle(),
                                                z * pl.zoom() * (0.7 if pl.mini else 1))
                s.blit(spr, spr.get_rect(center=pt(pl.x, pl.y)))
                if self.show_hitboxes:
                    r = pl.rect()
                    x0, y0 = pt(r.x, r.y)
                    self.hitbox_queue.append(((0, 255, 0), "rect", pygame.Rect(
                        x0, y0, max(1, int(r.w * z)), max(1, int(r.h * z)))))
        layer_objs(lv.fg_cols, lv.fg_dyn, "fg", front_texts=True)
        for hb in self.hitbox_queue:
            self.draw_hitbox(hb)
        self.hitbox_queue = []
        for ptc in self.particles:
            x, y = pt(ptc[0], ptc[1])
            sz = ptc[7] if len(ptc) > 7 and ptc[7] else max(2, ptc[4] // 6)
            sz = max(1, int(sz * z))
            pygame.draw.rect(s, ptc[5], (x - sz // 2, y - sz // 2, sz, sz))

    def draw_small_portal(self, o, z, pt):
        """A gravity / speed / symmetry portal when zoomed out."""
        lv = self.level
        k = "dual" if o.kind in DUAL_PORTALS else o.kind
        key = "%s:%d" % (k, o.col)
        if o.kind == "speed":
            colr = SPEED_COLOR.get(o.val, (255, 255, 255))
        elif o.kind == "grav":
            colr = (255, 225, 30) if o.up else (60, 170, 255)
        else:
            colr = (255, 150, 60) if o.kind == "dual_on" else (90, 170, 255)
        cx, cy = pt(o.col * B + B / 2 + lv.portal_dx.get(key, 0),
                    lv.portal_cy.get(key, (lv.ceil_y + FLOOR) / 2))
        r = pygame.Rect(0, 0, max(3, int(40 * z)), max(6, int(3 * B * z)))
        r.center = (cx, cy)
        pygame.draw.ellipse(self.screen, (20, 18, 34), r)
        pygame.draw.ellipse(self.screen, colr, r, max(1, int(4 * z)))

    def draw_text_obj(self, t, cam, at=None, zoom=1.0):
        """A text box at its size (and grow / shrink scale).  at = (x, y) on screen of its
        middle when zoomed out (zoom < 1)."""
        s = self.screen
        if at is None:
            cx = t.col * B + t.ox - cam + B / 2
            cy = FLOOR - (t.row + 1) * B + t.oy + B / 2 + self.camy
        else:
            cx, cy = at
        jit = getattr(self, "jitter", None)
        if jit and t.group in jit:                      # a shake trigger on its group
            cx, cy = cx + jit[t.group][0], cy + jit[t.group][1]
        f = getattr(t, "size", 1.0) * getattr(t, "scale", 1.0) * zoom
        img, sh = self.text_images(t.text, f)
        x, y = int(cx - img.get_width() / 2), int(cy - img.get_height() / 2)
        off = max(1, int(2 * f))
        s.blit(sh, (x + off, y + off))
        s.blit(img, (x, y))

    def draw_light(self, px, py):
        """Darkness from light triggers, with a circle of light around the player."""
        light = self.level.light
        if not light.active():
            return
        dark = light.darkness()
        surf = pygame.Surface((W, H), pygame.SRCALPHA)
        if light.radius is not None:
            surf.fill((0, 0, 0, 250))
            rad = light.radius
            hole_a = int(220 * dark)        # lights off inside the circle too
            for i in range(6, -1, -1):      # soft edge
                a = int(hole_a + (250 - hole_a) * i / 7)
                pygame.draw.circle(surf, (0, 0, 0, a), (int(px), int(py)), int(rad + i * 5))
            pygame.draw.circle(surf, (0, 0, 0, hole_a), (int(px), int(py)), int(rad))
        else:
            surf.fill((0, 0, 0, int(225 * dark)))
            if dark > 0.5:                  # a faint glow so you can still see yourself
                for i, a in ((70, 160), (50, 110), (34, 60)):
                    pygame.draw.circle(surf, (0, 0, 0, int(a * dark)), (int(px), int(py)), i)
        self.screen.blit(surf, (0, 0))

    def draw_obj_at(self, kind, x, y, rgb):
        """Draw one object at screen (x, y) in a given colour (colour editor preview)."""
        old = self.palette
        self.palette = [rgb] * len(DEFAULT_PALETTE)
        o = Obj(kind, 0, 0, color=1)
        o.oy = y - (FLOOR - B) - self.camy             # row 0 normally sits on the floor
        try:
            self.draw_obj(o, -x, (255, 255, 255))
        finally:
            self.palette = old

    def draw_obj(self, o, cam, acc, layer="main"):
        s = self.screen
        sx = o.col * B + o.ox - cam
        sy = int(FLOOR - (o.row + 1) * B + o.oy + self.camy)
        jit = getattr(self, "jitter", None)
        if jit and o.group in jit:                      # a shake trigger on its group
            sx += jit[o.group][0]
            sy += int(jit[o.group][1])
        turn = (o.opts or {}).get("angle", 0) if o.opts else 0
        if ((getattr(o, "scale", 1.0) != 1.0 or turn) and not getattr(self, "_stamping", False)
                and o.kind not in ("grav", "speed") and o.kind not in DUAL_PORTALS):
            img = self.obj_sprite(o, layer, acc, o.scale)          # grown / shrunk / turned
            if turn:
                img = pygame.transform.rotate(img, turn)
            s.blit(img, img.get_rect(center=(int(sx + B / 2), int(sy + B / 2))))
            if self.show_hitboxes and layer == "main" and o.kind != "block":
                r = o.rect.move(-int(cam), int(self.camy))
                shape = ("poly", ramp_points(o.kind, r.x, r.y, r.w, r.h)) \
                    if o.kind in RAMPS else ("rect", r)
                if self.state == "play":
                    self.hitbox_queue.append(((255, 60, 60),) + shape)
                else:
                    self.draw_hitbox(((255, 60, 60),) + shape)
            return
        k = o.kind if not o.ang else o.base_kind      # (rotated: drawn turned, below)
        # an invisible object: pads / orbs with their flag, blocks / spikes / slopes with
        # INVISIBLE added to their colour
        ghost = (o.flip and k in PADS + ORBS) or (o.color >= INVISIBLE and k in COLORABLE)
        color = o.color % INVISIBLE                         # (the colour it keeps)
        if ghost and self.state != "editor":
            k = None          # never drawn while playing (hitboxes mode still shows it)
        tint = self.tints.get(o.group) if (o.group and self.state == "play") else None
        ang = o.ang

        def turned(pts):
            """Polygon points turned by the object's rotate-trigger angle."""
            if not ang:
                return pts
            if k in RAMPS:
                w, h = ramp_size(k)
                cx, cy = sx + w * B / 2, sy - (h - 1) * B + h * B / 2
            else:
                cx, cy = sx + B / 2, sy + B / 2
            a = math.radians(ang)
            ca, sa = math.cos(a), math.sin(a)
            return [(cx + (x - cx) * ca + (y - cy) * sa, cy - (x - cx) * sa + (y - cy) * ca)
                    for x, y in pts]

        def box():
            return [(sx, sy), (sx + B, sy), (sx + B, sy + B), (sx, sy + B)]

        if layer in ("bg", "fg"):     # decoration layers: soft, outline-free
            if layer == "fg":           # (foreground: its real colour, a little darker)
                fill = tuple(int(v * 0.8) for v in slot_color(self.palette, o.color, acc))
            else:
                fill = bg_fill(acc, o.color, self.palette)
            if tint:
                fill = mix(fill, tint[0], tint[1])
            if k == "block":
                if ang:
                    pygame.draw.polygon(s, fill, turned(box()))
                else:
                    pygame.draw.rect(s, fill, (int(sx), sy, B, B))
            elif k in SPIKES:
                pygame.draw.polygon(s, fill, turned(spike_points(k, sx, sy, o.flip)))
            elif k in RAMPS:
                w, h = ramp_size(k)
                pygame.draw.polygon(s, fill, turned(ramp_points(k, int(sx), sy - (h - 1) * B,
                                                                w * B, h * B)))
            return
        if color and k in COLORABLE:                   # an object with its own colour
            line = slot_color(self.palette, color, acc)
            fillc = tuple(int(v * 0.18) + 8 for v in line)
        else:
            line, fillc = acc, (12, 14, 32)
        if tint:
            line = mix(line, tint[0], tint[1])
            fillc = mix(fillc, tint[0], tint[1] * 0.6)
        if k == "block":
            if ang:
                pts = turned(box())
                pygame.draw.polygon(s, fillc, pts)
                pygame.draw.polygon(s, line, pts, 2)
            else:
                r = pygame.Rect(int(sx), sy, B, B)
                pygame.draw.rect(s, fillc, r)
                pygame.draw.rect(s, line, r, 2)
                pygame.draw.rect(s, tuple(v // 2 for v in line), r.inflate(-16, -16), 1)
        elif k in RAMPS:
            w, h = ramp_size(k)
            pts = turned(ramp_points(k, int(sx), sy - (h - 1) * B, w * B, h * B))
            pygame.draw.polygon(s, fillc, pts)
            pygame.draw.polygon(s, line, pts, 2)
        elif k == "coin":
            got = self.state == "play" and (o.col, o.row) in self.player.coins
            if not got:
                cx, cy = int(sx + B / 2), sy + B // 2
                wob = abs(math.cos(pygame.time.get_ticks() * 0.004))
                wd = max(4, int(26 * wob))
                pygame.draw.ellipse(s, (255, 205, 50), (cx - wd // 2, cy - 13, wd, 26))
                pygame.draw.ellipse(s, (255, 250, 200), (cx - wd // 2, cy - 13, wd, 26), 2)
                if wd > 10:
                    pygame.draw.ellipse(s, (200, 140, 20),
                                        (cx - wd // 4, cy - 7, max(2, wd // 2), 14), 2)
        elif k in SPIKES:
            pts = turned(spike_points(k, sx, sy, o.flip))
            colored = (color and line is not acc) or tint
            pygame.draw.polygon(s, fillc if colored else (6, 6, 14), pts)
            pygame.draw.polygon(s, line if colored else (255, 255, 255), pts, 2)
        elif k in PADS:
            colr = PAD_ORB_COLOR[k]
            top = pad_on_top(k)
            py = sy - 2 if top else sy + B - 12
            pygame.draw.ellipse(s, colr, (sx + 3, py, B - 6, 14))
            pygame.draw.ellipse(s, (255, 255, 255), (sx + 3, py, B - 6, 14), 2)
            mark_y = sy + 20 if top else sy + B - 20
            pad_mark(s, pad_base(k), int(sx + B / 2), mark_y)
            if k in CLICK_KINDS:                      # click pads: a pulsing "tap" ring
                ring = 6 + int(2 * math.sin(pygame.time.get_ticks() * 0.008))
                pygame.draw.circle(s, colr, (int(sx + B / 2), sy + (B - 10 if top else 10)),
                                   ring, 2)
        elif k in ORBS:
            cx, cy = int(sx + B / 2), sy + B // 2
            used = (o.col, o.row) in self.player.used_orbs and self.state == "play"
            pulse = 17 + int(2 * math.sin(pygame.time.get_ticks() * 0.01))
            col = PAD_ORB_COLOR[k]
            if used:
                col = tuple(v // 2 for v in col)
            white = (255, 255, 255) if not used else (140, 140, 140)
            pygame.draw.circle(s, col, (cx, cy), 11)
            pygame.draw.circle(s, white, (cx, cy), pulse, 2)
            orb_mark(s, k, cx, cy, white)
            if k in CLICK_KINDS and not used:         # click orbs: a turning dashed ring
                spin = pygame.time.get_ticks() * 0.003
                for a in range(8):
                    a0 = spin + a * math.pi / 4
                    pygame.draw.arc(s, col, (cx - 23, cy - 23, 46, 46), a0, a0 + 0.45, 2)
        elif k in DUAL_PORTALS:                       # symmetry / unsymmetry portal
            on = k == "dual_on"
            colr = (255, 150, 60) if on else (90, 170, 255)
            r, top, bottom = self.portal_rect("dual:%d" % o.col, sx + B / 2)
            self.draw_portal_frame(r, top, bottom, colr, (20, 18, 34))
            cy = r.centery
            for d in ((-1, 1) if on else (1, -1)):     # two arrows: apart / together
                pygame.draw.polygon(s, colr, [(r.centerx - 9, cy + d * 8),
                                              (r.centerx + 9, cy + d * 8),
                                              (r.centerx, cy + d * (8 + 12 * (1 if on else -1)))])
            self.draw_portal_label(r, "SYM" if on else "UNSYM", colr)
        elif k == "checkpoint":                       # (only seen in the editor)
            if self.state != "editor":
                return
            ok = self.editor is None or o.col in self.editor.data.portals
            colr = (255, 230, 90) if ok else (255, 80, 80)    # (red: not in a portal)
            px = int(sx + 12)
            pygame.draw.line(s, (230, 230, 240), (px, sy + 4), (px, sy + B - 2), 3)
            pygame.draw.polygon(s, colr, [(px + 2, sy + 4), (px + 22, sy + 11),
                                          (px + 2, sy + 18)])
        elif k in ("speed", "grav"):
            if k == "speed":
                colr = SPEED_COLOR.get(o.val, (255, 255, 255))
            else:
                colr = (255, 225, 30) if o.up else (60, 170, 255)
            r, top, bottom = self.portal_rect("%s:%d" % (k, o.col), sx + B / 2, w=40)
            self.draw_portal_frame(r, top, bottom, colr, (20, 18, 34))
            cx, cy = r.centerx, r.centery
            if k == "speed":
                n = max(1, SPEED_VALUES.index(o.val) if o.val in SPEED_VALUES else 1)
                step = max(5, min(8, 16 // n))         # more chevrons = faster
                for i in range(n):
                    x0 = cx - 3 - (n - 1) * step // 2 + i * step
                    pygame.draw.lines(s, colr, False, [(x0, cy - 9), (x0 + 6, cy),
                                                       (x0, cy + 9)], 3)
                self.draw_portal_label(r, "%gx" % o.val, colr, self.small)
            else:
                self.draw_grav_portal(r, top, bottom, o.up, frame=False)
        if ghost and self.state == "editor":
            w, h = ramp_size(k) if k in RAMPS else (1, 1)
            draw_dashed_rect(s, pygame.Rect(int(sx), sy - (h - 1) * B, w * B, h * B),
                             (255, 255, 255), 5, 4, 1)
        if self.show_hitboxes and k != "block" and layer == "main":
            r = o.rect.move(-int(cam), int(self.camy))
            if o.kind in RAMPS:                 # a slope: its real (triangle) hitbox
                shape = ("poly", ramp_points(o.kind, r.x, r.y, r.w, r.h))
            else:
                shape = ("rect", r)
            if self.state == "play":            # (drawn last, on top of every block)
                self.hitbox_queue.append(((255, 60, 60),) + shape)
            else:
                self.draw_hitbox(((255, 60, 60),) + shape)

    def draw_hitbox(self, hb):
        colr, kind, shape = hb
        if kind == "poly":
            pygame.draw.polygon(self.screen, colr, shape, 1)
        else:
            pygame.draw.rect(self.screen, colr, shape, 1)

    def draw_hud(self, acc):
        s = self.screen
        p = self.player
        total = self.level.end_col * B
        pct = self.progress_pct()

        # progress bar with section ticks
        pygame.draw.rect(s, (0, 0, 0), (0, 0, W, 8))
        pygame.draw.rect(s, acc, (0, 0, int(W * min(1.0, p.x / total)), 8))
        for mode, col in self.level.sections[1:]:
            pygame.draw.line(s, (255, 255, 255), (int(W * col * B / total), 0),
                             (int(W * col * B / total), 8), 2)

        info = "%s - %s   attempt %d   %d%%" % (self.level.name,
                                                 "MINI WAVE" if p.mini else p.mode.upper(),
                                                 self.attempt, pct)
        it = self.font.render(info, True, (255, 255, 255))
        s.blit(it, (12, 14))
        if self.level.coins:
            x = 12 + it.get_width() + 16
            for o in self.level.coins:
                got = (o.col, o.row) in p.coins
                pygame.draw.circle(s, (255, 205, 50) if got else (50, 50, 70), (x, 23), 7)
                pygame.draw.circle(s, (255, 250, 200) if got else (110, 110, 140), (x, 23), 7, 1)
                x += 18
        flags = ["PRACTICE" if self.practice else "NORMAL"]
        if self.playtest:
            flags.insert(0, "PLAYTEST")
        if self.noclip:
            flags.append("NOCLIP")
        if abs(p.speed_mult - 1.0) > 1e-6:
            flags.append("%gx" % p.speed_mult)
        t = self.font.render("  ".join(flags), True, acc)
        s.blit(t, (W - t.get_width() - 12, 14))
        counts = not self.practice and not self.playtest
        if self.assisted and counts:
            t3 = self.small.render("Practice / noclip / warping used - this attempt won't count",
                                   True, (255, 120, 120))
            s.blit(t3, (W - t3.get_width() - 12, 38))
        help_txt = ("SPACE/click: action   P: practice   H: hitboxes   R: restart   "
                    + ("1-9: warp   " if self.settings["warp"] else "")
                    + "TAB: settings   ESC: pause")
        if not self.paused:
            h = self.small.render(help_txt, True, (150, 150, 180))
            s.blit(h, (W // 2 - h.get_width() // 2, H - 30))

        if self.finished:
            veil = pygame.Surface((W, H), pygame.SRCALPHA)
            veil.fill((0, 0, 0, 130))
            s.blit(veil, (0, 0))
            head = "LEVEL COMPLETE!" if not self.practice else "PRACTICE COMPLETE"
            t = self.big.render(head, True, (255, 255, 255))
            s.blit(t, (W // 2 - t.get_width() // 2, H // 2 - 60))
            msg = "Attempts: %d" % self.attempt
            if self.practice and not self.playtest:
                msg += "     (P for normal mode)"
            t2 = self.font.render(msg, True, acc)
            s.blit(t2, (W // 2 - t2.get_width() // 2, H // 2 + 20))
            if getattr(self, "new_unlocks", None) and not self.practice:
                m, sk = self.new_unlocks[0]
                spr = make_sprite(type("P", (), {"mode": m, "anim": self.menu_t,
                                                 "on_ground": True})(), sk)
                spr = pygame.transform.rotozoom(spr, 0, 1.2)       # (under the buttons)
                s.blit(spr, spr.get_rect(center=(W // 2, H // 2 + 148)))
                t5 = self.font.render("NEW SKIN UNLOCKED: %s %s - equip it in SKINS" % (
                    sk["name"], m.upper()), True, (255, 150, 220))
                s.blit(t5, (W // 2 - t5.get_width() // 2, H // 2 + 190))
            if self.run_tainted_msg():
                t4 = self.font.render("Practice mode, noclip or warping was used - this run "
                                      "doesn't count", True, (255, 120, 120))
                s.blit(t4, (W // 2 - t4.get_width() // 2, H // 2 + 48))
            mx, my = pygame.mouse.get_pos()
            for key, label, colr in (("replay", "REPLAY (R)", (90, 230, 120)),
                                     ("back", ("EDITOR" if self.playtest else "LEVEL SELECT")
                                      + " (ENTER)", (200, 205, 230))):
                r = self.finish_buttons()[key]
                hov = r.collidepoint((mx, my))
                pygame.draw.rect(s, (34, 40, 80) if hov else (16, 19, 42), r, border_radius=10)
                pygame.draw.rect(s, colr, r, 3 if hov else 2, border_radius=10)
                bt = self.font.render(label, True, colr)
                s.blit(bt, (r.centerx - bt.get_width() // 2, r.centery - bt.get_height() // 2))

    # ---- main loop -----------------------------------------------------------------------
    def frame(self):
        for e in pygame.event.get():
            self.handle_event(e)
        self.update()
        self.draw()

    def run(self):
        while True:
            self.frame()
            self.clock.tick(FPS)


if __name__ == "__main__":
    Game().run()
