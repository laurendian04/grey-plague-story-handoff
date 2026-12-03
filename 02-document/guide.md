# Getting started as a Grey Plague story writer

**For:** a teammate joining to write, test and fix story content in The Grey Plague: what a character says, when they say it, and where they stand.
**By:** Lauren, story and world lead. Screenshots are from Lauren's own playtest recording with an outside player (Dec 2026).
**Time:** about 30 minutes for the workflow below.

You'll learn the one workflow every story change uses: **find a line in the game, change it in the script, rebuild, and check it in the game.** The example changes what Herald Tobin says the morning after the plague hits.

---

## Before you start

You need:

1. **The game installed and able to join our server.** Follow the [Installation and Setup Guide](https://jwebster019.github.io/rpg-minecraft-skins/) (CurseForge, the modpack, three small client mods, then join).
2. **Access to the game's private GitHub repository.** Ask Jack to add you. Everything below happens in its `datapacks/` folder.
3. **Python 3** and any text editor. You don't need to know Python: you only edit text between quote marks.
4. **The story canon.** Read [the story overview](../01-visualize/overview.html) first, then Lauren's story handoff of Nov 11, 2026: 41 numbered decisions, D1 to D41. If a change goes against one of them, talk to Lauren first.

**Expected result:** you can join the server, and you can open the repository folder `datapacks/generators/dialogue/` on your computer.

---

## How dialogue works (the one idea to understand)

Every story character says something different depending on **where the player is in the story**. Each character has a list of pages and a **ladder of rules**. When a player right-clicks the character, the game reads the ladder top to bottom and opens the first page whose rule fits that player. So two players talking to the same character at the same moment can see different lines.

![Herald Tobin standing by Brindle's bridge, next to Lauren](screenshots/tobin-at-bridge.png)
*Herald Tobin by Brindle's bridge. What he says depends on how far each player has got.*

---

## The workflow: change what Tobin says after dawn

### Step 1. Find the line in the game

1. Play to the morning after "The Night It Hits", or skip there with story tags (see Step 6).
2. Right-click Herald Tobin by the bridge.

**Expected result:** Tobin greets you by your own name and offers two buttons.

![Tobin's dialogue: "We're still breathing," with the player's name, and the buttons "Which side should I choose?" and "Safe travels, Tobin."](screenshots/dialogue-tobin-choice.png)
*Tobin's "after the night" page. The game puts the player's name where the script says `@initiator`; here it greeted our playtester.*

Note the page's first words, "We're still breathing". You'll search for them next.

### Step 2. Find the line in the script

1. Open `docs/dialogue.md` in the repository. It's the readable script of everything every character says, with the rule ladders, and it's written by the build in Step 4, so it always matches the game.
2. Search for "We're still breathing". It's under Herald Tobin, page `dawn`.
3. The script lives in one of six files in `datapacks/generators/dialogue/`:

| File | Who |
|---|---|
| `lines_brindle.py` | Tobin, Bram, Nell, Odo, Marigold (the prologue) |
| `lines_camp.py` | The two faction camps in the meadow |
| `lines_highcrest.py` | The eight class trainers and Gate Captain Jory Flint |
| `lines_crossroads.py` | Hedra and Osric at their Crossroads halls |
| `lines_field.py` | Ashby and Tam in the field |
| `lines_reveal.py` | The Reveal, the truce, the manor and the ending |

Open `lines_brindle.py` and find `def tobin():`, then the page that starts `n.page('dawn', 'After the night',`.

**Expected result:** you see the same words as in the game, inside quote marks, followed by the two buttons.

### Step 3. Change the words

Edit only the text inside the quote marks. Keep three things exactly as they are:

- **`@initiator`**, which becomes the player's name.
- **The page name** (`'dawn'`) and **the buttons** (`B('Which side should I choose?', 'which')`). The ladder and the buttons point at page names.
- **Matching quote marks.** A line in double quotes can contain an apostrophe ("We're"). If you need a double quote inside, write `\"`.

**Expected result:** your new line, still inside its quote marks, with nothing else changed. Your editor's diff should show one changed line.

### Step 4. Rebuild the dialogue

From the top folder of the repository, run:

```
python3 datapacks/generators/dialogue/build.py
```

**Expected result:** it finishes with no error. It rewrites the character files in `datapacks/rpg_story/data/rpg/function/` and the readable script `docs/dialogue.md`. Search `docs/dialogue.md` again and you'll find your new line.

Never edit the files in `rpg_story/data/` by hand. Each starts with a note saying it was generated, and your change would be lost at the next build.

### Step 5. Make sure the world replaces the old character

A character already standing in the world keeps their old lines. Each story character carries a **version tag** (Brindle's are on `rpg_skin_v6`), and the world removes any copy without the current tag. If your change should reach characters who are already placed, bump the tag as described in `datapacks/README.md` under "Updating them in a world that already has them". If you're unsure, ask Jack: he handles this at deploy.

### Step 6. Put it on the server and check it in the game

1. Commit your change on a branch and open a pull request. Jack copies the story datapack to the server and runs `/reload` (the server keeps a backup first).
2. Get to the right point in the story. Play there, or skip ahead with story tags. Tobin's ladder picks his `dawn` page for a player who has met him, has seen dawn, and hasn't sworn to a side, so an operator can run `/tag @s add rpg_met_tobin` and `/tag @s add rpg_dawn` on a test character that hasn't chosen a faction. For later scenes, `/function rpg:dev/menu` lists jumps to each step of the Reveal and ending.
3. Right-click Tobin again.

**Expected result:** Tobin opens the same page with your new words, and the buttons still work.

---

## Check your change fits the whole story

A line can be right on its own and wrong in the story. Before you call it done:

1. **Read the quest book around it.** The quest pages tell the same story in prose, so your line shouldn't contradict them.

![Quest book page "Two Banners at Dawn": the factions arrive, the Purifiers chain Odo, the Merciful take Nell](screenshots/quest-two-banners-at-dawn.png)
*The quest book's "Two Banners at Dawn": the same moment Tobin's line comes from.*

2. **Check both factions.** Purifier and Merciful players see different pages later on. Walk past both camps in the meadow.

![The two faction camps in the meadow across Brindle's bridge: Purifiers in orange, Merciful in white](screenshots/faction-camps-meadow.png)
*The faction camps in the meadow. Every choice line has a Purifier and a Merciful version.*

3. **Check another character's page if your change affects them.** Every character's page works the same way: a portrait, the line, and buttons.

![High Healer Osric Vane's dialogue page: "Not always. Not yet." with a Goodbye button](screenshots/dialogue-osric.png)
*An Osric Vane page. Short lines that hint at the secret work best before the Reveal.*

4. **Ask Lumina.** Lumina, the AI companion in each player's journal (press G), answers from the story's facts. If you change a story fact, tell Jack, because Lumina's story notes may need the same change.

![Lumina's journal answering "Who are the Purifiers?" with the story's description of Hedra's faction](screenshots/lumina-factions.png)
*Lumina explaining the Purifiers to our playtester. Her answer has to match the story you write.*

5. **Add a dated line to the story changelog** saying what changed and why.

---

## Also common: fix where a character stands

Playtests often find a character in an awkward spot: half inside a hill, hidden behind grass, or off the path players walk. On Nov 30 the Merciful camp stood half inside the ground on its side of the meadow; it was moved one block up and the tall grass around both camps was cleared.

1. **Find the right spot in game.** Stand exactly where the character should be, facing the way they should face, and press F3. Note your block position (x, y, z) and the direction you face.
2. **Find where their spot is set.**
   - Act I and later characters (trainers, Crossroads halls, the field, the Reveal): the `SPOTS` list at the top of their `lines_*.py` file. Each entry is `(x, y, z, facing, note)`.
   - Tobin, Odo and Nell in Brindle: `rpg:brindle/presence`, a hand-written function in `datapacks/rpg_story/data/rpg/function/brindle/presence.mcfunction`.
   - Bram and Marigold: placed once per world. To move them, an operator stands on the new spot and runs `/function rpg:brindle/bram` (or `marigold`).
3. **Change the numbers, rebuild, and bump the version tag** (Steps 4 and 5 above), so the old copy in the world is replaced.
4. **Walk the path a new player takes** to that character and check: can they see the character from the road, reach them without climbing, and right-click them without hitting a block?

**Expected result:** the character stands on the new spot after the server reloads, facing the right way, with nothing in the way.

---

## Troubleshooting

| What you see | Why | What to do |
|---|---|---|
| The character still says the old line | The old copy is still standing, or the server hasn't reloaded | Bump the version tag (Step 5), and ask Jack to run `/reload` |
| A different page opens than you expected | The ladder is read top to bottom and the first match wins | In `docs/dialogue.md`, find the character's ladder and check which rule fits your player first |
| `build.py` stops with a `SyntaxError` | A quote mark inside the line ends it early | Write `\"` for a double quote inside double quotes, then run it again |
| The page shows `@initiator` as text | The tag was misspelled | It must be exactly `@initiator` |
| After `/reload`, the character doesn't respond at all | A function failed to load | Ask Jack to check the server log for the function's name |
| Odo isn't chained in the Purifier camp | His burning plays once per player. Your character already has `rpg_saw_odo` | Run `/tag @s remove rpg_saw_odo` (keep `rpg_dawn`, no faction) and walk up to the camp in daytime. Our Dec 3 test hit exactly this |
| Your line contradicts a later scene | Story facts are spread across characters and quests | Search `docs/dialogue.md` and the quest book for the names or facts you changed |

## FAQ

**Can I change Lauren's exact words?** Yes. Her script is the canon for what happens in the story, and her lines are a guide that can be reworded to fit play. Don't change a numbered decision without talking to her.

**Can I add a brand-new character?** Yes, but it's more than a line change: they need a look in `base/`, a spot in the world, and a version tag. Start by copying the closest existing character in the same `lines_*.py` file, and ask Jack to place them.

**Where is the map of places?** The story overview lists each story place and its Falcon's Rock town, and `world-design/storyline.md` has coordinates for the main ones.
