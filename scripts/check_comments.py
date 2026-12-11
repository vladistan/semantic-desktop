"""Fail when code differs from git HEAD once comments and docstrings are removed.

Covers SQL, Python and shell files. Run from inside the repository, after a prose pass.
Heredoc bodies in shell files are scanned as code.
"""

import ast
import re
import subprocess
import sys
from pathlib import Path

DOLLAR = re.compile(r"\$(?:[A-Za-z_][A-Za-z_0-9]*)?\$")


def normalize(text):
    lines = [line.rstrip() for line in text.splitlines()]
    return "\n".join(line for line in lines if line.strip())


def strip_sql(text):
    out, i, n, tags = [], 0, len(text), []
    while i < n:
        two, ch = text[i : i + 2], text[i]
        if two == "--":
            end = text.find("\n", i)
            i = n if end == -1 else end
        elif two == "/*":
            end = text.find("*/", i + 2)
            i = n if end == -1 else end + 2
        elif ch in "'\"":
            end = i + 1
            while end < n:
                if text[end] == ch:
                    if text[end + 1 : end + 2] != ch:
                        break
                    end += 1
                end += 1
            out.append(text[i : end + 1])
            i = end + 1
        elif ch == "$" and (match := DOLLAR.match(text, i)):
            tag = match.group(0)
            if tags and tags[-1] == tag:
                tags.pop()
            else:
                tags.append(tag)
            out.append(tag)
            i = match.end()
        else:
            out.append(ch)
            i += 1
    return normalize("".join(out))


def strip_shell(text):
    out, i, n, quote = [], 0, len(text), None
    while i < n:
        ch = text[i]
        if quote:
            if ch == "\\" and quote == '"':
                out.append(text[i : i + 2])
                i += 2
                continue
            if ch == quote:
                quote = None
        elif ch in "'\"":
            quote = ch
        elif ch == "\\":
            out.append(text[i : i + 2])
            i += 2
            continue
        elif (
            ch == "#"
            and (i == 0 or text[i - 1] in " \t\n;&|(")
            and text[i : i + 2] != "#!"
        ):
            end = text.find("\n", i)
            i = n if end == -1 else end
            continue
        out.append(ch)
        i += 1
    return normalize("".join(out))


def strip_python(text):
    tree = ast.parse(text)
    for node in ast.walk(tree):
        if isinstance(
            node, ast.Module | ast.ClassDef | ast.FunctionDef | ast.AsyncFunctionDef
        ):
            first = node.body[0] if node.body else None
            if (
                isinstance(first, ast.Expr)
                and isinstance(first.value, ast.Constant)
                and isinstance(first.value.value, str)
            ):
                node.body = node.body[1:] or [ast.Pass()]
    return ast.dump(tree)


STRIPPERS = {
    ".sql": strip_sql,
    ".py": strip_python,
    ".sh": strip_shell,
    ".bash": strip_shell,
}


def git(*args):
    return subprocess.run(["git", *args], capture_output=True, text=True, check=False)


def first_difference(before, after):
    pairs = zip(before.splitlines(), after.splitlines(), strict=False)
    return next(
        (n for n, (a, b) in enumerate(pairs, start=1) if a != b),
        min(len(before.splitlines()), len(after.splitlines())) + 1,
    )


def check(path):
    stripper = STRIPPERS[Path(path).suffix]
    head = git("show", f"HEAD:./{path}")
    if head.returncode:
        return "skipped: not in HEAD"
    try:
        before, after = (
            stripper(head.stdout),
            stripper(Path(path).read_text(encoding="utf-8")),
        )
    except SyntaxError as error:
        return f"CHANGED: does not parse ({error.msg})"
    if before == after:
        return "ok"
    return f"CHANGED: code differs at stripped line {first_difference(before, after)}"


if __name__ == "__main__":
    paths = (
        sys.argv[1:] or git("diff", "--name-only", "--relative", "HEAD").stdout.split()
    )
    paths = [p for p in paths if Path(p).suffix in STRIPPERS and Path(p).exists()]
    failed = 0
    for path in paths:
        verdict = check(path)
        failed += verdict.startswith("CHANGED")
        print(f"{verdict:60} {path}")
    print(f"files={len(paths)} changed={failed}")
    sys.exit(1 if failed else 0)
