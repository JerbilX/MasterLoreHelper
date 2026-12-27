#!/usr/bin/env python3
import re
import subprocess
import sys
from pathlib import Path, PurePosixPath
from urllib.parse import unquote

REPO_ROOT = Path(__file__).resolve().parent.parent
ROOT_RESOLVED = REPO_ROOT.resolve()
SELF_FILES = {".github/workflows/check.yml", "scripts/check.py"}

FENCE_RE = re.compile(r"^ {0,3}(`{3,}|~{3,})")
INLINE_CODE_RE = re.compile(r"(`+)(.+?)\1")
LINK_RE = re.compile(r"!?\[[^\]]*\]\(\s*(<[^>]*>|(?:[^()\s]|\([^()\s]*\))+)(?:\s+(?:\"[^\"]*\"|'[^']*'|\([^)]*\)))?\s*\)")
REF_DEF_RE = re.compile(r"^ {0,3}\[([^\]^][^\]]*)\]:\s*(<[^>]*>|\S+)")
URI_SCHEME_RE = re.compile(r"^[A-Za-z][A-Za-z0-9+.-]*:")
PERSONAL_PATH_RE = re.compile(r"/home/[^/\s]+/")


def tracked_files():
    try:
        result = subprocess.run(
            ["git", "-C", str(REPO_ROOT), "ls-files", "-z"],
            check=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
        )
    except (OSError, subprocess.CalledProcessError) as exc:
        stderr = getattr(exc, "stderr", b"") or b""
        detail = stderr.decode("utf-8", errors="replace").strip() or str(exc)
        print(f"ERROR: no se pudieron listar los archivos versionados con git: {detail}", file=sys.stderr)
        sys.exit(2)
    return [path for path in result.stdout.decode("utf-8", errors="surrogateescape").split("\0") if path]


def normalize_target(raw):
    destination = raw.strip()
    if destination.startswith("<") and destination.endswith(">"):
        destination = destination[1:-1].strip()
    if not destination or destination.startswith("#") or destination.startswith("//"):
        return None
    if URI_SCHEME_RE.match(destination):
        return None
    destination = destination.split("#", 1)[0].split("?", 1)[0]
    if not destination:
        return None
    return unquote(destination)


def check_markdown_link(source_rel, line_number, raw_destination, errors):
    destination = normalize_target(raw_destination)
    if destination is None:
        return
    if destination.startswith("/"):
        candidate = REPO_ROOT / destination.lstrip("/")
    else:
        candidate = REPO_ROOT / PurePosixPath(source_rel).parent / destination
    try:
        resolved = candidate.resolve()
        resolved.relative_to(ROOT_RESOLVED)
    except (OSError, ValueError):
        errors.append(f"{source_rel}:{line_number}: enlace relativo fuera del repositorio: {destination}")
        return
    if not resolved.is_file():
        errors.append(f"{source_rel}:{line_number}: enlace relativo roto: {destination} (no existe el archivo)")


def check_markdown_file(rel, errors):
    path = REPO_ROOT / rel
    try:
        text = path.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as exc:
        errors.append(f"{rel}: no se pudo leer como UTF-8: {exc}")
        return
    fence = None
    for line_number, line in enumerate(text.splitlines(), 1):
        fence_match = FENCE_RE.match(line)
        if fence is not None:
            if (
                fence_match
                and fence_match.group(1)[0] == fence[0]
                and len(fence_match.group(1)) >= fence[1]
                and line[fence_match.end():].strip() == ""
            ):
                fence = None
            continue
        if fence_match:
            fence = (fence_match.group(1)[0], len(fence_match.group(1)))
            continue
        cleaned = INLINE_CODE_RE.sub("", line)
        for link in LINK_RE.finditer(cleaned):
            check_markdown_link(rel, line_number, link.group(1), errors)
        definition = REF_DEF_RE.match(cleaned)
        if definition:
            check_markdown_link(rel, line_number, definition.group(2), errors)


def check_tracked_files(files, errors):
    for rel in files:
        if ".master-lore-vault" in PurePosixPath(rel).parts:
            errors.append(f"{rel}: archivo prohibido versionado (.master-lore-vault)")
        path = REPO_ROOT / rel
        if not path.is_file() or rel in SELF_FILES:
            continue
        try:
            data = path.read_bytes()
        except OSError as exc:
            errors.append(f"{rel}: no se pudo leer: {exc}")
            continue
        if b"\0" in data:
            continue
        text = data.decode("utf-8", errors="replace")
        for line_number, line in enumerate(text.splitlines(), 1):
            for match in PERSONAL_PATH_RE.finditer(line):
                errors.append(f"{rel}:{line_number}: ruta personal prohibida: {match.group(0)}")


def main():
    errors = []
    files = tracked_files()
    check_tracked_files(files, errors)
    for rel in files:
        if rel.lower().endswith(".md") and (REPO_ROOT / rel).is_file():
            check_markdown_file(rel, errors)
    if errors:
        print(f"ERROR: se encontraron {len(errors)} problema(s):", file=sys.stderr)
        for error in errors:
            print(f" - {error}", file=sys.stderr)
        return 1
    print(f"OK: {len(files)} archivos versionados verificados.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
