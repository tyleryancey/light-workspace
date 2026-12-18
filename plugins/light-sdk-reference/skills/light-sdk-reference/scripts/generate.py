#!/usr/bin/env python3
"""Regenerate the Light SDK API reference from a light-sdk checkout.

    python3 plugins/light-sdk-reference/skills/light-sdk-reference/scripts/generate.py /path/to/light-sdk

Writes the references/ folder beside scripts/ (or --out). Pure stdlib, and
deterministic: regenerating against the same commit produces no diff, so a
changed reference in `git diff` always means the SDK changed.

What it extracts, per module (client, ui, shared, plugin):
  every public/protected declaration (classes, interfaces, objects, functions,
  properties, typealiases) that is top-level or a member of a public type,
  with its source signature, annotations and KDoc. Function bodies, local
  declarations, `private`/`internal` and `override` members are skipped.
Plus, verbatim: the build plugin's rule constants (blocked imports, blocked
code patterns, allowed plugins/KSP processors, build-script bans), the
dependency allow-list, the docs/ folder, and the examples index. The SDK's
LICENSE (MIT) is copied too, since its notice has to ship with material copied
from the SDK; a checkout without one stops the script before it writes anything.

The parser is a line-oriented approximation of Kotlin, not a compiler: it
strips strings and comments before counting braces and parentheses, which is
enough for the SDK's code style. Check a surprising entry against the source
file it names.
"""

from __future__ import annotations

import argparse
import re
import shutil
import subprocess
import sys
from dataclasses import dataclass, field
from pathlib import Path

MODULES: dict[str, tuple[str, str]] = {
    "client": ("sdk/client/src/main", "Tool-facing framework: LightScreen, view models, jobs, permissions, storage, networking primitives."),
    "ui": ("sdk/ui/src/main", "The sdk:ui Compose component library tools are expected to build their screens from."),
    "shared": ("sdk/shared/src/main", "Types shared between the client library and LightOS."),
    "plugin": ("plugin/src/main", "The com.thelightphone.light-sdk Gradle plugin: lighttool.toml model, scan rules, manifest generation."),
}

MODIFIERS = (
    "public|protected|internal|private|open|abstract|sealed|data|enum|annotation|inline|value|"
    "override|suspend|operator|infix|tailrec|external|const|lateinit|inner|companion|actual|"
    "expect|final"
)
ANNOTATION = r"@(?:[\w.]+:)?[\w.]+(?:\((?:[^()]|\([^()]*\))*\))?"
DECL_RE = re.compile(
    rf"^\s*(?P<ann>(?:{ANNOTATION}\s+)*)(?P<mods>(?:(?:{MODIFIERS})\s+)*)"
    rf"(?P<kind>fun\s+interface|class|interface|object|fun|val|var|typealias)\b(?P<rest>.*)$"
)
STANDALONE_ANN_RE = re.compile(rf"^\s*(?:{ANNOTATION}\s*)+$")
TYPE_KINDS = {"class", "interface", "object", "fun interface"}


@dataclass
class Decl:
    module: str
    path: str
    package: str
    container: list[str]
    kind: str
    name: str
    signature: str
    doc: str
    annotations: list[str] = field(default_factory=list)

    @property
    def qualified(self) -> str:
        return ".".join([*self.container, self.name])


class Stripper:
    """Removes string/char literals and comments so braces can be counted."""

    def __init__(self) -> None:
        self.in_block = False
        self.in_raw = False

    def strip(self, line: str) -> str:
        out: list[str] = []
        i, n = 0, len(line)
        while i < n:
            if self.in_block:
                j = line.find("*/", i)
                if j == -1:
                    return "".join(out)
                self.in_block, i = False, j + 2
                continue
            if self.in_raw:
                j = line.find('"""', i)
                if j == -1:
                    return "".join(out)
                self.in_raw, i = False, j + 3
                continue
            if line.startswith("//", i):
                break
            if line.startswith("/*", i):
                self.in_block, i = True, i + 2
                continue
            if line.startswith('"""', i):
                self.in_raw, i = True, i + 3
                out.append('""')
                continue
            c = line[i]
            if c == '"':
                j = i + 1
                while j < n:
                    if line[j] == "\\":
                        j += 2
                        continue
                    if line[j] == '"':
                        break
                    j += 1
                out.append('""')
                i = j + 1
                continue
            if c == "'":
                m = re.match(r"'(?:\\.|[^'\\])+'", line[i:])
                if m:
                    out.append("''")
                    i += m.end()
                    continue
            out.append(c)
            i += 1
        return "".join(out)


