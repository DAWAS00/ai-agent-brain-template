---
name: blast-radius
description: "Find what a small-looking change could break somewhere else, and prove the one fact it is safe because of by running real code. Use for 'blast radius of X', 'what could this break', before merging a change to shared code, a data format, an API or a build script, or when a small diff is not trusted. Not for changes nothing else uses."
metadata:
  author: Lauren Tan (pstack, MIT), adapted
  source: "https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/blast-radius/SKILL.md"
---

# Blast radius

Listing the callers is not the job. The job is the breakage a search does not show. A report that sounds right is worth nothing until its main fact has been run.

## How sure are you

Take each fact the change depends on as far down this list as is cheap, and say where it stopped.

1. You said so. Worth nothing on its own.
2. You pointed at the line: a real `file:line`, or the library's own source.
3. You walked through the failure step by step and it cannot be reached.
4. You ran it: a script or test that calls the real code and fails loudly if you are wrong.
5. You made it happen, or not happen, in the running app.

## Steps

1. **Read the change.** What is added, changed and deleted, and what now behaves differently without the diff saying so.
2. **Get the callers from the tools.** If the project has `.codegraph`: `codegraph sync`, then `codegraph impact <name>`. Then search for the name as text, because the map misses some calls.
3. **Look where both stop.** The JSON an API returns, a database column, a file format, a saved setting, another language reading the same bytes (Dart and a web page, Python and a `.glb`), a feature flag, a build script, text in the second language. Check when things run: start, close, going to the background. Read the source of the library at the version the project pins.
4. **Name the one fact it is safe because of.** Most risky-looking changes are safe because of a single fact, such as "this only removes entries that are already dead". Spend the time here, not on a long list of maybes.
5. **Prove that fact.** Write the smallest script or test that runs the real code, outside the project folder unless it belongs in the tests. Run it and paste what it printed. Never run it against live data.
6. **Be honest about each risk:** how likely, how bad. Never make up a caller or an API. A search that finds nothing is an answer.

## Report

- **What it does,** including the part that is not obvious.
- **The one fact it is safe because of,** the step it reached (1 to 5) and the proof. Not proven? Write "unproven".
- **Risks:** how it breaks, `file:line`, how likely, how bad, how to check.
- **Cleared:** what was checked and why it is fine.
- **Before merging:** the cheapest test that would catch the real fault.
