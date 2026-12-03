# Grey Plague: agent-run in-game test results

> These are the testing agent's own notes, unedited except that the machine names and the server address are removed. The same session also ran teammate Jack's two tests (J1, J2) for his separate package. Their screenshots are in his package, not here. Lauren's tests are L1, L2 and L3.

Part 4 (agent-operated test workflows), "Make AI Outputs Useful".
Claude (desktop app, computer use) ran the real Minecraft client and recorded what happened. Failures are written down as they first happened. Retries are listed separately.

## Environment

| | |
|---|---|
| Machine | Lauren's PC. The prompt was written for Jack's desktop. Lauren chose to run all four tests here, on her account. |
| Launcher | CurseForge, instance "RPG Template" |
| Minecraft | 1.21.1 |
| NeoForge | 21.1.259 (37 mods, shown on the title screen) |
| Server | The team's server, through its tunnel address (left out here) |
| Account | laurendian1 (operator) |
| Date / time | 2026-12-03, joined about 14:31 Central (CST). Tests ran 14:32 to 15:02. |
| Resource packs | Server pack plus RupeePack, so Lightman's coins show as rupees: Green Rupee = copper, Blue = 10 Green, Red = 10 Blue |

### Test order (changed from the prompt)
The prompt says J2 first, then J1. This account started in the dawn state (`rpg_dawn`, met Tobin and Bram, no faction), and the server blocks leaving Brindle until the player has sworn to a faction ("You can't leave Brindle until you've sworn to a faction."). So the tests ran in this order:
1. L1, L2 and L3-A (they need the current state).
2. L3-B, which adds `faction_purifier`.
3. J2, while `faction_purifier` was still set, because that tag lifts the travel lock.
4. Removed `faction_purifier` (L3's cleanup step).
5. J1 last, because its reset wipes the inventory. Lauren approved the reset in chat.

### How NPCs were clicked
Every mouse click sent by the computer-use tool turned the in-game camera to the ground, so a mouse right-click never reached the NPC. For the test run, **Use Item/Place Block was bound to H**. I faced each NPC with `/tp` (fixed position and angles) and pressed H. Afterwards the binding was **reset to Right Button**. This is a limit of the test harness, not a game bug. The first try at Tobin opened the quest book I was holding, and the next two clicks hit the ground. None of these opened a dialogue, so they are not counted as test results.

---

## J2: waystone travel charges coins

| # | Expected | Actual | Result | Screenshot |
|---|---|---|---|---|
| 1 | V shows the wallet balance | Chat: "No wallet equipped to your wallet slot. Cannot open wallet." The account had no wallet. Its coins were loose in the inventory: 70 Green, 27 Blue, 1 Red (= 440 copper). XP level 11. | **FAIL** (no wallet) | `jack/J2-1-wallet-before.png`, `jack/J2-1b-inventory-before.png` |
| 2 | Travel between two found waystones at least ~200 blocks apart succeeds | Stood at **Old Mott** (-900, 65, 789) and picked **Brindle** (1717 m). Refused: "You need 3 [Blue] 9 [Green] to travel there." (= 39 copper) while carrying 440 copper in the inventory. Inventory coins are not counted. | **FAIL** | `jack/J2-2-travel-refused-with-coins.png` |
| 2 (retry) | (same) | Retry with the setup changed: `/give @s lightmanscurrency:wallet_copper`, put it in the Curios **Wallet** slot (shift-click did not equip it), and moved all coins into it. Travel Old Mott → Brindle **succeeded**. | PASS on retry | `jack/J2-1-retry-wallet-before.png` |
| 3 | Balance drops by 5 + 2 per 100 blocks, XP unchanged | Wallet before: 70 Green, 27 Blue, 1 Red = 440. After: 61 Green, 24 Blue, 1 Red = 401. **Charged 39** = 5 + 2×17 (1717 blocks). XP level 11 before and after. | **PASS** (with wallet) | `jack/J2-3-wallet-after.png` |
| 4 | With no coins, travel is refused with a message | Moved all coins (wallet → inventory → a temporary chest placed with `/setblock 169 63 -585 chest`), including the 32 Chocolate Gold Coins. At the Brindle waystone I picked Old Mott (1714 m): "You need 3 [Blue] 9 [Green] to travel there." Then I took the coins back, put the rupees back in the wallet and removed the chest (`/setblock … air`). | **PASS** | `jack/J2-4-refused.png` |

J2 notes:
- The price formula is right, in both the refusal message and the actual charge.
- **Bug or design gap:** coins only count when they are in an equipped wallet. A player with coins in the inventory but no wallet cannot travel, and the message ("You need 3 9") doesn't say a wallet is needed.
- The waystone menu doesn't show the price before you click.
- The wallet slot is a Curios slot, opened with the small button on the player preview. Shift-clicking the wallet did not put it there.
- `/waystones list laurendian1` showed one owned waystone: "Old Mott".

## J1: a new player joins and starts the story (reset approved by Lauren)

| # | Expected | Actual | Result | Screenshot |
|---|---|---|---|---|
| 1 | Reset runs, then the main menu loads with no missing-mods screen | `/function rpg:dev/reset_me` → "Class, story tags, quests and inventory reset. The camps and the night are shared: an op runs /function rpg:dev/reset_world for those, when nobody is mid-story." followed by "Welcome to Brindle." and its guide lines. Disconnected, then Back to the title screen. Title screen shows Minecraft 1.21.1 / NeoForge 21.1.259 (37 mods), with no missing-mods screen. | **PASS** | `jack/J1-1-menu.png` |
| 2 | Resource pack prompt (or silent load), spawn in Brindle | No prompt (the pack was accepted earlier), so it loaded silently. Spawned at 181.5, 64, -583.5 near Herald Tobin. The inventory held only the quest book. | **PASS** | `jack/J1-2-spawn.png` |
| 3 | Inventory → quest book button shows the welcome quest | The book button opened FTB Quests. The first quest is highlighted: **"Answer the Summons 50%", "A new arrival."** The other quests are locked. No quest is literally titled "Welcome". | **PASS** | `jack/J1-3-quests.png` |
| 4 | Tobin's dialogue opens. "I've come to answer the Queen's call." completes the first quest | Dialogue: "Welcome to Brindle, laurendian1! Herald Tobin, at your service. You'll have come about the Queen's summons, I expect." Buttons: "I've come to answer the Queen's call." / "Just passing through." Clicked the first one. Toast: **"Quest completed! Answer the Summons"**. Next page starts "Then you're more than welcome. The Crown wants adventurers, and they say there's sickness in the outlying villages, tho…" (still typing out). Buttons: "Who lives here?" / "Thank you." | **PASS** | `jack/J1-4-tobin.png`, `jack/J1-4b-quest-completed.png` |
| 5 | K opens the class tree. Picking a class gives the starter kit and completes the Path quest | The Skills screen showed 8 classes and "Points left: 1/1". Picked **Mage**. Toast: **"Quest completed! Path of the Mage"**, Points left 0/0, and a new Mage tab appeared. Inventory now has a Leather Tunic and 2 Potions of Healing. | **PASS** | `jack/J1-5-class.png`, `jack/J1-5b-starter-kit.png` |
| 6 | G → ask Lumina "What should I do next?" → she answers | Lumina's Journal opened. Answer: **"Next, talk to Herald Tobin by the bridge (x 164, z -580) to ask about the Crown's purse."** | **PASS** | `jack/J1-6-lumina.png` |

J1 notes:
- The reset does not clear Lumina's Journal. An earlier exchange from before the reset was still shown above the new one.
- In this instance's `options.txt`, **G is bound to three things**: Curios open, the JourneyMap entity-name toggle, and the rpg_guide journal. The journal opened fine here, but the shared key is worth fixing.
- The reset also removed the wallet and coins from J2. That was expected, and Lauren approved it.

## L1: a character's line follows the player's place in the story

| # | Expected | Actual | Result | Screenshot |
|---|---|---|---|---|
| 1 | Tags added/removed | The two `add` commands replied "Target either already has the tag or has too many tags", and the two `remove` commands replied "Target does not have this tag". The account already had `rpg_met_tobin` and `rpg_dawn` and no faction. `/tag @s list` confirmed this. | **PASS** (state already correct) | none |
| 2 | Tobin's dawn line and two buttons | "We're still breathing, laurendian1. That's more than some can say. I'll not forget that night. Look at them, setting up camp across my bridge like it's market day. Hear them both out before you pick. Then get yourself to Highcrest: your trainer's waiting. I ride for the castle today. The Queen needs to hear what happened here." Buttons: "Which side should I choose?" / "Safe travels, Tobin." | **PASS** | `lauren/L1-2-tobin-dawn.png` |
| 3 | The "Which side" reply | "Me? I'm the Crown's herald. I announce sides, I don't pick them. Listen to both. Then listen to your gut." Remaining button: "Safe travels, Tobin." | **PASS** | `lauren/L1-3-tobin-which.png` |
| 4 | Word-for-word match | Page 1 matches the expected opening word for word, and the "..." continues as quoted above. Page 2 matches exactly. | **PASS** | none |

Tobin stands at 164.5, 63, -580.5.

## L2: the dawn scene and the faction camps appear for the right player

`/time set day` → "Set the time to 1000".

| # | Expected | Actual | Result | Screenshot |
|---|---|---|---|---|
| 1 | Both camps with all named NPCs | All present. Positions from `tellraw`: Marshal Hedra Coll (170.5, 63, -572.5), Sergeant Wil Ashby (168.5, 63, -570.5), 2× Purifier Soldier (168.5, -574.5 / 167.5, -572.5), High Healer Osric Vane (174.5, 64, -572.5), Brother Tam Wexley (176.5, 63, -570.5), 2× Merciful Acolyte (176.5, -574.5 / 177.5, -572.5). | **PASS** | `lauren/L2-1-camps.png` (HUD hidden), `lauren/L2-1-camps-labels.png` (with name tags) |
| 2 | Odo the baker chained by the Purifiers near 166.5 63 -569.5 | **Odo is not there.** `/execute if entity @e[name="Odo"]` → "Test failed". Listing all `easy_npc:humanoid` entities out to 400 blocks found only Bram Cotter and Gate Captain Jory Flint besides the camp NPCs. Within 4 blocks of 166.5 63 -569.5 there are 2 entities, which are Sergeant Ashby and a Purifier Soldier. The account has tags `rpg_saw_odo` and `rpg_met_odo`. | **FAIL** | `lauren/L2-2-odo.png` |
| 3 | Hedra's and Osric's own pages | Hedra: "You held Marigold's door through the night, laurendian1. Good. Most run." Buttons: "Why chain them in the sun?" / "I'll swear to the Purifiers." / "Not now." Osric: "Ah. You're the one who stood at the old woman's door. Brave. You look tired, laurendian1." Buttons: "What will you do with them?" / "I'll take the Merciful's promise." / "Not now." Both are the opening pages, not `back`. I closed both with Esc and made no choice. | **PASS** | `lauren/L2-3-hedra.png`, `lauren/L2-3-osric.png` |

L2 note: Hedra's "Why chain them in the sun?" and Bram's line about "what they're doing to Odo" both point to a chained Odo, but no Odo entity exists in the world. Possible causes: the NPC was removed or never spawned, the `reset_world` function needs rerunning, or he is despawned or hidden for this story state. Not investigated further.

## L3: Bram, two story states

Both shots were taken at the same spot (82.5, 66, -587, facing Bram at 82.5, 66, -589.5) in daytime.

| | Setup | Expected | Actual | Result | Screenshot |
|---|---|---|---|---|---|
| A | `/tag @s add rpg_met_bram` (already had it), `rpg_dawn`, no faction | "<name>. You held. Good. That's good. They took my Nell..." plus 3 replies | "laurendian1. You held. Good. That's good. They took my Nell. The healer in white knelt in the mud and promised me she'd come home whole. And the ones in orange would have done to her what they're doing to Odo." Replies: "Where did they take her?" / "She's in good hands." / "I'm sorry, Bram." | **PASS** | `lauren/L3-A-bram-dawn.png` |
| B | `/tag @s add faction_purifier` | "You went with the chains. I don't blame you, not after what I saw at Marigold's door..." | "You went with the chains. I don't blame you, not after what I saw at Marigold's door. But if you ever see that wagon on the road, you keep your chains away from it." Reply: "Goodbye." | **PASS** | `lauren/L3-B-bram-purifier.png` |

Afterwards: `/tag @s remove faction_purifier`. This ran after J2, which needed the tag to leave Brindle.

---

## Summary

| Test | Result |
|---|---|
| J2 waystone cost | Steps 1–2 **FAIL** without a wallet (inventory coins ignored). With a wallet: charge exactly 39 = 5 + 2×17, XP unchanged, refused when empty → **PASS on retry** |
| J1 new player | **PASS** (all 6 steps) |
| L1 Tobin by story state | **PASS** (text matches word for word) |
| L2 camps | Steps 1 and 3 **PASS**. Step 2 **FAIL**: Odo the baker is missing |
| L3 Bram A/B | **PASS** |

## What went wrong or was surprising
1. **Wrong machine in the prompt:** it named Jack's desktop. These results are from Lauren's PC and account, with her approval.
2. **No wallet, so travel fails:** J2's first try failed even though the account had 440 copper in the inventory. The retry used an admin-given wallet.
3. **Odo is missing** from the Purifier camp, though two NPCs' lines mention him.
4. **Brindle travel lock:** unsworn players can't leave Brindle, so a dawn-state player can't run J2. That's why the order changed.
5. **G has three bindings** (journal, Curios, JourneyMap entity names).
6. **The journal history survives `reset_me`.**
7. **The camera snaps when the harness clicks:** NPCs were opened with a temporary H key binding, now reset. Two early tries at Tobin missed (quest book opened, then ground clicks). These were harness misses, not game results.
8. **World and account changes made for testing:** a temporary chest at 169 63 -585 (removed); a wallet given to laurendian1 (later wiped by the J1 reset); `/time set day`; the account reset by J1 and then played through to Mage with the Path quest done.
