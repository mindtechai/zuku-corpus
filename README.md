# Zuku Corpus - Corpus First

**Source of truth for Zuku.ai. If it is not in this repo, it is not in Zuku.**

Zuku is a UK tax automation OS for OMBs / SMEs and their firms. It is NOT a Xero replacement. Xero / IRIS stay as ledger. It is NOT auto-filing. Human / accountant signs off.

## What this repo is

This repo stores the Corpus: HMRC manuals, legislation, tribunal decisions, DESNZ factors, VSME, PPN for OMB scope. Every answer in Zuku must be generated from a file in this repo. If no file is found, Zuku shows BLOCKED.

## What this repo is NOT

- It does NOT contain all HMRC manuals and all legislation. It contains OMB scope only, as defined below.
- It does NOT contain invented content. Every file must have a live source_url, and full text copied from that source, or be marked as PLACEHOLDER / FAILED / MISMATCHED.
- It does NOT claim 90% coverage. It claims: Corpus covers OMB scope as defined in this README, completely, versioned. That claim is testable.

## Version rule - NON-NEGOTIABLE

- NEVER use version: Nov 2026 or any invented month.
- Version = GOV.UK public-updated-at / updated date for that page, or legislation.gov.uk point-in-time date.
- Record in frontmatter: govuk_updated_at, section_updated_at, version_source.
- Example: VAT Notice 700/1 - govuk_updated_at: 2026-08-05
- Example: BIM47800 - public-updated-at: 2025-07-16, manual updated: 2026-08-04
- If page has no version label, say so in the file. Do not invent one.

## Title rule

- Use LIVE title, not brief title.
- Example: BIM47800 live title is "Specific deductions: use of home: contents", not "Homeworking". Record brief_title_mismatch if different.
- If brief title does not match live, mark as Title Mismatch, use live title, do not substitute another section.

## tax_years rule

- tax_years is NOT on the source page. Leave as TO_BE_CONFIRMED_BY_CHECKER until Proactive Consultancy confirms.
- Frontmatter: tax_years: [TO_BE_CONFIRMED_BY_CHECKER]
- checker_note must say: Tax years not on source page, to be confirmed by Proactive Consultancy.

## OMB Scope - IN SCOPE

- HMRC Manuals: BIM, CA, CTM, VAT Manuals / VAT Notices, ESM, SAM / SA, PAYE / NIC for OMBs
- Legislation: ITTOIA 2005, CTA 2010, CAA 2001, VATA 1994, ITEPA 2003, Finance Acts 2023, 2024, 2025
- Tribunal: FTT / UTT / Court of Appeal for OMB areas only: homeworking, travel, capital vs revenue, IR35, AIA plant
- DESNZ: Greenhouse Gas Factors 2024, 2025
- VSME: EFRAG VSME Basic + Comprehensive, PPN 006

## OUT OF SCOPE - WILL BLOCK IN APP

Trusts, Non-dom / Remittance, Large group transfer pricing, Oil & Gas, Banking surcharge, Patent Box detailed, Film / Creative detailed

## File format - every file must have

---
source_url: https://...
source_type: HMRC Manual / Legislation / VAT Notice / Tribunal / DESNZ / VSME
title: <live title>
version: <GOV.UK updated date, not invented>
govuk_updated_at: <date>
last_checked: 2026-11-27
tax_years: [TO_BE_CONFIRMED_BY_CHECKER]
status: Current / Placeholder / Mismatched / Failed / Contents Only
checker: Proactive Consultancy
---

Full text as on source on last_checked date. OMB summary ONLY from page text. No inference.

## How to push

1. Create GitHub repo zuku-corpus
2. Push this bundle: git init, git add ., git commit -m "Corpus first: 10-file audit, live titles, GOV.UK dates", git push
3. Raise PRs per batch. Proactive Consultancy is checker. Do not merge without checker approval.
4. Tag finance-act-2025 is release for 2025-26.

## Audit

See AUDIT_LOG.md for the 10-file live check on 2026-11-27. 4 OK, 2 Not verified, 2 Mismatched, 1 Title Mismatch + Contents only, 1 OK with caution.
