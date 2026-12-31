# Main levels

Level files in this folder are **main levels**: every copy of Python Dash downloads
them and lists them on the Levels tab next to the built-in ones.

Only **AXO** and **AugmentedMagic** may change this folder (see
`.github/CODEOWNERS` and `.github/workflows/protect-main-levels.yml`).

## Adding a level

* Easiest: approve an upload on the review page of `python_dash_server.py` with
  **Approve as main level** - the server puts it here with its difficulty.
* By hand: add the level's `.json` here and give it a difficulty, either with a
  `"difficulty"` field in the file (`TEST`, `EASY`, `NORMAL`, `HARD`, `INSANE` or
  `DEMON`) or in `_main_levels.json`. A demon can also say what kind of demon it is:
  `easy-demon`, `normal-demon`, `hard-demon` or `insane-demon` (shown as "HARD DEMON"
  and so on; plain `demon` works too):

```json
{
  "my-level.json": {"name": "My Level", "difficulty": "HARD"}
}
```

`_main_levels.json` wins over the field in the file, and its `name` (optional)
renames the level in the game.

## Coin-locked levels (like Golden Vault)

Add `"coins_needed"` to a level in `_main_levels.json` and it stays **LOCKED** in the
game until the player has collected that many coins in main levels (the built-in
levels plus this folder):

```json
{
  "my-coin-demon.json": {"name": "My Coin Demon", "difficulty": "DEMON", "coins_needed": 30}
}
```

Any difficulty works. Leave `coins_needed` out (or set it to 0) for no lock.

## Event levels

Add `"event": "<event id>"` to a level in `_main_levels.json` and it stays hidden
until that event (in `events.json`) starts. After that it's a normal main level;
beating it while the event runs counts toward the event's rewards.

If the event is set to "Levels only open during the event" (`"only_during": true` in
`events.json`, a tick box on the review page), its main and online levels are hidden
again once it ends - they can only be played while it's on.

```json
{
  "snowy-start.json": {"name": "Snowy Start", "difficulty": "EASY", "event": "holiday-2026"}
}
```