def clean_doc(lines: list[str]) -> str:
    text = []
    for raw in lines:
        s = raw.strip()
        s = re.sub(r"^/\*\*+", "", s)
        s = re.sub(r"\*+/$", "", s)
        s = re.sub(r"^\*\s?", "", s)
        text.append(s.rstrip())
    while text and not text[0]:
        text.pop(0)
    while text and not text[-1]:
        text.pop()
    return "\n".join(text)


def decl_name(kind: str, rest: str) -> str:
    rest = rest.strip()
    if kind in ("class", "interface", "fun interface", "typealias"):
        m = re.match(r"(\w+)", rest)
        return m.group(1) if m else "?"
    if kind == "object":
        m = re.match(r"(\w+)", rest)
        return m.group(1) if m else "Companion"
    # fun / val / var: optional type params, optional receiver, then the name
    rest = re.sub(r"^<(?:[^<>]|<[^<>]*>)*>\s*", "", rest)
    m = re.match(r"(?:(?:[\w.?]|<(?:[^<>]|<[^<>]*>)*>|\([^()]*\)\s*->\s*[\w.?]+)+\.)?`?(\w+)`?", rest)
    return m.group(1) if m else "?"


def cut_signature(code_lines: list[str], raw_lines: list[str], is_type: bool) -> str:
    """Raw source of the declaration up to (not including) its body or initializer."""
    depth_paren = depth_angle = 0
    kept: list[str] = []
    for code, raw in zip(code_lines, raw_lines):
        cut_at = None
        for idx, ch in enumerate(code):
            if ch == "(":
                depth_paren += 1
            elif ch == ")":
                depth_paren -= 1
            elif ch == "<":
                depth_angle += 1
            elif ch == ">" and depth_angle and not code[idx - 1:idx] == "-":
                depth_angle -= 1
            elif depth_paren == 0 and ch == "{":
                cut_at = idx
                break
            elif (depth_paren == 0 and ch == "=" and not is_type
                  and code[idx + 1:idx + 2] not in ("=", ">") and code[idx - 1:idx] not in ("!", "<", ">", "=")):
                cut_at = idx
                break
        if cut_at is not None:
            # Map the cut column back onto the raw line by trimming the code tail.
            prefix = code[:cut_at].rstrip()
            kept.append(raw[: len(raw) - len(raw.lstrip())] + prefix.lstrip() if prefix.strip() else "")
            break
        kept.append(raw.rstrip())
    while kept and not kept[-1].strip():
        kept.pop()
    # Dedent to the first line's indentation.
    if not kept:
        return ""
    indent = len(kept[0]) - len(kept[0].lstrip())
    return "\n".join(line[indent:] if line[:indent].strip() == "" else line.strip() for line in kept)


