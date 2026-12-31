# A shared brain for AI coding agents

An [Obsidian](https://obsidian.md) vault of plain Markdown notes that any AI agent can read before it works and add to after it works. An agent forgets everything between chats. This folder does not.

It holds a way of working, not anyone's projects:

| Part | What is in it |
|---|---|
| [The flow](how-to/ask-once-then-build.md) | Think first, ask every question once, then build to the end |
| [How the agent thinks](thinking/how-the-agent-thinks.md) | Working habits that came out of real mistakes |
| [Ready skills](skills/README.md) | Skills you can copy, and links to good ones by others |
| [Skills](skills/AGENTS.md) | How to pick, test and improve agent skills without drowning in them |
| [How-to](how-to/AGENTS.md) | Answering, solving, finishing, using helpers, reviewing |
| Templates | A [problem](_templates/problem.md), a [job](_templates/job.md), a [project](_templates/project/AGENTS.md) |
| [One check](_tools/check.py) | Broken links and things that look like secrets |

## Open it in Obsidian

1. Get your copy onto your computer (clone it, or download the ZIP and unpack it).
2. In Obsidian choose **Open folder as vault** and pick the folder.
3. Start at [Home](Home.md).

The settings come with it: links stay ordinary Markdown so they also work on GitHub and for agents, `_templates` is set as the templates folder, and the graph is coloured by folder. No community plugins are included. Obsidian is optional: agents only need the files.

## Start in five minutes

1. Use this repository as a template, and keep **your** copy **private**. It will fill up with your own projects and mistakes.
2. Copy [the flow](how-to/ask-once-then-build.md) (the part between the two markers) into the global instruction file of your tool, and tell it where this folder is:

   | Tool | Global file |
   |---|---|
   | Claude Code | `~/.claude/CLAUDE.md` |
   | Codex | `~/.codex/AGENTS.md` |
   | Antigravity | `~/.gemini/GEMINI.md` |
   | Copilot CLI | `~/.copilot/copilot-instructions.md` |

3. Give the tool permission to read and write this folder, so it does not stop to ask.
4. Work as usual. At the end of a job the agent writes what it learned here.
5. Run `python -I _tools/check.py` after changes.

## The idea in one picture

```mermaid
flowchart LR
  A[Request] --> B[Read the notes it needs]
  B --> C[Ask everything once]
  C --> D[Build and check]
  D --> E[Write down the lesson]
  E --> B
```

## What to expect

These notes guide an agent; they do not force it. A rule that must never be broken belongs in a check, a permission or a hook. Some lessons here are proven, some are only candidates, and each says which.

## Credits

The folders-as-routing idea follows Interpretable Context Methodology (Van Clief and McDermott, [arXiv:2603.16021](https://arxiv.org/abs/2603.16021)). Some ideas come from [pstack and other Cursor plugins](https://github.com/cursor/plugins), [Superpowers](https://github.com/obra/superpowers), [autoresearch](https://github.com/karpathy/autoresearch), [llm-council](https://github.com/karpathy/llm-council) and [DemoLab](https://github.com/google-gemini/demolab). One skill, `create-verification-skill`, is adapted from pstack under the MIT license kept in its folder. No other third-party skill or code is copied here.
