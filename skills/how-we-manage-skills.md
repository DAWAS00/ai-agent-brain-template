# How we manage skills

A skill is a folder with a `SKILL.md`: a method the agent can load. It is also **a set of orders for the AI**, so treat it like code from a stranger.

## A small picked set, and a library

Every installed skill sends its name and description to the agent at the start of each chat. With about two thousand installed, [the tools started hiding them](../problems/too-many-skills.md).

- **Picked set:** a few dozen, in the shared folder your tools read (we use `~/.agents/skills`). Link it into tools that read elsewhere.
- **Library:** everything else, in a folder no agent loads by itself. Open a `SKILL.md` there when you need it.
- **A short table** by job says which one to use and how we use it: [skills by task](skills-by-task.md).

## Before adding one

1. Start from a missed task, not from a tempting collection.
2. Read all of it, and search its files for risky commands.
3. Check the author and requirements. Two skills can share a name and differ completely.
4. Leave out a skill that deletes work, publishes by itself, installs other skills without asking, or downloads its instructions at run time.
5. Add a row to the table with how **we** use it.

## Skill rules lose to our rules

A skill that says "stop and ask" asks in the first round instead. A skill that says to delete or commit still needs the owner's yes.

## Making our own

Turn a method that worked twice into a skill. Start it as a candidate and test it.
