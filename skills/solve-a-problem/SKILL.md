---
name: solve-a-problem
description: "Find the real cause of a fault, prove the fix and write the lesson down. Use when something is broken, a test fails, a fix did not work, or the same bug came back."
---

# Solve a problem

1. **Look at past notes** for the symptom.
2. **State it:** what you see, what you expected, how to make it happen again.
3. **Find the cause** in the code or the running program. It is the first place that did something wrong, not where it shows. A guard or retry is a fix only when the state it catches is allowed.
4. **Say what would prove the fix,** and what would show you are wrong, before running anything.
5. **Make the smallest change.** Record the ways that lost.
6. **Prove it** with a test that fails without the fix. Look at anything visible on the screen.
7. **After two failed fixes,** stop. Write the sentence both took for granted and find something that would differ if it were false.
8. **Say what was not checked,** then write the lesson: symptom, cause, fix, proof, what did not work.
