---
title: Agent harnesses
created: 2026-12-05
updated: 2026-12-08
type: concept
tags: [agent, architecture]
sources: [raw/papers/2609.24974v1.md]
confidence: medium
---

# Agent harnesses

## Definition

An **agent harness** is the external system that mediates interaction between a model and its environment: available tools, the execution loop, context and state handling, and supporting instructions or persistent material. Its behavior is distinct from the model's learned parameters. Harness-Zero studies how to transfer some harness-induced behaviors into those parameters. ^[raw/papers/2609.24974v1.md]

## Supported knowledge

The paper's evolved harnesses organize guidance into four components: **tools** expose callable utilities; **middleware** checks or modifies the execution loop; **skills** describe reusable workflows; and **memory** records recurring failures and practices. These are the paper's implementation categories, not a universal standard for every agent framework. ^[raw/papers/2609.24974v1.md]

An external mechanism and a learned habit are not identical. A spreadsheet middleware guard can directly reject an output that overwrote pre-filled cells; a model can instead learn to preserve those cells and run a comparison before finishing. The second behavior can be demonstrated through ordinary tool actions, but a measured tendency to perform it is not the same guarantee as an enforced guard. ^[raw/papers/2609.24974v1.md]

Harness usefulness is model- and task-dependent in the authors' tests. For Qwen3.5-9B, their domain-evolved harness raises the reported three-domain macro-average from 23.3% to 41.7%, while their tested DeepAgents and Claude Code configurations score below the minimal baseline **on the macro-average**, not in every domain. On SpreadsheetBench, **DeepAgents scores 35.0% versus the minimal baseline's 31.0%, while Claude Code ties at 31.0%** (Table 2). This is evidence about those configurations, not a general ranking of the frameworks. Full experimental context is in [[summaries/harness-zero-2609-24974v1]]. ^[raw/papers/2609.24974v1.md]

The target harness in this study is minimal at the model-facing interface—one Bash `execute` tool—but still relies on a Linux sandbox, files, installed software, and optional single-level subagent delegation. The authors explicitly retain that target harness after training and note that some context-management mechanisms do not translate into ordinary student responses. “Harness distillation” therefore does not mean a model needs no execution infrastructure. ^[raw/papers/2609.24974v1.md]

## Open questions

Which components should remain deterministic controls rather than learned behaviors? How reliably do gains survive a different model, tool schema, or context-management policy? This paper motivates those questions but does not establish general answers or a safety case for removing controls. ^[raw/papers/2609.24974v1.md]

## Related topics

- [[concepts/agent-as-harness]] — interprets harness guidance through a separate reviewing agent.
- [[concepts/harness-distillation]] — transfers demonstrated behavior into model parameters.
- [[queries/scripts-tools-determinism-and-model-weights]] — foundational distinctions between scripts, tools, deterministic checks, model parameters and training.
- [[summaries/harness-zero-2609-24974v1]] — methods, results, and study limitations.
- [[entities/my-second-brain-architecture]] — local setup map for practical comparison, not evidence of experimental replication.

## Sources

- `raw/papers/2609.24974v1.md` — Harness-Zero v1, an arXiv preprint; sections Introduction, Method, Experiments, and the harness-adaptation appendix.
