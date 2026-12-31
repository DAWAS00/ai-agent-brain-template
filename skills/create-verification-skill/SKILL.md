---
name: create-verification-skill
description: "Generate a project's own skill for starting the real app, using it the way a person does and keeping proof, with a map of its features. Use when a project has no written, repeatable way to prove that a screen, command or service works, or when asked to make a verify skill for this project. Not for one quick check of one page."
metadata:
  author: Lauren Tan (pstack, MIT), adapted by the authors of this repository
  source: "https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/create-verification-skill/SKILL.md"
---

# Create a verification skill

The result is a skill inside the project, `verify-<app>`, that the next agent reads cold, in the middle of a task, without ever having seen the app. Put it where the project keeps its skills (`.claude/skills` or `.agents/skills`). Neither exists? `.claude/skills`, with a line in the project's `AGENTS.md` that points to it, so other agents find it too.

## 1. Ask the project, not the owner

Read the answers from the code. Ask only what cannot be seen, all in one message.

- **Surface:** what does a person touch? A website, a phone app, a desktop app, a command, a service. Pick the main one and note the rest.
- **Run:** the project's own start command, port, settings, first data, login.
- **Drive:** what is there already (Playwright, Flutter tests, a debug port)? Only then a general way: `playwright-cli` or `webapp-testing` for the web, plain HTTP for a service.
- **Observe:** pictures, page text, replies, logs, exit codes, stored rows.
- **Isolate:** can two run side by side (ports, data folders)? If not, the new skill says so and refuses to drive the owner's own running copy.

The project does not start as it is? Fix or report that first. A skill written on a broken base teaches wrong steps.

## 2. Write the skill

Frontmatter with `name: verify-<app>` and a description naming the app and when to use it. Then these parts, with nothing left to fill in:

- **Launch:** the exact command, and how to tell it is ready to use, not only answering. It must work from empty data. How to stop it.
- **Doctor:** one check that changes nothing and says whether this copy is worth driving: running, right version, our port, logged in.
- **Drive:** real button names and commands from this project. Names and labels, not positions on the screen.
- **Evidence:** what to keep and where. Use the path a person uses, not a shortcut for tests. Keep the action and the result, not only the last screen. Check what it changed (a file, a row) as well as what it shows.
- **Cleanup:** stop only what this run started, by its own process id. Never delete the proof.
- **Not checked:** what this way cannot show, such as a real phone.

## 3. Traps we have already met

Put the ones that fit into the new skill.

- A page in a hidden tab stands still or answers late.
- The picture was taken before everything had loaded.
- Another program answers on that port.
- A test run writes into the real files.
- The local server is gone.
- An entrance on scroll already played unseen.

Two languages in the app? Every screen is driven in both, a right-to-left one from right to left.

## 4. Start the feature map

Make `features/README.md` in the new skill, and one file for each of the three to five main things a person does. Follow [the example](references/feature-map-example/README.md). Each file has four parts: `Sub-features`, `How to get to it (user POV)`, `Driving it with <tool>`, `Gotchas`. If data is missing for a journey, the journey fails and the reason goes under `Gotchas`. Never weaken the journey to make it pass.

## 5. Prove it before handing it over

Follow the new skill's own text once: launch, doctor, drive **one** feature, keep the proof, clean up. Then check that the proof is still there. Fix what fails, and clean up after every failed try too. A skill that was never run is a draft: say so.

## 6. Keep it true

When a feature changes, change its file in the same piece of work. The app no longer does what the map says? Either the map is old, then correct it, or the app is broken, then report it. Never hide a fault by changing the map. A longer upkeep round is in [pstack](https://github.com/cursor/plugins), `maintain-verification-skill`.