def parse_file(module: str, root: Path, path: Path) -> list[Decl]:
    rel = path.relative_to(root).as_posix()
    raw_lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
    stripper = Stripper()
    code_lines: list[str] = []
    docs_at: dict[int, list[str]] = {}
    pending_doc: list[str] | None = None
    doc_start = -1
    for idx, raw in enumerate(raw_lines):
        stripped_raw = raw.strip()
        if pending_doc is not None:
            pending_doc.append(raw)
            code_lines.append("")
            if "*/" in stripped_raw:
                docs_at[idx] = pending_doc
                pending_doc = None
            continue
        if not stripper.in_block and not stripper.in_raw and stripped_raw.startswith("/**"):
            pending_doc = [raw]
            doc_start = idx
            code_lines.append("")
            if stripped_raw.endswith("*/") and len(stripped_raw) > 4:
                docs_at[idx] = pending_doc
                pending_doc = None
            continue
        code_lines.append(stripper.strip(raw))
    del doc_start

    package = ""
    for code in code_lines:
        m = re.match(r"\s*package\s+([\w.]+)", code)
        if m:
            package = m.group(1)
            break

    out: list[Decl] = []
    # stack entries: (is_type_scope, visible, name)
    stack: list[tuple[bool, bool, str]] = []
    last_doc: list[str] | None = None
    last_doc_line = -10
    held_annotations: list[str] = []
    i = 0
    n = len(code_lines)
    while i < n:
        code = code_lines[i]
        if i in docs_at:
            last_doc, last_doc_line = docs_at[i], i
            i += 1
            continue
        if not code.strip():
            i += 1
            continue
        if STANDALONE_ANN_RE.match(code):
            held_annotations.extend(re.findall(ANNOTATION, code))
            i += 1
            continue
        m = DECL_RE.match(code)
        in_api_scope = all(entry[0] and entry[1] for entry in stack)
        if m and in_api_scope:
            kind = re.sub(r"\s+", " ", m.group("kind"))
            mods = m.group("mods").split()
            name = decl_name(kind, m.group("rest"))
            is_type = kind in TYPE_KINDS
            visible = not ({"private", "internal"} & set(mods))
            # Gather the declaration's lines: until parens close and a body/initializer/end.
            j, depth = i, 0
            while True:
                depth += code_lines[j].count("(") - code_lines[j].count(")")
                nxt = code_lines[j + 1].strip() if j + 1 < n else ""
                ends_here = depth <= 0 and (
                    "{" in code_lines[j] or "=" in code_lines[j]
                    or not nxt.startswith((":", "where", ")", "->", ".", "?", ",")))
                if ends_here or j + 1 >= n or j - i > 60:
                    break
                j += 1
            signature = cut_signature(code_lines[i:j + 1], raw_lines[i:j + 1], is_type)
            ann = held_annotations + re.findall(ANNOTATION, m.group("ann"))
            doc = clean_doc(last_doc) if last_doc is not None and last_doc_line >= i - 1 - len(held_annotations) else ""
            if visible and "override" not in mods and not name.startswith("_"):
                out.append(Decl(module, rel, package, [e[2] for e in stack], kind, name, signature, doc, ann))
            # Walk braces over the declaration's own lines.
            opened = False
            paren = 0
            for line in code_lines[i:j + 1]:
                for ch in line:
                    if ch == "(":
                        paren += 1
                    elif ch == ")":
                        paren -= 1
                    elif ch == "{":
                        if is_type and paren == 0 and not opened:
                            stack.append((True, visible, name))
                            opened = True
                        else:
                            stack.append((False, False, ""))
                    elif ch == "}" and stack:
                        stack.pop()
            held_annotations, last_doc = [], None
            i = j + 1
            continue
        for ch in code:
            if ch == "{":
                stack.append((False, False, ""))
            elif ch == "}" and stack:
                stack.pop()
        held_annotations, last_doc = [], None
        i += 1
    return out


def git_head(repo: Path) -> tuple[str, str]:
    try:
        sha = subprocess.run(["git", "-C", str(repo), "rev-parse", "HEAD"], capture_output=True, text=True, check=True).stdout.strip()
        date = subprocess.run(["git", "-C", str(repo), "log", "-1", "--format=%cs"], capture_output=True, text=True, check=True).stdout.strip()
        return sha, date
    except (subprocess.CalledProcessError, FileNotFoundError):
        return "unknown", "unknown"


def sdk_version(repo: Path) -> str:
    props = repo / "gradle.properties"
    if props.is_file():
        m = re.search(r"^sdkVersion\s*=\s*(\S+)", props.read_text(), re.M)
        if m:
            return m.group(1)
    return "unknown"


