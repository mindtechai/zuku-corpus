#!/usr/bin/env python3
"""CI check: every corpus file must have source_url, version, last_checked, status, checker.
Allows tax_years = TO_BE_CONFIRMED_BY_CHECKER. Fails if version is invented like 'Nov 2026' without GOV.UK source."""
import pathlib, re, sys
base = pathlib.Path(__file__).parent.parent / "corpus"
errors = []
files = list(base.rglob("*.md")) + list(base.rglob("*.json"))
for f in files:
    text = f.read_text(encoding="utf-8", errors="ignore")
    if "source_url" not in text:
        errors.append(f"{f}: missing source_url")
    if "version" not in text:
        errors.append(f"{f}: missing version")
    if "last_checked" not in text:
        errors.append(f"{f}: missing last_checked")
    if "status" not in text:
        errors.append(f"{f}: missing status")
    if "checker" not in text:
        errors.append(f"{f}: missing checker")
    # Block invented version Nov 2026 without GOV.UK source
    if re.search(r"version:\s*Nov 2026", text) and "version_source" not in text:
        errors.append(f"{f}: invented version Nov 2026 without version_source")
print(f"Checked {len(files)} files")
if errors:
    print("FAIL:")
    for e in errors:
        print(" -", e)
    sys.exit(1)
print("PASS: all files have required frontmatter")
