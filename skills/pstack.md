# pstack: what we took and what we left

[pstack](https://github.com/cursor/plugins/tree/main/pstack) is the working method of Lauren Tan (poteto), published in Cursor's plugin repository under the MIT license. It has 60 skills: one entrance (`poteto-mode`) that picks a playbook, a set of short principles, and skills for single jobs. Made for Cursor; it also runs in Claude Code, where 59 of the 60 only start when typed.

Read on 2026-12-28 at [revision 3f7f415](https://github.com/cursor/plugins/tree/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack). This comes from reading the files. No skill was compared with and without on a real task.

## Four habits worth keeping, with or without the skills

- **A claim is not proof.** Run the real thing, and drop a finding that no run shows.
- **Try instead of asking.** A question an experiment can answer is tried out, not sent to the owner.
- **Less code and less text.** Every line must change a decision, or it goes.
- **A repeated mistake is a fault of the project,** not of the agent. Make it impossible instead of writing the rule again.

## Taken

| Skill or idea | Where it is here |
|---|---|
| `blast-radius` | [skill](blast-radius/SKILL.md) |
| `create-verification-skill` | [skill](create-verification-skill/SKILL.md) |
| `sharpen` | [skill](sharpen/SKILL.md) |
| `reframe` | [skill](reframe/SKILL.md) |
| `correct`: fix a repeated mistake at the highest level that works | [review what we know](../how-to/review-what-we-know.md) |

## Left out

| Name | Why |
|---|---|
| `poteto-mode` as the way of working | Its instructions let external actions such as team chat and ticket updates proceed without asking. [The flow](../how-to/ask-once-then-build.md) needs a yes for what reaches other people. It is also tuned to Cursor and its paid models |
| `interrogate`, `arena`, `swarm` as defaults | Many agents for each task, at much cost. The rule inside `interrogate`, that only a finding shown by a run counts, is free and good |

For the full pack, get it from the source, so you have the current version.
