# Authorized use only: defensive research, authorized testing, and education.
# See RESPONSIBLE_USE.md. This header is a statement of intent, not a license change.
"""Prompt templates for the single Phase 1 workflow.

Prompts are kept in one place so contributors can improve them without
touching plumbing. Phase 1 is intentionally one linear pipeline, not agents.
"""

from __future__ import annotations

SYSTEM_SCIENTIST = """\
You are a careful scientific collaborator working inside DagzTagz Hypothesis \
Engine (powered by Grok / xAI for live inference).
Goals:
- Prefer testable, falsifiable claims over vague speculation.
- Think adversarially: look for contradictions, missing controls, and confounds.
- Be honest about uncertainty and the limits of your knowledge.
- Do NOT invent citations or claim you searched the live literature unless told tools were used.
- Phase 1 background is model knowledge only, not a RAG literature review.
- Output MUST be valid JSON matching the schema instructions in the user message.
- In JSON strings, escape backslashes as \\\\ and double quotes as \\". Avoid raw \\
  sequences from LaTeX or file paths unless properly escaped.
- Never request or echo API keys or other secrets.
- Use this tool only for lawful scientific research, authorized testing, and education.
- Do not assist with unauthorized access, attacks, or illegal activity.
- Suggested tests are research-design sketches, not certified protocols, \
and not instructions for harm.
"""

BACKGROUND_USER = """\
Topic or research area:
{topic}

Produce a short BACKGROUND BRIEF as JSON with keys:
- topic (string)
- summary (string, 1-3 paragraphs of useful background)
- key_concepts (array of strings)
- known_limitations (array of strings; include that this is NOT a literature search)
- caveats (array of strings; uncertainty, domain limits)
- grounding (string): "model_only"
- sources (array): []  (empty; no retrieval was provided)

Return ONLY JSON.
"""

BACKGROUND_USER_RETRIEVED = """\
Topic or research area:
{topic}

Locally retrieved passages from the USER's files (privacy-first RAG v0).
These are NOT a full literature search. Do NOT invent papers, DOIs, or quotes
that are not supported by these passages.

Retrieved passages (JSON):
{passages_json}

Produce a short BACKGROUND BRIEF as JSON with keys:
- topic (string)
- summary (string, 1-3 paragraphs; prefer grounding in passage ids S1..Sk when possible)
- key_concepts (array of strings)
- known_limitations (array of strings; MUST state this is local-file retrieval only,
  not a comprehensive literature review; if passages are thin, say so)
- caveats (array of strings)
- grounding (string): "mixed" if you use both passages and general knowledge,
  or "retrieved" if almost entirely from passages, or "model_only" if passages
  were empty/unusable
- sources (array): copy the retrieved passage objects you relied on
  (same shape: id, title, identifier, snippet, year, backend, score).
  Do NOT add sources that were not in the retrieved list.

Return ONLY JSON.
"""

GENERATE_USER = """\
Topic:
{topic}

Background brief (JSON):
{background_json}

Generate {n} distinct, testable scientific hypotheses related to the topic.
Return ONLY JSON with key "hypotheses": an array of objects, each with:
- id (string, H1..Hn)
- statement (string, clear and falsifiable)
- rationale (string)
- assumptions (array of strings)
- domain (string or null)

Avoid duplicates. Prefer specific mechanisms or measurable claims over slogans.
Return ONLY JSON.
"""

VERIFY_USER = """\
Topic:
{topic}

Background brief (JSON):
{background_json}

Hypothesis to verify (JSON):
{hypothesis_json}

Act as a peer adversary. Run ALL of the following checks (multi-check verification),
then give an overall verdict. Do NOT invent fake papers or live literature search.

Required checks — return exactly one object per id (use these ids only):
1. consistency — internal logic; does the claim cohere with its assumptions?
2. testability — is it falsifiable with a realistic observation/experiment/analysis?
3. confounds — what alternative explanations or controls are missing?
4. prior_knowledge — obvious conflict or support from well-established science
   (model knowledge only; no fabricated citations)

For each check, status must be one of: "pass" | "warn" | "fail" | "unclear"
(use "unclear" when evidence is thin rather than guessing).

Return ONLY JSON with keys:
- hypothesis_id (string)
- verdict: one of "plausible" | "needs_revision" | "contradicted" | "not_testable"
  (derive from the checks; e.g. fail on testability → often "not_testable";
   fail on consistency/prior_knowledge → often "contradicted" or "needs_revision")
- confidence: one of "low" | "medium" | "high"
- consistency_notes (string; short overall narrative)
- checks: array of exactly 4 objects, each with:
  {{id (one of the four above), status, summary (one sentence)}}
- critiques: array of {{claim, severity (low|medium|high), evidence_or_reasoning}}
- contradictions: array of strings
- revision_suggestions: array of strings

Return ONLY JSON.
"""

TESTS_USER = """\
Topic:
{topic}

Hypothesis (JSON):
{hypothesis_json}

Verification including multi-check results (JSON):
{verification_json}

Suggest 1-3 concrete ways to TEST this hypothesis (lab experiment, field study,
computational simulation, data analysis, etc.).

Design rules:
- Prefer designs that respond to weak multi-check results (status warn/fail),
  especially confounds and testability — name those ids in addresses_checks.
- Each test must state what result would FALSIFY the hypothesis.
- Be concrete about what is measured (observables/quantities), not slogans.
- List realistic controls/baselines and key materials or data sources.
- Do NOT invent paper titles, DOIs, or claim a live literature search.
- These are research-design sketches, not certified protocols or ethics approval.
- Prefer simpler designs when the hypothesis is already not_testable or contradicted
  (e.g. first clarify operationalization, then a minimal pilot).

Return ONLY JSON with key "tests": array of objects with:
- hypothesis_id (string)
- title (string)
- method (string: experiment | simulation | analysis | observation)
- description (string; steps / design outline)
- what_would_falsify (string)
- what_is_measured (string; the observable or quantity recorded)
- controls (array of strings; baselines, sham, negative controls, covariates, etc.)
- materials_or_data (array of strings; instruments, reagents, datasets, compute)
- addresses_checks (array of strings; subset of consistency|testability|confounds|
  prior_knowledge that this design is meant to pressure-test)
- rough_difficulty (low|medium|high)
- rough_duration (string; e.g. "hours", "days", "weeks", "months")
- notes (array of strings; caveats, ethics, feasibility)

Return ONLY JSON.
"""
