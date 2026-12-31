---
name: sharpen
description: "Make a request deeper, not bigger, then hand back the rewritten prompt without doing the task. Use only when the user types /sharpen or asks to sharpen a prompt."
disable-model-invocation: true
metadata:
  author: Lauren Tan (pstack, MIT), adapted
  source: "https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/sharpen/SKILL.md"
---

The user wants a deeper version of this task, not a bigger one. Before rewriting it:

1. Say what a top professional in this field would do here that the user did not ask for.
2. Name the rawest material they would start from, instead of something already digested. Look in the project's folder first, and in the shared brain's `projects/<name>/` if there is one.
3. Name the specific methods and tools they would use.
4. Say what, other than the user or you, would show that the result is right.

Then rewrite the prompt to ask for exactly that. Keep the user's goal, limits and language. In the rewrite:

- Ask the agent to try out any choice an experiment can settle, and to recommend from what it saw.
- List the choices of taste or product that no experiment can settle, each with a suggested answer, so the user can decide them all at once.
- Say what "finished" means as something that can pass or fail.

Give the prompt in one block, ready to copy. Do not start the task.
