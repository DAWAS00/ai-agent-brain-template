# Helpers

A helper is another agent the main one starts for part of the work. It has its own memory and sends back a report.

1. **Only the main agent talks to the owner.** It asks every question before it starts any helper.
2. **Every helper gets a written brief.** Do not count on it having read the rules.

```text
Goal:            what this part is for
Finished when:   how to tell, and how to check it
Read first:      files and notes
May change:      files (or: read only)
Already decided: the owner's answers
Never:           delete, commit, push, publish, send, spend
If unsure:       do not ask; take the way easiest to undo, and say so
Report:          done, checked, chosen, left
```

3. **One writer for each file.** Reviewers and searchers only read.
4. **The main agent checks** a helper's report before passing it on.
5. **Small job, no helper.**
6. **A helper starts no helpers**, so work cannot go round in a circle.

## A second look

The builder is a poor judge of their own work. Where a mistake is expensive, give one fresh helper the goal, the files and how to run them, but not the builder's opinion. It runs the result again, says pass or fail for each point with file and line, and ends with the strongest reason the work could still be wrong. It changes nothing.

## What does not hold a helper back

- A helper without edit tools can still change files if it has a shell. Use a read-only mode, or look at `git status` afterwards.
- A rule that forbids reading a path may stop the file tools but not a script that opens the file itself. Only a sandbox does. So real keys do not belong in the folder at all.
