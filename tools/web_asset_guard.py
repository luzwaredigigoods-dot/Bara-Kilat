#!/usr/bin/env python3
"""Prepare immutable web assets; refuse stale SRI or overwritten filenames."""
import argparse
import base64
import hashlib
import re
import subprocess
from html.parser import HTMLParser
from pathlib import Path, PurePosixPath
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parent.parent
ENTRY = ROOT / "index.html"
FINGERPRINT = re.compile(r"-(?:[0-9a-f]{7}|[0-9a-f]{16})(?=\.(?:css|js)$)")
VERSION = re.compile(r"-([0-9a-f]{16})(?=\.(?:css|js)$)")
TAGS = re.compile(r"<(?:link|script)\b[^>]*>", re.I)

def digest(data):
    return hashlib.sha256(data).hexdigest()[:16]

def integrity(data):
    return "sha384-" + base64.b64encode(hashlib.sha384(data).digest()).decode("ascii")

def attr(tag, name):
    m = re.search(r"\b" + re.escape(name) + r'\s*=\s*["\']([^"\']*)["\']', tag, re.I)
    return m.group(1) if m else None

def source_path(value):
    p = urlsplit(value)
    if p.scheme or p.netloc or p.query or p.fragment or p.path.startswith("/"):
        raise ValueError(f"Reference must be a local versioned asset: {value}")
    parts = PurePosixPath(p.path).parts
    if not parts or ".." in parts:
        raise ValueError(f"Unsafe path: {value}")
    path = ROOT.joinpath(*parts)
    if not path.resolve().is_relative_to(ROOT):
        raise ValueError(f"Outside site: {value}")
    return path

def ref_key(tag):
    if tag.lower().startswith("<link") and "stylesheet" in (attr(tag, "rel") or "").split():
        return "href"
    if tag.lower().startswith("<script") and attr(tag, "src"):
        return "src"
    return None

def prepare_or_check(prepare):
    html = ENTRY.read_text(encoding="utf-8")
    seen = []
    def process(m):
        tag = m.group()
        key = ref_key(tag)
        if not key:
            return tag
        rel = attr(tag, key)
        if not rel:
            raise ValueError(f"Missing {key}: {tag}")
        path = source_path(rel)
        canonical = source_path(FINGERPRINT.sub("", rel))
        content = canonical.read_bytes()
        version = digest(content)
        target = canonical.with_name(canonical.stem + "-" + version + canonical.suffix)
        expected = target.relative_to(ROOT).as_posix()
        sri = integrity(content)
        seen.append((key, expected))
        if prepare:
            if target.exists() and target.read_bytes() != content:
                raise ValueError(f"Immutable asset collision: {target.name}")
            if not target.exists():
                target.write_bytes(content)
            tag = re.sub(r"\b" + key + r'\s*=\s*["\'][^"\']*["\']', f'{key}="{expected}"', tag, count=1)
            if attr(tag, "integrity") is None:
                tag = tag[:-1] + f' integrity="{sri}">'
            else:
                tag = re.sub(r'\bintegrity\s*=\s*["\'][^"\']*["\']', f'integrity="{sri}"', tag, count=1)
        else:
            assert rel == expected, f"Stale or mutable asset reference: {rel}; run prepare"
            assert path.read_bytes() == content, f"Immutable asset differs: {rel}"
            assert attr(tag, "integrity") == sri, f"SRI mismatch: {rel}"
        print(f"OK {expected} {sri}")
        return tag
    new_html = TAGS.sub(process, html)
    assert sum(k == "href" for k, _ in seen) >= 2, "Expected both stylesheet links"
    assert sum(k == "src" for k, _ in seen) >= 2, "Expected both script links"
    assert "Content-Security-Policy" in new_html, "CSP missing"
    if prepare and new_html != html:
        ENTRY.write_text(new_html, encoding="utf-8", newline="\n")
    for p in list(ROOT.glob("*.*")) + list((ROOT / "assets").glob("*.*")):
        m = VERSION.search(p.name)
        if m and m.group(1) != digest(p.read_bytes()):
            raise ValueError(f"Immutable name doesn't match bytes: {p.name}")

def check_previous(previous):
    if not previous or previous == "0" * 40:
        return
    names = subprocess.check_output(["git", "ls-tree", "-r", "--name-only", previous], cwd=ROOT, text=True).splitlines()
    for rel in names:
        if FINGERPRINT.search(rel):
            path = source_path(rel)
            old = subprocess.check_output(["git", "show", previous + ":" + rel], cwd=ROOT)
            if not path.is_file() or path.read_bytes() != old:
                raise ValueError(f"Keep previously published immutable assets unchanged: {rel}")
    print("Previously published versioned assets preserved")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("action", choices=("prepare", "check"))
    parser.add_argument("--previous")
    args = parser.parse_args()
    prepare_or_check(args.action == "prepare")
    if args.action == "prepare":
        prepare_or_check(False)
    check_previous(args.previous)
