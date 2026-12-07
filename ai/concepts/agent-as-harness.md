---
title: Agent-as-harness
created: 2026-12-05
updated: 2026-12-07
type: concept
tags: [agent, architecture, evaluation]
sources: [raw/papers/2609.24974v1.md]
confidence: medium
---

# Agent-as-harness

## Definition

**Agent-as-harness** is Harness-Zero's way of applying specialized harness guidance through a separate reviewing agent. Before each proposed student response executes, the reviewer either passes it unchanged or supplies a complete replacement that uses the student's available actions. Unlike ordinary code-as-harness, it interprets reference guidance against the current trajectory rather than mounting the original specialized harness directly around the student. ^[raw/papers/2609.24974v1.md]

## Mechanism

The reviewer has a private reference harness adapted from the original tools, middleware, skills, and memory. It sees the student's accepted history and current unexecuted proposal, but cannot privately inspect the student sandbox or hidden task solutions. If it needs evidence, it must put an inspection or verification action into the accepted student response; the resulting observation then becomes visible to the student. ^[raw/papers/2609.24974v1.md]

The intervention policy is to make the smallest coherent correction, not replace the student with an unconstrained problem solver. Replacements are budgeted: at most **5, 3 or 1 per trial** in the SpreadsheetBench and AppWorld collection settings, and consistently **5** for USPTO. Every proposal is still reviewed; this cap limits replacements, not review calls. Only accepted responses and their observations enter the student's trajectory. Rejected proposals and private review exchanges remain outside it. This produces demonstrations usable for [[concepts/harness-distillation]] under the deployment interface. ^[raw/papers/2609.24974v1.md]

## What the study supports

In six training-free benchmark–model settings, the authors report 81.1% average performance with guided review, versus 78.1% with the evolved code harness and 69.2% with review given no evolved guidance. The code harness was evolved on **Qwen3.5-9B and reused on the frontier models**, rather than separately re-evolved for each. These are **single-run evaluations**, not averages over repeated runs. The same underlying model fills both student and reviewer roles in these experiments. The result supports the importance of usable procedural guidance in this setting; it does not show that merely adding another agent reliably helps. See [[summaries/harness-zero-2609-24974v1]] for metrics and exceptions. ^[raw/papers/2609.24974v1.md]

The minimal no-review baseline is 68.6%. “No evolved guidance” means an empty private reference library, not an absence of review instructions: the common protocol already calls for catching missed requirements, unsupported conclusions and missing verification. A generic quality checklist is therefore closer to this control than to the successful full-guidance condition, although a different checklist's effect is not measured. The latter condition also supplies domain-specific failure patterns, workflows, executable-action recipes and triggered checks. ^[raw/papers/2609.24974v1.md]

Reviewer capability and overhead limit the method. On USPTO, Qwen3.6-35B-A3B playing both roles scores 36.0% with guided review versus 48.0% with the evolved code harness; unguided review also falls below its minimal baseline. The reported mean USPTO runtime rises from 100.1 to 237.2 seconds with guided review. These are author-run measurements, not independently reproduced results. ^[raw/papers/2609.24974v1.md]

The weakest model's guided result still exceeds its 16.0% minimal baseline; it loses to the 48.0% enforced-harness baseline, not to every no-review condition. Because the capability experiments change the student and reviewer together, they are not a controlled test of a cheaper reviewer supervising a fixed stronger student. ^[raw/papers/2609.24974v1.md]

## Boundaries and open questions

A final-answer checker is not equivalent to the paper's loop: the latter can intervene before a tool changes the environment. **Practical inference:** reviewing only the final text cannot prevent a bad action that already executed. The paper's experiments do not establish the benefit of final-answer-only review in a conversational assistant. ^[raw/papers/2609.24974v1.md]

Selective review of risky steps could reduce overhead, but the authors leave selective invocation to future work. Whether a smaller reviewer is adequate, which checks should be deterministic, and how to evaluate harmful replacements remain deployment questions—not solved features demonstrated here. ^[raw/papers/2609.24974v1.md]

## Related topics

- [[concepts/agent-harnesses]] — the external system being interpreted and adapted.
- [[concepts/harness-distillation]] — the optional subsequent training stage; inference-time review alone does not change model weights.
- [[summaries/harness-zero-2609-24974v1]] — full paper summary and implications for Brian's setup.

## Sources

- `raw/papers/2609.24974v1.md` — Harness-Zero v1, an arXiv preprint; Method, review-protocol appendix, and additional analysis of agent-as-harness.
