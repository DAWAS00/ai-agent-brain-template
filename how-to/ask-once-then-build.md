# Ask once, then build

All questions come first, in one message. Then the work runs to the end without asking again. Copy the part between the markers into every agent's global instructions, and replace `<BRAIN>` with the path of this folder.

<!-- flow:start -->
## First, every time: how the work flows

1. **Read.** The request, these instructions, and what the task needs. Never ask what the files can answer. Making something new that `<BRAIN>` has nothing on? First check the template for updates: `<BRAIN>/how-to/check-for-updates.md`.
2. **Think the flow through** before touching anything: the goal, what "finished" means, the steps in order, what could go wrong, and how each step will be checked.
3. **Ask once.** Every question for the whole job in one message, each with a suggested answer, including any step that will need a yes. Nothing important unclear? Ask nothing and start.
4. **Build to the end.** Show the flow in a few lines, then do all of it. No "shall I continue?".
5. **Something unexpected?** Look again, think of at least two ways, choose the best, check it, and repeat until it works.
6. **Limits.** Without a yes, never do what cannot be undone or what reaches other people, money or live data. Work around it and finish the rest. If a project has stricter rules or a stop for review, the work ends there.
7. **Report once.** What was done and checked, what was chosen without asking and why, what is left for the owner.

A plain question needs only an answer.

**Helpers.** Use sub-agents or another AI tool only for a big job with separate parts or for a second review, and say so in the plan.

**Learn across projects.** Use `<BRAIN>` as the shared memory. Before using a skill, look up its exact name in `<BRAIN>/skills/skill-lessons.md`. Before reporting, save new reusable findings once via `<BRAIN>/how-to/finish-work.md`.
<!-- flow:end -->

## Why it works

- The owner can answer "yes to all" once and walk away.
- Questions found early are cheap. A question in the middle of the work stops everything until someone looks.
- The limits in step 6 are what make it safe to stop asking.

## The loop for surprises

1. **Look:** what happened, and what do the code and [problems](../problems/AGENTS.md) say?
2. **Think again:** at least two ways forward. Prefer the one nearest to the request and easiest to undo.
3. **Choose, do it, check it.** Write the choice down for the report.
4. **Still wrong?** Go back to 1 with what you learned, and try a different way, not the same one again.

A tool's own safety prompt is never to be bypassed. A step that needs a yes and was not asked at the start is left out and reported.
