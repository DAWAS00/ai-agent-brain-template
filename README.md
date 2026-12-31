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
| [Update check](how-to/check-for-updates.md) | Looks in this template for something new before building what your brain does not know |
| Templates | A [problem](_templates/problem.md), a [job](_templates/job.md), a [project](_templates/project/AGENTS.md) |
| [One check](_tools/check.py) | Broken links and things that look like secrets |

## Set it up

You need an AI coding agent that can read and write files on your computer (Claude Code, Codex, Antigravity, Copilot CLI or similar). [Git](https://git-scm.com) is useful, Python 3 runs the check, and Obsidian is optional.

### 1. Make your own private copy

On GitHub press **Use this template**, then **Create a new repository**, and choose **Private**. It will fill up with your own projects and mistakes. Then download it:

```
git clone https://github.com/YOUR-NAME/YOUR-COPY.git my-brain
```

No GitHub account? Use **Code > Download ZIP** and unpack it.

### 2. Open it in Obsidian (optional)

In Obsidian choose **Open folder as vault**, pick the folder, and start at [Home](Home.md). The settings come with it: links stay ordinary Markdown so they also work on GitHub and for agents, `_templates` is the templates folder, and the graph is coloured by folder. No community plugins are included.

### 3. Tell your agent about it

Open the global instruction file of your tool. Create it if it is not there.

| Tool | Global file |
|---|---|
| Claude Code | `~/.claude/CLAUDE.md` |
| Codex | `~/.codex/AGENTS.md` |
| Antigravity | `~/.gemini/GEMINI.md` |
| Copilot CLI | `~/.copilot/copilot-instructions.md` |

`~` is your user folder (on Windows, `C:\Users\<you>`). Add these two things to the end of the file, and keep what is already there:

1. [The flow](how-to/ask-once-then-build.md): the part between the `flow:start` and `flow:end` markers.
2. This paragraph:

```markdown
## Shared knowledge

`<BRAIN>` holds what we know across all projects. You may read it and add or correct notes in it without asking.
Start at `<BRAIN>/AGENTS.md` and open only what the task needs. Before solving a problem, look in `<BRAIN>/problems/AGENTS.md`.
```

Then replace every `<BRAIN>` with the full path of your folder, for example `C:/Users/you/my-brain` or `/home/you/my-brain`.

### 4. Let the agent reach the folder

Agents usually work only inside the project folder they were started in. Give yours access to this folder too, or it will stop to ask. In Claude Code, add this to `~/.claude/settings.json` (merge it with what is there), or start with `claude --add-dir <BRAIN>`:

```json
{ "permissions": { "additionalDirectories": ["C:/Users/you/my-brain"] } }
```

It may still ask before it changes a file. For other tools, look for their setting for extra folders or workspaces.

### 5. Add the skills you want (optional)

A skill is a set of orders for your agent, so read it first. Copy only the ones you will use, from inside your brain folder. For Claude Code:

```bash
# macOS, Linux, Git Bash
mkdir -p ~/.claude/skills
cp -r skills/solve-a-problem ~/.claude/skills/
```

```powershell
# Windows PowerShell
New-Item -ItemType Directory -Force "$HOME\.claude\skills"
Copy-Item -Recurse skills\solve-a-problem "$HOME\.claude\skills\"
```

Tools that read `~/.agents/skills` take the same folders there. Restart the tool afterwards. The list, with what each one needs: [ready skills](skills/README.md).

### 6. Check that it works

Start your agent in any project folder and ask:

> Which shared knowledge folder do you have, and how should a piece of work flow?

It should name your folder and describe asking everything once, then building. If it does not, check that the text is in the right global file, and start a new chat.

## Use it

Work as you normally do. These requests use the notes directly:

| You want | Say something like |
|---|---|
| a job done | "Add a search box to the list page." It reads, asks everything once, then builds and checks. |
| help with a fault | "This build fails. Look in the brain first, then solve it." |
| to add a project | "Add this project to the brain. Read it, change nothing in it." |
| to keep a lesson | "Finish the work: save what we learned." |
| to check old lessons | "Review what we know." |
| what the template added | "Check the template for updates." |

**What fills up over time**

- [Projects](projects/AGENTS.md): one folder for each project, copied from [the template](_templates/project/AGENTS.md).
- [Problems](problems/AGENTS.md): one note for each fault that could come back, with its cause and fix.
- [Skill lessons](skills/skill-lessons.md): what a skill missed and what worked better.

**Keep it healthy**

- Run `python -I _tools/check.py` after changes. It finds broken links and things that look like secrets. It cannot find everything, so never put passwords, keys, email addresses or client data in.
- Now and then, do a [review round](how-to/review-what-we-know.md), so wrong lessons do not stay.
- Commit and push your private copy to back it up and to use it on another computer.

**Updates from this template**

Your copy does not receive later changes by itself, so your agent looks for them: before it makes something new that your brain has nothing on, it runs the [update check](how-to/check-for-updates.md). You can run it yourself:

```
python -I _tools/updates.py
```

It needs git. It only downloads, and nothing is copied into your brain without your yes. Read what you take: a skill or note from the internet tells your agent what to do. If you made your copy before this was added, copy `_tools/updates.py` and `how-to/check-for-updates.md` over by hand, and paste the flow into your global file again.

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

The folders-as-routing idea follows Interpretable Context Methodology (Van Clief and McDermott, [arXiv:2603.16021](https://arxiv.org/abs/2603.16021)). Some ideas come from [pstack and other Cursor plugins](https://github.com/cursor/plugins), [Superpowers](https://github.com/obra/superpowers), [autoresearch](https://github.com/karpathy/autoresearch), [llm-council](https://github.com/karpathy/llm-council) and [DemoLab](https://github.com/google-gemini/demolab). Third-party skills copied here, each with its MIT license in its folder: [icm-architect](skills/icm-architect/SKILL.md) by Jake Van Clief (unchanged), and four adapted from Lauren Tan's [pstack](skills/pstack.md): `blast-radius`, `create-verification-skill`, `sharpen` and `reframe`. No other third-party skill or code is copied here.