def anchor(text: str) -> str:
    return re.sub(r"[^a-z0-9-]", "", text.lower().replace(" ", "-").replace(".", ""))


def render_module(module: str, blurb: str, decls: list[Decl], stamp: str) -> str:
    lines = [f"# Light SDK API: `{module}`", "", stamp, "", blurb, ""]
    by_file: dict[str, list[Decl]] = {}
    for d in decls:
        by_file.setdefault(d.path, []).append(d)
    lines.append("## Files")
    lines.append("")
    for path in sorted(by_file):
        names = ", ".join(f"`{d.name}`" for d in by_file[path] if not d.container)
        lines.append(f"- [{path}](#{anchor(path)}) — {names or '(members only)'}")
    lines.append("")
    for path in sorted(by_file):
        group = by_file[path]
        lines += [f"## {path}", "", f"Package `{group[0].package}`", ""]
        for d in group:
            level = "###" if not d.container else "####"
            lines.append(f"{level} `{d.qualified}` ({d.kind})")
            lines.append("")
            if d.annotations:
                lines.append("Annotations: " + ", ".join(f"`{a}`" for a in d.annotations))
                lines.append("")
            lines += ["```kotlin", d.signature or f"{d.kind} {d.name}", "```", ""]
            if d.doc:
                lines += [d.doc, ""]
    return "\n".join(lines).rstrip() + "\n"


