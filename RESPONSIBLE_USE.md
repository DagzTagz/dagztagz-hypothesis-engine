# Responsible use

This is **DagzTagz Hypothesis Engine**, part of the public DagzTagz tool suite. It is community software, not an official xAI product.

**Intended use:** defensive research, authorized testing, and education only.

This file is a statement of intent. It does not change the repository license. It is not a field-of-use restriction, and it does not make the license non-OSI.

You remain free to use, copy, modify, and share this software under the repository's open-source license (MIT for Dagz-Scaffold, Apache License 2.0 for vesper-bind, vesper-runtime, and dagztagz-hypothesis-engine). The lists below describe intended use. They do not replace or narrow that license.

## What this software is for

- Checking coding-agent work you are authorized to run (Dagz-Scaffold)
- Binding and later verifying local evidence receipts (vesper-bind)
- Keeping signed local notes and snapshots on your own machine (vesper-runtime)
- Generating, criticizing, and sketching tests for scientific hypotheses on topics you are allowed to study (dagztagz-hypothesis-engine)
- Learning how those workflows work, including dry-run and fixtures that never call a model

## What is allowed

- Use on your own machine, your own repositories, and systems you own or have written permission to test
- Security research against this project that follows the repo's SECURITY.md (private report, no harm to other people, no live secrets in public issues)
- Teaching, auditing, and defensive review, including sharing findings with the authors through private channels
- Dry-run and fixture commands, which do not call a model or the network

## What is not allowed

- Using these tools to scan, access, or attack systems, accounts, or data you are not authorized to use
- Pointing a live coding agent at another person's machine, org, or repository without permission
- Using hypothesis output as a stand-in for certified lab protocols, weapons work, or any illegal activity
- Bypassing another person's safety controls, stealing credentials, or turning a fork into unauthorized attack automation
- Opening a public issue or post that includes a working exploit, a private key, or a live token

## Limits you should know

- A confirmation prompt, a system-prompt sentence, or this file cannot fully stop a general coding agent or a language model from being misused. That residual risk is real. Document it. Do not claim the tool is harmless.
- `--replay` and `--allow-harness-tmp` run local commands as you. They are off by default. Do not turn them on for evidence you have not read.
- Signing keys and scorer keys are only as separate as the operating-system accounts that hold them. Agents that share one account share one key.
- Live model calls use your account and your provider terms. This project does not pay that bill and does not send your data anywhere unless you choose a live path.

## Report misuse or a vulnerability

Prefer GitHub private vulnerability reporting (Security, then Advisories, then Report a vulnerability) on the repo in question. Details and the already published backup email are in SECURITY.md and in the Report Misuse draft.
