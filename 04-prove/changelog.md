# Story and world changelog

*The story side of The Grey Plague only: the map, the story canon, characters and their dialogue. Every entry comes from the game's Git history (private repository `RPG-Minecraft`) or the shared project journal; the commit is given for each. Game systems (classes, coins, server, Lumina's code) are left out.*

## 2026-11-30
**Improved**
- The two faction camps stand closer together on a cleared meadow, so both sides fit in one view, and the Merciful stand on the higher ground east of it instead of half inside it (`21fa946`, `3fdfc5f`).

## 2026-11-29
**Added**
- The Reveal and the ending: the Mire, Mother Sallow's ledger, the vault and the ashes, the truce, Vane Manor, the cellars, the watchtower, the Queen's audience and the Vane Estate (`2eec3c1`).
- Brindle reacts at each stage: Bram, Nell and Marigold have new lines for the ledger, the truce, Osric's death, Nell's return and the estate (`2eec3c1`).
- Story test shortcuts for jumping to each step (`rpg:dev/menu`) (`2eec3c1`).

## 2026-11-23
**Added**
- Act I faction work in the field: Sergeant Ashby's three Purifier jobs and Brother Tam's ward at Riverhouse (`9026b1e`).
- Hedra and Osric give Act I orders in person at their Crossroads halls (`21e1d82`).
- Magister Quill's lost notebook is a real book on the archive desk (`cb260c6`).

**Fixed**
- Marigold's night line now matches the night: dawn only comes once every wave is down (`73a6536`).

## 2026-11-22
**Added**
- Lauren's eight class trainers in Highcrest and Gate Captain Jory Flint, each with Lauren's lines and one task (`455f1df`).

## 2026-11-19
**Added**
- Brindle after dawn with Lauren's lines from her Nov 11 handoff: Odo chained in the Purifier camp at dawn; Tobin, Odo and Nell come and go with the players who still need them (`17c7570`).

## 2026-11-09
**Improved**
- Every story character now says something different depending on where each player is in the story, from one dialogue generator and a readable script, `docs/dialogue.md` (`065b6c1`).

## 2026-10-25
**Added**
- Herald Tobin, a new-player welcome and quest book, and a test reset; story characters place themselves in the world (`7bb42e2`, `1eac3bc`).

**Fixed** (from Lauren's first playthrough as a new player, journal entry Oct 25)
- Tobin's dialogue didn't complete his quest: the game log showed the command failing when the character ran it. Characters now give the player a tag, and the quest checks for that tag.
- The spawn point was outside Brindle; it moved to the Brindle sign.
- Nothing told a new player to open the quest book; a welcome message and a "To do" line were added.
- Character dialogue flooded chat with admin messages; turned off.

## 2026-10-19
**Added**
- Falcon's Rock by Studio-Winthor chosen as the base map; the world design doc places the Mire in the far-west swamp (`42944d5`, `1f3f944`, `1b555ec`).
- The map's German signs translated into our story's place names, recorded in the world doc (`b506d86`).

## Known issues
- Queen Elsabet and Tobin stand at a temporary spot for the Queen's audience until the throne room position is chosen.
- The shared Vane Estate has one manor for every finisher; a room per hero is suggested, not built.
- Some in-game lines are reworded from Lauren's script to fit play. `docs/dialogue.md` is the record of what the game actually says.
