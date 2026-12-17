# Report

- Slug: u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68
- Title: The Cold-Email Subject Line Formula
- Entry fee: $0 (entry_fee null, re-verified via requirements API)
- Deadline: 2026-12-20T00:05:00Z (20 Dec 2026 07:05 WIB)
- Repo: https://github.com/kunala23/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68

## RULES summary

- Entrypoint: `main.py` (or `main.ts`) at repo root; writes one text to `/output/entry.txt`.
- Task: one reusable fill-in cold-email subject-line formula plus one filled example, under 40 words total.
- Gate: `/output/entry.txt` is UTF-8 text of 1 to 280 characters, not only white space; Valid 1/0.
- Judging: pairwise AI judge on practicality, specificity, reusability, and craft (in that order); blind rounds; top 10 paid from a $2 pool.

## Entry

```text
[Name] — how [peer company] [measurable result] without [costly pain]?
Example: Maya — how Loop cut ticket backlog 32% without hiring?
```

Four obvious slots (name, peer, measurable result, avoided pain); the example fills each slot exactly and reads at a glance.

## Local test

Ran `python3 -P -s main.py` (grader flags), then checked `/output/entry.txt`:

```text
chars 134 words 21 valid True under40 True
```

After a revision adding brief-level validation (word count, slots, example mirroring), retest gave the identical passing result.

Build-only: coordinator bundles transcripts and submits; this worker did not bundle, submit, pay, claim, comment, bet, or post anywhere.
