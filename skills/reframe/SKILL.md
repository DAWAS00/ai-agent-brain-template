---
name: reframe
description: "Teach the expert words for what the user is building, borrow words from neighbouring fields, then rewrite their description with them. Use only when the user types /reframe or asks what something they are describing is called."
disable-model-invocation: true
metadata:
  author: Lauren Tan (pstack, MIT), adapted
  source: "https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/reframe/SKILL.md"
---

Teach the user the expert words for what they are building. Start from their own files, code and description, not from a summary.

If the description could mean more than one problem, first list the two or three it could be, each with the one term that names it and the sign that tells it apart. Then teach the words for the most likely one and say why.

1. Give 8 to 12 terms, ranked by how much each would change what gets built. For each: the word, its meaning in one plain sentence, the part of the description it names, one real project, paper or system that uses it that way, with a link, and what it lets the user ask an agent for.
2. Pick two or three neighbouring fields that solved the same shape of problem under other names. For each: what carries over, where the comparison breaks, and which terms come back.
3. Name what the user did not mention but should care about.
4. Rewrite the description with the new words.

Open every link and check that it uses the term that way. Cut any source you cannot confirm. No padding.
