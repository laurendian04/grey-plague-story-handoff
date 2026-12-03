"""Builds story-flow.svg, Lauren's story-flow infographic.

Edit the ACTS data below, then run:  python3 build_story_flow.py
Facts come from world-design/storyline.md v3 (built on Lauren's Nov 11
story handoff, 41 decisions). Chip colours: P = Purifier side, M = Merciful side.
"""
import textwrap, html, pathlib

ACTS = [
    ("PROLOGUE", "Brindle (Tutornau)", [
        ("", "Answer the Queen's call and meet Herald Tobin"),
        ("", "Pick a class with K"),
        ("", "Hold Marigold's house through the night the plague hits"),
        ("P", "Dawn: Odo, chained by the Purifiers, burns in the sun"),
        ("M", "Nell is gone, carried off in the Merciful wagon"),
    ]),
    ("THE CHOICE", "Meadow by Brindle's bridge", [
        ("P", "Purifier trial: hold an infected villager in the sun"),
        ("M", "Merciful trial: cure one with weakness and a golden apple"),
        ("", "Swear to Marshal Hedra or take Osric Vane's promise"),
    ]),
    ("ACT I", "Highcrest and the Crossroads", [
        ("", "Report to your class trainer: one task each, eight classes"),
        ("P", "Field work with Sergeant Ashby"),
        ("M", "The patients' barn with Brother Tam"),
        ("", "Both sides: \"Too fast to be natural\" points to a witch in the Mire"),
    ]),
    ("ACT II", "The Mire", [
        ("", "Old Mott points the way"),
        ("", "Mother Sallow brewed the plague for gold, and dies"),
        ("", "Her ledger names who paid: Osric Vane"),
        ("", "Your trainer reads the ledger through your class"),
    ]),
    ("ACT III", "Crossroads to Vane Manor", [
        ("M", "The vault: Tam walks in on the truth himself"),
        ("P", "Odo's ashes are flecked with gold: he could have been cured"),
        ("", "The truce: both factions stand together"),
        ("", "Storm the manor. Osric dies, Nell is freed"),
    ]),
    ("ENDING", "Highcrest and the Vane Estate", [
        ("", "One Watchtower: the apples are free now"),
        ("", "The Queen grants the deed to the Vane Estate"),
        ("", "Steward Pim, the trophy room, Dawnbreaker armor"),
    ]),
]

W, H = 1400, 712
INK, PAPER, MUTED, LINE = "#2a1d12", "#efe2c4", "#6b5638", "#b9a37a"
GOLD, CARD = "#e3c25b", "#f8efd9"
CHIP = {"P": ("#b4541f", "#f3d3b4", "Purifier side"), "M": ("#2b4a8b", "#d3ddef", "Merciful side"), "": ("#8a7350", CARD, "")}

def esc(s): return html.escape(s, quote=True)

out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" aria-labelledby="t d" font-family="Georgia, Times New Roman, serif">',
       '<title id="t">The Grey Plague: story flow</title>',
       '<desc id="d">The story from Brindle to the ending in six stages. Orange steps belong to the Purifier side, blue steps to the Merciful side, and white steps are shared by everyone. The two factions split at the choice and join again at the truce.</desc>',
       f'<rect width="{W}" height="{H}" fill="{PAPER}"/>',
       f'<text x="40" y="58" font-size="34" font-weight="800" fill="{INK}">The Grey Plague: how the story flows</text>',
       f'<text x="40" y="88" font-size="16" fill="{MUTED}">For the next story writer. Six stages, two factions that split at the choice and meet again at the truce.</text>']

# legend
lx = 965
for i, k in enumerate(["P", "M", ""]):
    stroke, fill, name = CHIP[k]
    x = lx + i * 135
    out.append(f'<rect x="{x}" y="44" width="18" height="18" fill="{fill}" stroke="{stroke}" stroke-width="2"/>')
    out.append(f'<text x="{x+26}" y="58" font-size="14" fill="{INK}">{name or "Everyone"}</text>')

cw, gap, x0, top = 205, 18, 40, 120
for ci, (act, place, steps) in enumerate(ACTS):
    x = x0 + ci * (cw + gap)
    out.append(f'<rect x="{x+6}" y="{top+6}" width="{cw}" height="422" fill="#b9a37a"/>')
    out.append(f'<rect x="{x}" y="{top}" width="{cw}" height="422" fill="#f6ead0" stroke="{INK}" stroke-width="2"/>')
    out.append(f'<rect x="{x}" y="{top}" width="{cw}" height="66" fill="{INK}"/>')
    out.append(f'<rect x="{x}" y="{top+50}" width="{cw}" height="16" fill="{INK}"/>')
    out.append(f'<text x="{x+14}" y="{top+30}" font-size="18" font-weight="800" fill="{GOLD}" letter-spacing="2">{esc(act)}</text>')
    out.append(f'<text x="{x+14}" y="{top+52}" font-size="13" fill="#e8d9b5">{esc(place)}</text>')
    y = top + 84
    for k, text in steps:
        lines = textwrap.wrap(text, 24)
        h = 14 + 18 * len(lines)
        stroke, fill, _ = CHIP[k]
        out.append(f'<rect x="{x+10}" y="{y}" width="{cw-20}" height="{h}" fill="{fill}" stroke="{stroke}" stroke-width="{2 if k else 1}"/>')
        for li, line in enumerate(lines):
            out.append(f'<text x="{x+20}" y="{y+22+li*18}" font-size="14" fill="{INK}">{esc(line)}</text>')
        y += h + 10
    if ci < len(ACTS) - 1:
        ax = x + cw + 2
        out.append(f'<path d="M{ax} {top+33}h{gap-4}m-6 -6 6 6-6 6" fill="none" stroke="{INK}" stroke-width="2"/>')

# twist band
by = 560
out.append(f'<rect x="40" y="{by}" width="{W-80}" height="110" fill="{INK}"/>')
out.append(f'<text x="64" y="{by+36}" font-size="15" font-weight="800" fill="{GOLD}" letter-spacing="2">THE TWIST  [D1]</text>')
out.append(f'<text x="64" y="{by+66}" font-size="18" fill="#ffffff">The cure really works. Osric Vane had the plague brewed so only his golden apples cure it, then sold the cure.</text>')
out.append(f'<text x="64" y="{by+92}" font-size="18" fill="#ffffff">So the Purifiers burned people who could have been saved, Odo among them, and both factions carry guilt into the truce.</text>')
out.append(f'<text x="40" y="{H-18}" font-size="12" fill="{MUTED}">Source: storyline.md v3 (Nov 18, 2026), built on Lauren\'s Nov 11 story handoff of 41 decisions. [D1] is decision 1. Every stage is built and playable on the server as of Nov 29, 2026.</text>')
out.append('</svg>')

dest = pathlib.Path(__file__).resolve().parent.parent / "story-flow.svg"
dest.write_text("\n".join(out), encoding="utf-8")
print("wrote", dest)
