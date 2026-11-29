#!/usr/bin/env python3
"""Fetch legislation from legislation.gov.uk, save markdown with frontmatter.
Usage: python scripts/ingest-legislation.py --act ITTOIA --section 34
NEVER write legislation text from memory. Only from live fetch. If fetch fails, mark as Failed, do not invent.
"""
import argparse, sys
print("Stub - implement live fetch from legislation.gov.uk API. See README for frontmatter format.")
print("If fetch fails, create placeholder with status Failed, do not invent text.")
