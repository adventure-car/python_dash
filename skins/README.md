# Player-made skins

Each `.json` file here is one skin. The game downloads this folder when it starts,
and every skin shows up in the SKINS menu with its creator's name on it.

Skins normally get here by being approved on the server's review page: a player
draws one in the game (SKINS → CREATE), presses SUBMIT, and AXO or AugmentedMagic
approve it. The server saves it here with `creator` set to the player's account name.

## A skin file

```json
{
  "name": "Snowman",
  "mode": "cube",
  "creator": "AXO",
  "unlock": null,
  "colors": ["classic", "ocean"],
  "pixels": ["......OOOO......", "... 16 rows of 16 characters ..."]
}
```

- `mode`: cube, ship, ball, ufo, wave, robot, spider or swing. Robot and spider
  keep the game's legs and swing keeps its propeller; the picture is the body.
- `colors`: the colour options players pick from: classic, inferno, ocean, royal,
  bubblegum, mono, red, orange, yellow, blue, toxic.
- `pixels`: `.` empty, `P` / `S` the colour option's primary / secondary colour,
  `O` outline, and fixed colours `W` white, `K` black, `R` red, `Y` yellow,
  `B` blue, `G` grey, `N` brown, `E` green.
- `unlock`: `null` (free), a level name (beat it), or any unlock the built-in
  skins use, like `COINS_MAIN:20` or `BEATN:10`.  Online levels: `online:aquatic-blast`
  (beat that level from the Online tab - its file name or level name) or `ONLINE:3`
  (beat any 3 online levels that aren't yours).  `EVENT` makes it event-only: nothing
  else unlocks it, only being a reward in an event (`events.json`, planned on the
  server's review page).
- `unlocks` (optional): a different unlock for single colours, by colour name.
  Colours listed here use their own unlock (`null` = free); the others use `unlock`:
  `"unlock": "BEATN:5", "unlocks": {"royal": "COINS_MAIN:30", "mono": "EVENT"}`

## _skins.json (optional)

Changes a skin without editing its file:

```json
{
  "snowman.json": {"hidden": true},
  "robot-cat.json": {"unlock": "Sky High", "creator": "Kai"},
  "snowman.json": {"unlocks": {"royal": "BEATN:10", "mono": "EVENT"}}
}
```
