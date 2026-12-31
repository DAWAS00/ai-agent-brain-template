# How to solve a problem

1. **Look here first.** Search [problems](../problems/AGENTS.md) for the symptom.
2. **State it.** What you see, what you expected, how to make it happen again.
3. **Find the cause** in the code or the running program. The cause is the first place that did something wrong, not where it shows. A guard or a retry is a fix only when the state it catches is allowed to happen.
4. **Think about the shape.** Where should the fix live? What else uses it? Would removing something solve it?
5. **Say what would prove it** before you run the test, and what would show you are wrong. Do not lower that bar afterwards.
6. **Try the smallest change.** Compare several ways on the real thing and record the losers.
7. **Prove it.** A test that fails without the fix. After many tries one can pass by luck, so run it again on a case it has not seen. Look at anything visible on the screen.
8. **Say what was not checked.** "Not tested on a phone" is useful. Silence is not.
9. **After two failed fixes,** stop. Write the one sentence both took for granted, find something that would differ if it were false, and look.
10. **Write the lesson** from [the template](../_templates/problem.md), with what did not work.

## Questions that improve an idea

- Who is it for, and where are they when they use it?
- What is the one thing it must do well?
- What do we know, and what are we assuming?
- What is the cheapest test that could prove us wrong?
- What can we leave out?