def extract_rule_constants(plugin_file: Path) -> list[tuple[str, str]]:
    """Every `val NAME = setOf(...)` / `listOf(...)` / `mapOf(...)` in the plugin, verbatim."""
    raw = plugin_file.read_text(encoding="utf-8").splitlines()
    out: list[tuple[str, str]] = []
    i = 0
    while i < len(raw):
        m = re.match(r"\s*(?:(?:private|internal|const)\s+)*val\s+([A-Z][A-Z0-9_]+)\s*(?::[^=]+)?=\s*(setOf|listOf|mapOf)\b", raw[i])
        if m:
            # Count parentheses on string-stripped code: the pattern lists are
            # regex strings full of unbalanced "(" that must not end a block early.
            stripper = Stripper()
            depth, j, block, opened = 0, i, [], False
            while j < len(raw):
                block.append(raw[j])
                code = stripper.strip(raw[j])
                depth += code.count("(") - code.count(")")
                opened = opened or "(" in code
                if opened and depth <= 0:
                    break
                j += 1
            indent = len(block[0]) - len(block[0].lstrip())
            out.append((m.group(1), "\n".join(b[indent:] if b[:indent].strip() == "" else b for b in block)))
            i = j + 1
            continue
        i += 1
    return out


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("sdk", type=Path, help="path to a light-sdk checkout (lightphone/light-sdk)")
    ap.add_argument("--out", type=Path, default=Path(__file__).resolve().parent.parent / "references")
    args = ap.parse_args()
    repo: Path = args.sdk.resolve()
    if not (repo / "sdk").is_dir() or not (repo / "plugin").is_dir():
        print(f"{repo} does not look like a light-sdk checkout (needs sdk/ and plugin/)", file=sys.stderr)
        return 2
    license_file = repo / "LICENSE"
    if not license_file.is_file():
        print(f"{repo} has no LICENSE. The reference copies SDK material, so it has to ship "
              "with the SDK's license notice; nothing was written.", file=sys.stderr)
        return 2

    sha, date = git_head(repo)
    version = sdk_version(repo)
    stamp = (f"_Generated from `lightphone/light-sdk` @ `{sha[:12]}` ({date}), sdkVersion **{version}**. "
             "Do not edit by hand: rerun `scripts/generate.py`._")
    out: Path = args.out
    if out.exists():
        shutil.rmtree(out)
    (out / "api").mkdir(parents=True)

    all_decls: list[Decl] = []
    counts: dict[str, int] = {}
    for module, (src, blurb) in MODULES.items():
        base = repo / src
        decls: list[Decl] = []
        for path in sorted(base.rglob("*.kt")):
            decls.extend(parse_file(module, repo, path))
        counts[module] = len(decls)
        all_decls.extend(decls)
        (out / "api" / f"{module}.md").write_text(render_module(module, blurb, decls, stamp), encoding="utf-8")

    # Symbol index: one line per declaration, grep-friendly.
    index = ["# Light SDK symbol index", "", stamp, "",
             "One line per public declaration: `Qualified.name` kind — module — file. "
             "grep this file first, then open `api/<module>.md` at that file's section.", ""]
    for d in sorted(all_decls, key=lambda d: (d.qualified.lower(), d.module, d.path)):
        index.append(f"- `{d.qualified}` {d.kind} — {d.module} — `{d.path}`")
    (out / "index.md").write_text("\n".join(index) + "\n", encoding="utf-8")

    # Toolchain rules, verbatim from the plugin.
    plugin_kt = repo / "plugin/src/main/kotlin/com/thelightphone/plugin/LightSdkPlugin.kt"
    allow = repo / "plugin/src/main/resources/com/thelightphone/plugin/allowed-dependencies.txt"
    rules = ["# Build-plugin rules (verbatim)", "", stamp, "",
             "These are the constants the `com.thelightphone.light-sdk` Gradle plugin enforces at build time, "
             "copied from source. When this file and `lp3-tool-dev/references/sdk-facts.md` disagree, "
             "this file is the newer evidence; re-verify and update the facts file.", ""]
    if plugin_kt.is_file():
        rules += [f"Source: `{plugin_kt.relative_to(repo).as_posix()}`", ""]
        for name, block in extract_rule_constants(plugin_kt):
            rules += [f"## {name}", "", "```kotlin", block, "```", ""]
    if allow.is_file():
        rules += ["## allowed-dependencies.txt", "", f"Source: `{allow.relative_to(repo).as_posix()}`", "",
                  "```text", allow.read_text(encoding="utf-8").rstrip(), "```", ""]
    (out / "toolchain-rules.md").write_text("\n".join(rules), encoding="utf-8")

    # Official docs and examples, copied.
    docs_out = out / "docs"
    for md in sorted((repo / "docs").rglob("*.md")):
        target = docs_out / md.relative_to(repo / "docs")
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(f"{stamp}\n\n" + md.read_text(encoding="utf-8"), encoding="utf-8")
    primitives = repo / "sdk/client/README.md"
    if primitives.is_file():
        docs_out.mkdir(parents=True, exist_ok=True)
        (docs_out / "client-primitives.md").write_text(f"{stamp}\n\n" + primitives.read_text(encoding="utf-8"), encoding="utf-8")
    examples = ["# Examples in the SDK repo", "", stamp, "",
                "Working tools to clone from. Each lists its Kotlin sources so you can open the closest one.", ""]
    ex_root = repo / "examples"
    if (ex_root / "README.md").is_file():
        examples += [ex_root.joinpath("README.md").read_text(encoding="utf-8").strip(), ""]
    for ex in sorted(p for p in ex_root.iterdir() if p.is_dir()) if ex_root.is_dir() else []:
        files = sorted(f.relative_to(repo).as_posix() for f in ex.rglob("*") if f.suffix in (".kt", ".toml") and "/build/" not in f.as_posix())
        examples += [f"## {ex.name}", ""] + [f"- `{f}`" for f in files] + [""]
    (out / "examples.md").write_text("\n".join(examples), encoding="utf-8")

    # The SDK's license notice travels with everything copied from it.
    shutil.copyfile(license_file, out / "LICENSE")
    (out / "VERSION").write_text(f"sdkVersion={version}\ncommit={sha}\ndate={date}\n", encoding="utf-8")
    total = sum(counts.values())
    print(f"sdkVersion {version} @ {sha[:12]} ({date}): {total} declarations "
          + ", ".join(f"{k}={v}" for k, v in counts.items()) + f" -> {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
