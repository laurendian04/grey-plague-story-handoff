# Updating the story changelog

Run this every time story or world work is merged, or once a week.

**1. Get the commits** (from the top folder of the game repository):

```
git log --date=short --format='%ad %h %s' --since=<date of the last entry> -- world-design datapacks/generators/dialogue datapacks/generators/reveal.py docs/dialogue.md docs/world.md docs/journal.md
```

**2. Give the output and the current `changelog.md` to the AI with this prompt:**

> You maintain the story and world changelog for The Grey Plague, a Minecraft story RPG. Below is the current changelog, then new Git commits. Add entries for the new commits only, newest first, grouped by date under **Added**, **Improved** and **Fixed**, with the commit hash in backticks after each entry. Only cover the story side: the map, the story canon, characters and dialogue. Leave out game systems (classes, coins, server, Lumina's code). Write for the next story writer in plain words, naming characters and places, not file names. Don't describe anything the commit messages and the journal don't support; if a commit is unclear, list it under "To check" instead of guessing. Update **Known issues** only if a commit fixes or adds one.

**3. Check it by hand.** For every new entry, open the commit (`git show <hash> --stat`) and confirm the entry says what changed. Move anything you can't confirm into "To check", and ask whoever made the commit.
