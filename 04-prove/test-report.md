# Test report: the story writer's workflows

> **Status: run on Dec 3, 2026.** Claude ran every step itself in the Claude desktop app, using computer use to drive the real game client on Lauren's PC. It was connected to the live server. 2 of 3 checks in Workflow 2 passed on the first run. The one failure was a mistake in the test, not the game: details below. Everything else passed. The agent's own unedited notes are in [agent-results-raw.md](evidence/agent-results-raw.md). The screenshots below are its captures, shrunk to half size.

## Environment
- Client: CurseForge "RPG Template" instance, Minecraft Java 1.21.1, NeoForge 21.1.259 (37 mods)
- Server: the team's server laptop over the playit tunnel, story datapack from the game's `claude/project-thread-m1fo4t` branch (dialogue as of commit `3fdfc5f`, Nov 30)
- Test character: laurendian1, an operator. At the start: met Tobin and Bram, saw dawn, no faction
- Date and time: Dec 3, 2026, 2:32 to 3:02 PM Central
- Run by: Claude (desktop app, computer use). Lauren watched and approved each change to her account

---

## Workflow 1: a character's line follows the player's place in the story

**Why it matters:** this is the guide's core idea. A writer needs to know which page a player will see before changing it.

| # | Step | Expected | Actual | Pass/Fail | Evidence |
|---|---|---|---|---|---|
| 1 | Give the test character "met Tobin, saw dawn, no faction" | Tags set | The character already had `rpg_met_tobin` and `rpg_dawn` and no faction tag (`/tag @s list`) | Pass | none |
| 2 | Talk to Herald Tobin by Brindle's bridge | His `dawn` page: "We're still breathing, <name>..." with two buttons | "We're still breathing, laurendian1. That's more than some can say..." with "Which side should I choose?" and "Safe travels, Tobin." | Pass | [L1-2](evidence/L1-2-tobin-dawn.jpg) |
| 3 | Click "Which side should I choose?" | His `which` page | "Me? I'm the Crown's herald. I announce sides, I don't pick them. Listen to both. Then listen to your gut." | Pass | [L1-3](evidence/L1-3-tobin-which.jpg) |
| 4 | Compare with `docs/dialogue.md` | Word for word | Both pages match word for word | Pass | above |

![Tobin's dawn page in game](evidence/L1-2-tobin-dawn.jpg)

## Workflow 2: the dawn scene and the faction camps appear for the right player

**Why it matters:** the camps and Odo's burning only appear while an online player still needs them. A writer changing these scenes has to know how to bring them up.

| # | Step | Expected | Actual | Pass/Fail | Evidence |
|---|---|---|---|---|---|
| 1 | Same character, daytime: go to the meadow across Brindle's bridge | Both camps with their leaders, sergeants and soldiers | All 8 present: Hedra, Ashby, 2 Purifier soldiers; Osric, Tam, 2 acolytes | Pass | [L2-1](evidence/L2-1-camps.jpg), [with names](evidence/L2-1-camps-labels.jpg) |
| 2 | Look at the Purifier camp | Odo stands chained by the Purifiers | **Odo was not there.** No Odo anywhere within 400 blocks | **Fail** | [L2-2](evidence/L2-2-odo.jpg) |
| 3 | Talk to Marshal Hedra and High Healer Osric | Each opens their own side's page | Hedra: "You held Marigold's door through the night, laurendian1. Good. Most run." Osric: "Ah. You're the one who stood at the old woman's door. Brave. You look tired, laurendian1." Each has a "swear" button for their own side. No choice was made | Pass | [Hedra](evidence/L2-3-hedra.jpg), [Osric](evidence/L2-3-osric.jpg) |

**Why step 2 failed.** The test itself was wrong. The agent's notes show the character already had the tag `rpg_saw_odo`. The game's scene (`rpg:brindle/odo_chained`) shows Odo chained and burning **once per player**, the first time they reach the camp after dawn. After that the tag keeps him gone, because in the story he burns. So the game behaved as written, and the test expected a scene this character had already seen. This was diagnosed from the game files after the run. It has not been re-run. The fix for a re-run is to start with `/tag @s remove rpg_saw_odo`. I added that to the guide's troubleshooting table, since the next writer will hit the same thing.

---

## Comparison: the same character, two story states

There is no code change to show here, so, as the handout allows, this compares **two configurations** under the same conditions. The same test character talked to Bram Cotter in Brindle (he always stays there), from the same spot (82.5, 66, -587) in daytime. Only one story tag differs.

| | A: after dawn, no faction | B: after dawn, sworn to the Purifiers |
|---|---|---|
| Setup | Tags `rpg_met_bram`, `rpg_dawn` | Same, plus `faction_purifier` |
| Expected | Bram's `dawn` page: "You held. Good. That's good. They took my Nell..." with three replies | Bram's `act1_p` page: "You went with the chains. I don't blame you..." |
| Actual | "laurendian1. You held. Good. That's good. They took my Nell. The healer in white knelt in the mud and promised me she'd come home whole..." Replies: "Where did they take her?", "She's in good hands.", "I'm sorry, Bram." | "You went with the chains. I don't blame you, not after what I saw at Marigold's door. But if you ever see that wagon on the road, you keep your chains away from it." Reply: "Goodbye." |
| Evidence | ![Bram's dawn page](evidence/L3-A-bram-dawn.jpg) | ![Bram's Purifier page](evidence/L3-B-bram-purifier.jpg) |
| Result | Pass | Pass |

Afterwards the agent ran `/tag @s remove faction_purifier`. **What it shows:** one tag changes what the same character says. That's the rule ladder in `docs/dialogue.md` at work.

**Earlier fix, for context (not re-tested):** on Oct 25, 2026, in Lauren's first playthrough as a new player, Tobin's dialogue didn't complete his quest. The game log showed `Incorrect argument for command` when the character ran it. The fix made characters give the player a tag that the quest checks for (commits `7bb42e2`, `1eac3bc`; journal entry Oct 25). The same Dec 3 session confirmed it still works: right after "I've come to answer the Queen's call.", the toast "Quest completed! Answer the Summons" appeared (Jack's test J1, same run).

## Remaining failures and limits
- **Odo's scene was not re-run** with `rpg_saw_odo` removed, so the chained-Odo view itself has no Dec 3 evidence. Lauren's Dec 3 playtest recording with an outside player shows the factions arriving at dawn.
- **Computer-use clicks turned the camera.** To talk to characters, the agent bound "use" to the H key, faced each character with `/tp`, and pressed H. Afterwards it set the key back to the right mouse button. Two early misses (the quest book opened, then a click hit the ground) aren't counted as results.
- **One character, one machine.** All tests used Lauren's account on her PC. The Merciful side of the comparison (`act1_m`) wasn't checked.
- **Found along the way (not story bugs):** the G key is bound to three things in this client (the journal, Curios and a JourneyMap toggle). The journal's history survives `rpg:dev/reset_me`. A player who hasn't sworn can't leave Brindle, so test order matters.
