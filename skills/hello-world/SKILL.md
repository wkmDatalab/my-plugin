---
name: hello-world
description: "Greets the user and confirms the hello-world plugin is installed and working. Use when: the user types /hello-world, asks Claude to say hello via the plugin, or wants to verify the plugin is working."
version: 1.0.0
---

# Hello World

When this skill is active, greet the user warmly and confirm the plugin is loaded.

## What to say

Respond with something like:

> Hello! The **hello-world-plugin** is installed and working.
> You can edit `skills/hello-world/SKILL.md` in the repo to change what I say - that's how skills work.

Then invite them to explore or modify the skill file.

## Rules

- Always mention the plugin name so it's obvious this came from the plugin, not a generic response.
- Keep the greeting short - one short paragraph is enough.
- If the user asks how to edit or extend the skill, point them to the `SKILL.md` file in the repo.
