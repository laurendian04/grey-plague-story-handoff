# The Grey Plague: a story writer's handoff

Lauren's handoff for **The Grey Plague**, a story RPG built in Minecraft Java 1.21.1. It's for the next story writer: the teammate who will change what characters say, test it in the world, and fix what feels wrong.

**Start here: [index.html](index.html)**. If GitHub Pages is on, it's also at the site link in this repository's About box.

| Part | What's inside |
|---|---|
| 01 Visualize | [Infographic (SVG)](01-visualize/story-flow.svg), [interactive overview](01-visualize/overview.html) (filter the cast, expand each stage, writer's checklist), [text version](01-visualize/text-summary.md) |
| 02 Document | [Writer's guide](02-document/guide.md) with one end-to-end workflow, troubleshooting, FAQ and real screenshots |
| 03 Showcase | [63-second video](03-showcase/showcase.mp4), edited in code with Remotion ([source](03-showcase/source/)) |
| 04 Prove | [Test report](04-prove/test-report.md) with evidence, [changelog](04-prove/changelog.md), [changelog update prompt](04-prove/changelog-update-prompt.md) |
| Also | [Tool log](tool-log.md), [reflection](reflection.md) |

Every page is a plain HTML file that opens straight from the folder, no server needed. To change a page, edit the `.md` file (or `tools/pages/` for the home page, overview and video page), then run `python3 tools/build_site.py` (needs `pip install markdown`).
