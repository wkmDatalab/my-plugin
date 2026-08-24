# hello-world-plugin

A minimal Claude Code plugin — one skill, auto-versioned on every commit.
Use this as a starting point for building and sharing your own skills.

## Install (for your friends)

```bash
claude plugin add github:wkmDatalab/my-plugin
```

After installing, the `hello-world` skill is available. Try it by typing `/hello-world` in Claude Code.

## What's inside

```
.claude-plugin/
  plugin.json          ← plugin name, description, version
skills/
  hello-world/
    hello-world.md     ← the skill instructions Claude follows
scripts/
  bump_version.py      ← auto-bumps patch version on commit
.git-hooks/
  pre-commit           ← git hook that calls the script above
```

## Set up auto-versioning (for contributors / yourself)

After cloning, run this once to wire up the pre-commit hook:

```bash
git config core.hooksPath .git-hooks
```

Now every time you commit a change to a skill file, the patch version in `plugin.json` is bumped automatically (e.g. `0.1.0` → `0.1.1`).

## Adding a new skill

1. Create a folder under `skills/your-skill-name/`
2. Add `your-skill-name.md` with frontmatter (`name`, `description`, `version`)
3. Commit — the version bumps automatically

## Updating an installed plugin

Friends who installed the plugin can pull the latest version with:

```bash
claude plugin update hello-world-plugin
```
