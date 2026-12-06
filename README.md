# design-instinct

One agent skill for front-end work, made of three skill packs:

| pack | by | what it brings |
|---|---|---|
| [Taste Skill](https://github.com/Leonxlnx/taste-skill) | Leonxlnx | whole sites and landing pages that don't look AI-made, with a finish gate that checks the page in a real browser |
| [Emil Kowalski's skills](https://github.com/emilkowalski/skills) | Emil Kowalski | design engineering and motion craft: when and how to animate, gestures, Apple-style feel, reviews, React Native |
| [GSAP skills](https://github.com/greensock/gsap-skills) | GreenSock | the official GSAP guides: core, timelines, ScrollTrigger, plugins, React, Vue/Svelte, performance |

Install it once and your agent sees a single skill, `design-instinct`. Its `SKILL.md` picks the right guide for
the job, and every guide from the three packs is inside it, unchanged.

## Install

```sh
npx skills add tanishqnarula12/design-instinct
```

It asks you three things:

1. **Which agents**: Claude Code, Codex, Cursor, Copilot, Gemini CLI, Antigravity… Space selects one,
   Ctrl+A selects all, Enter confirms.
2. **Where**: **Project** puts it in this folder (`.agents/skills/`, committed with your project, so your
   team gets it too); **Global** puts it in your home folder (`~/.agents/skills/`, for every project).
3. **How**: a symlink (recommended: one copy, updated in one place) or a copy for each agent.

Already know your answers? Skip the questions:

```sh
npx skills add tanishqnarula12/design-instinct --agent claude-code codex -y      # these agents, this project
npx skills add tanishqnarula12/design-instinct --agent '*' -g -y                # every agent, every project
```

To update later: `npx skills update design-instinct`.

## Works with

It is a plain [Agent Skill](https://agentskills.io): a folder with a `SKILL.md` (name, description) and the files it
reads. `npx skills` installs it for every agent it supports (77 today: Claude Code, Codex, Cursor, GitHub Copilot,
Gemini CLI, Windsurf, Antigravity, Goose, OpenCode, Roo, Kiro, Qwen Code, Hermes and more). It keeps one copy in
`~/.agents/skills` and links it into each agent's own folder.

Checked:

- **XENIO Code**: a live GSAP task loaded `design-instinct` without being told to, read `gsap/gsap-scrolltrigger`
  and `emil/animate` from it, and wrote code the guides call for (`gsap.matchMedia`, reduced motion).
- **Claude Code**: listed as one skill, `design-instinct`.
- **Hermes**: its recursive scan lists `design-instinct` and, grouped under it, the 30 guides inside it, all enabled.
- **`npx skills` with `--agent '*'`**: installs into all 77 agents' folders.

Two kinds of agents, both fine:

- Most agents see **one skill**, read `SKILL.md`, and open the guide it points to.
- Agents that scan folders recursively also list **each guide on its own**. Every guide keeps its own folder,
  references and scripts, so loading one directly works the same.

Only agents that run a skill's hooks (Claude Code, XENIO Code) run Taste Skill's finish gate by themselves. In the
others, the guide has the agent run it by hand; `taste/taste-skill/references/gate.md` shows how to wire it in as a
hook for Codex and Antigravity. Taste Skill needs Node 22+ and Chrome, Edge or Chromium.

## What's inside

```
skills/design-instinct/
  SKILL.md        the guide that picks a pack (and the list of every guide in it)
  taste/          Taste Skill, with its references, scripts and assets
  emil/           Emil Kowalski's 21 skills
  gsap/           GSAP's 8 skills
  licenses/       each pack's license
  CREDITS.md      where each pack comes from, and the exact commit
```

## Adding a pack

1. Add an entry to `sources.json`: `id`, `title`, `repo` (`owner/name` on GitHub), `ref` (a branch or tag), `path`
   (the folder its skills are in, usually `skills`), `skills` (`"*"`, or a list of folder names), `into` (the
   folder name inside the skill) and `use` (one line: when to reach for it).
2. Run `python3 scripts/sync.py`. It copies the pack in, saves its license, pins the commit in
   `sources.lock.json`, and writes the pack into the list in `SKILL.md` and into `CREDITS.md`.
3. If the pack covers a new kind of job, add a row for it to the "Which guide" table in `SKILL.md`.

`python3 scripts/sync.py --update` brings every pack up to its newest commit; `--check` tells you whether the
folder still matches the pins. Only Python 3 and git are needed.

## Licenses

The three packs are MIT-licensed and belong to their authors. Their license texts are in
`skills/design-instinct/licenses/`, and `CREDITS.md` records where each one came from. The guide that picks between
them and `scripts/sync.py` are MIT as well (`LICENSE`).
