# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Running the game

Open `game.html` directly in a browser — no build step, no server needed.

## Architecture

The entire game lives in a single file: **`game.html`**. All logic, rendering, and audio are embedded JavaScript (~600 lines). The `sprites/` directory holds PNG assets loaded at startup.

### Key constants

- Grid: 12 columns × 10 rows of 64px tiles (`TILE=64`, `COLS=12`, `ROWS=10`)
- Tile types: `0`=floor, `1`=wall, `2`=door, `3`=pit

### Room system

Three rooms defined as 2D arrays in `ROOM_LAYOUTS`. Per-room mutable state is in `roomStates` (reset by `makeRoomStates()`). Each room object holds its own enemies, flags, and objects — never shared across rooms.

| Room | Name | Key mechanics |
|------|------|--------------|
| 0 | Salle 1 | Kill slime → `doorOpen` flag → bottom door opens |
| 1 | Salle 2 | Kill 3 slimes + have key → bottom door opens (win) |
| 2 | Salle 3 | Kill boss → left door opens; push blocks together → chest spawns → get key |

### State

- `state` — global (room index, player, key, fireballs, game flags)
- `roomStates[i]` — per-room (enemies, boss, puzzle flags, blocks)
- `restart()` resets both via `makeRoomStates()` and `Object.assign`

### Rendering pipeline (inside `draw()`)

1. Tiles (floor, walls, doors, pits)
2. Room-specific objects (blocks, chest, boss, fairy) — drawn per `state.room`
3. Enemies from `roomStates[state.room].enemies`
4. Fireballs
5. Player (with fall animation)
6. HUD overlays (HP bar, room name, boss bar, messages, game over / win screens)

### Enemy vs Boss distinction

Regular enemies live in `roomStates[room].enemies[]` and are processed by the generic AI loop. The **boss** (Room 2 only) is stored separately as `roomStates[2].boss` and handled with its own chase AI and fireball collision — it is not part of the `enemies` array.

### Door unlock conditions (enforced in `canWalk()`)

- Room 0 bottom door: `roomStates[0].doorOpen`
- Room 1 bottom door: all Room 1 enemies dead **and** `state.hasKey`
- Room 2 left door: `roomStates[2].bossDefeated`

### Adding a new room

1. Add a layout to `ROOM_LAYOUTS`
2. Add a state object in `makeRoomStates()`
3. Add transition triggers in the `update()` room-switch block
4. Add draw logic in `draw()` guarded by `state.room === N`

### Sprite loading

`IMG_NAMES` lists every sprite key. `images[name]` holds the loaded `Image` object. Add a new name to `IMG_NAMES` to load a new sprite — it will be available as `images['name']` after `loadImages()` resolves.

### Audio

All sounds are procedurally generated via Web Audio API in `playSound(type)`. No audio files. To add a sound, add a new `else if (type === 'mySound')` branch.
