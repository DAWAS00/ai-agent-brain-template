# The skills

Copy a folder into your tool's skill folder (`~/.claude/skills`, or `~/.agents/skills` for tools that read it). Read it first: a skill is a set of orders for your agent.

| Skill | What it does | How much we have used it |
|---|---|---|
| [ask-once-then-build](ask-once-then-build/SKILL.md) | One round of questions, then build to the end | The rule behind every session; new as a packaged skill |
| [solve-a-problem](solve-a-problem/SKILL.md) | Real cause, proof, written lesson | Our working steps; new as a packaged skill |
| [render-review](render-review/SKILL.md) | Says why a 3D render looks fake and what to fix first. Needs Python with numpy and Pillow | A few sessions. Not yet compared against a review without it |
| [video-director](video-director/SKILL.md) | Directs and checks short videos written as code. Its scripts check the timeline and the rendered file. The video check needs ffmpeg, numpy and Pillow | A few sessions, including a real promo reel. Includes its eval cases |
| [site-to-reel](site-to-reel/SKILL.md) | Turns a real website into a vertical promo reel. Needs playwright-cli, ffmpeg, Python with numpy and Pillow, and `video-director` | Used for one real reel. English by default. This copy has no worked example; test frames render, but no full video has been made with it |
| [icm-architect](icm-architect/SKILL.md) | Designs a folder of notes so an agent can work from it, or reorganises one. This brain was made with it. By Jake Van Clief, unchanged, MIT, [license](icm-architect/LICENSE), [source](https://github.com/RinDig/icm-architect) | Used to build the brain this template comes from |
| [blast-radius](blast-radius/SKILL.md) | Finds what a small change could break elsewhere, and proves it by running code. Adapted from pstack, MIT, [license](blast-radius/LICENSE) | Not tried on real work yet |
| [sharpen](sharpen/SKILL.md) | You type `/sharpen` and a request, and get back a deeper prompt. Adapted from pstack, MIT, [license](sharpen/LICENSE) | Not tried on real work yet |
| [reframe](reframe/SKILL.md) | You type `/reframe` when you cannot name what you are building, and get the expert words. Adapted from pstack, MIT, [license](reframe/LICENSE) | Not tried on real work yet |
| [create-verification-skill](create-verification-skill/SKILL.md) | Gives a project a written way to prove it works | A couple of sessions. Adapted from pstack by Lauren Tan, MIT, [license](create-verification-skill/LICENSE) |

## pstack

Four of the skills above are adapted from [pstack](https://github.com/cursor/plugins/tree/main/pstack), Lauren Tan's working method. What we took, what we left out and why: [our notes on pstack](pstack.md).

## Our own, in its own repository

- [reverse-and-rebuild](https://github.com/DAWAS00/reverse-and-rebuild-skill): study a program and rebuild it natively, with planning, tests first and code review (MIT).

## By other authors, worth getting from them

These are among the ones we opened most. They are not copied here, so you get their current version and their license.

| Skill | For | Source |
|---|---|---|
| playwright-cli | driving a browser from the command line | [microsoft/playwright-cli](https://github.com/microsoft/playwright-cli) |
| apple-design, emil-design-eng | interface feel and motion | [emilkowalski/skills](https://github.com/emilkowalski/skills) |
| impeccable | designing and reviewing screens | [pbakaus/impeccable](https://github.com/pbakaus/impeccable) |
| ponytail | keeping code simple | [dietrichgebert/ponytail](https://github.com/dietrichgebert/ponytail) |
| writing-great-skills | writing a skill that behaves predictably | [mattpocock/skills](https://github.com/mattpocock/skills) |

How we choose and test them: [how we manage skills](how-we-manage-skills.md).
