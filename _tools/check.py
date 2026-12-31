"""Find broken relative links and things that look like secrets. Exit 1 if there are any.

    python -I _tools/check.py
"""
import re, sys
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parent.parent
LINK = re.compile(r"\]\(([^)\s]+)\)")
PRIVATE = re.compile(
    r"[\w.+-]+@[\w-]+\.[A-Za-z]{2,}|\bsk-[\w-]{16,}|\bgh[pousr]_\w{20,}|\bgithub_pat_\w{20,}|\bAKIA[A-Z0-9]{16}|\bAIza[\w-]{30,}"
    r"|\bxox[abprs]-[\w-]{10,}|-----BEGIN [A-Z ]*PRIVATE KEY|(?i:\b(?:password|passwd|api[_-]?key|secret|token)\b\s*[:=]\s*[\"']?[^\s\"'`{<|]{8,})")

problems = []
for f in ROOT.rglob("*"):
    rel = f.relative_to(ROOT)
    if not f.is_file() or ".git" in rel.parts or "__pycache__" in rel.parts:
        continue
    text = f.read_text(encoding="utf-8", errors="replace")
    problems += [f"{rel}: looks private: {m.group(0)[:4]}..." for m in PRIVATE.finditer(text)]
    if f.suffix == ".md" and "assets" not in rel.parts:  # a skill's blank templates link to files not made yet
        for target in LINK.findall(re.sub(r"```.*?```", "", text, flags=re.S)):
            path = target.split("#")[0]
            if path and not re.match(r"[a-z]+:", path) and not (f.parent / unquote(path)).exists():
                problems.append(f"{rel}: broken link: {target}")

print(*problems, f"{len(problems)} problems", sep="\n")
sys.exit(bool(problems))
