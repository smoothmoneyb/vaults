---
title: Harness distillation
created: 2026-12-05
updated: 2026-12-07
type: concept
tags: [agent, training, fine-tuning]
sources: [raw/papers/2609.24974v1.md]
confidence: medium
---

# Harness distillation

## Definition

**Harness distillation** transfers behaviors induced by a specialized external harness into a model's parameters, so the gains can persist under a fixed target harness after the specialized harness is removed. In Harness-Zero, a temporary [[concepts/agent-as-harness|reviewing agent]] translates guidance into student-compatible demonstrations, followed by supervised fine-tuning. Keeping guidance in a skill file or consulting a reviewer only at inference time is not weight distillation. ^[raw/papers/2609.24974v1.md]

## Supported mechanism

Direct imitation can fail when training trajectories call tools that the deployment harness lacks. Harness-Zero instead runs the student under the target harness during collection, reviews its proposals, and executes accepted corrections through that same interface. A private tool implementation becomes a recipe for building an equivalent Bash or Python action; a private guard becomes an explicit check the student can perform. ^[raw/papers/2609.24974v1.md]

The authors train on accepted responses, including unchanged proposals and replacements, while filtering private-review leakage and masking detected reviewer-perspective reasoning. Each domain receives separate LoRA fine-tuning of Qwen3.5-9B. At deployment the target harness remains, but the evolved harness, private reference library, and reviewer are absent. The study does not demonstrate one shared checkpoint retaining all three domains. ^[raw/papers/2609.24974v1.md]

## Evidence and its limits

The authors report that the distilled models' three-domain macro-average rises from 23.3% for the base model under the minimal harness to 44.3%, compared with 41.7% for the base model with the evolved harness still attached. USPTO is an important exception: distillation reaches 30.0%, better than the 12.0% base but below 38.0% with the evolved harness. These are preprint results with no independent replication established here. See [[summaries/harness-zero-2609-24974v1]] for task definitions and limitations. ^[raw/papers/2609.24974v1.md]

On the USPTO supervision ablation, teacher rollouts collected under the evolved harness yield only 3.0% test success after distillation under the minimal harness; the authors observe attempts to call unavailable tools. Guided, target-compatible review yields 30.0%. Oracle-answer review achieves 98.6% collection success but only 15.0% distilled test success, illustrating that collection success and useful supervision are different objectives. ^[raw/papers/2609.24974v1.md]

Tool compatibility is not the whole explanation: plain **GPT-5.6 Sol teacher rollouts under the target harness** succeed on **52.0%** of collection tasks yet leave the distilled student at its **12.0%** base test result (Table 3). The authors credit starting from the **student's own trajectory** and translating guidance into corrections compatible with its current state and target action space, rather than simply imitating a stronger teacher's independently generated run. These alternative-supervision controls address the stronger-teacher explanation **only on USPTO**; the paper does not repeat them on the other two domains. ^[raw/papers/2609.24974v1.md]

Behavior detectors show an average 82.3% recovery across 28 selected harness-exclusive patterns. Their support tasks were chosen where the base performs the behavior with the evolved harness and not without it, so the base's 0% on those tasks is by construction. Recovery measures the occurrence of selected behavior, not complete task correctness or an enforceable safety property. ^[raw/papers/2609.24974v1.md]

## Open questions

Can one model accumulate gains from many domain harnesses without interference? How much deeper domain knowledge transfers with more data? Which execution, context, and safety mechanisms cannot or should not be internalized? The authors propose broader accumulation as future work and acknowledge incomplete transfer of domain knowledge and some context-management mechanisms. ^[raw/papers/2609.24974v1.md]

## Related topics

- [[concepts/agent-harnesses]] — what remains external before and after training.
- [[concepts/agent-as-harness]] — produces target-compatible corrected trajectories.
- [[summaries/harness-zero-2609-24974v1]] — complete study summary and implications.

## Sources

- `raw/papers/2609.24974v1.md` — Harness-Zero v1, an arXiv preprint; Method, distillation and supervision experiments, and training configuration.
