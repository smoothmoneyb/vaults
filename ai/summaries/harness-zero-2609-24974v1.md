---
title: "Harness-Zero: Harness Distillation via Agent-as-Harness (v1)"
created: 2026-12-05
updated: 2026-12-05
type: summary
tags: [agent, training, fine-tuning, evaluation]
sources: [raw/papers/2609.24974v1.md]
confidence: medium
---

# Harness-Zero: Harness Distillation via Agent-as-Harness (v1)

## Citation

Haoran Ye, Yuxing Lu, Haonan Dong, Zhaochen Su, and Guojie Song (2026). *Harness-Zero: Harness Distillation via Agent-as-Harness*. [arXiv:2609.24974v1](https://arxiv.org/abs/2609.24974v1). Treated here as an arXiv preprint, not peer-reviewed evidence. This summary covers only the preserved v1 source at `raw/papers/2609.24974v1.md` and its methods appendix; later versions and independent replications were not checked.

## In plain English

An agent's harness is the software, tools, skills, and rules around its model. The authors use a second agent to turn a specialized harness's guidance into corrections the first agent can actually execute, then train the first model on those corrected runs. The trained model retains substantial gains without the specialized harness or reviewer—but still needs the basic harness used during training.

## Problem

A specialized harness can improve an agent without improving the underlying model. Keeping many specialized harnesses at deployment creates routing and maintenance burdens, while simply copying their successful runs can teach actions that do not exist in the deployment environment. The target is therefore **transfer of behavior across harness interfaces**, not elimination of every tool or safety control.

## Method

1. **Evolve a domain harness.** Starting from failures on training tasks, Kimi K3 under Kimi Code develops tools, middleware (software that checks or changes the execution loop), skills, and memory over three rounds. The base student is Qwen3.5-9B.
2. **Adapt its guidance for a reviewer.** The evolved harness becomes a private reference library. Tools become recipes for constructing equivalent actions; middleware becomes review checks; skills and memory become criteria for recognizing and correcting mistakes.
3. **Review before execution.** The student proposes a response under a fixed mini-SWE-agent-style harness. A harnessing agent either passes it or supplies a complete, minimally changed replacement in the student's own action space. Only the accepted response is executed and enters the student's history. The reviewer sees that history and its private guidance, not the sandbox directly or hidden answers; extra evidence must be obtained through an accepted student action.
4. **Train and remove the reviewer.** LoRA supervised fine-tuning (a smaller parameter update trained to imitate the accepted responses) runs for two epochs. At deployment, only the trained student and the fixed target harness remain. **Each domain gets its own trained model; the experiments do not demonstrate one shared model absorbing all three harnesses.**

The target model-facing interface is one Bash `execute` tool, but its Linux sandbox also provides files, installed software, and an optional single-level delegation CLI. This is not a tool-free model. The distillation reviewer is GPT-5.6 Sol. In the separate training-free experiments, GPT-5.6 Sol or DeepSeek-V4-Pro fills both student and reviewer roles, so those comparisons do not introduce a stronger model as reviewer.

Training uses 487 SpreadsheetBench trajectories, 282 AppWorld trajectories, and 500 USPTO trajectories. SpreadsheetBench and AppWorld retain successful, exception-free runs; USPTO retains successes and failures. Private-review strings cause trajectory rejection, and detected reviewer-perspective reasoning is masked from the training loss. The appendix specifies LoRA rank 32, a 65,536-token sequence limit, seed 42, and separate training per domain.

## Results

**All results below are reported by the paper's authors, not independently reproduced here.** SpreadsheetBench Verified uses 100 held-out tasks from 400; AppWorld uses 168 held-out `test_normal` tasks grouped into 56 scenarios; USPTO uses a disjoint 100-task test split after 500 training tasks. SpreadsheetBench and USPTO report single-run pass@1 (task success); AppWorld reports scenario goal completion, a different metric.

**Distillation of Qwen3.5-9B (main Table 2):**

- **SpreadsheetBench:** base with minimal harness **31.0%**; base with evolved harness **39.0%**; distilled model with minimal harness **44.0%**.
- **AppWorld:** **26.8% → 48.2% → 58.9%**, in the same order.
- **USPTO retrosynthesis:** **12.0% → 38.0% → 30.0%**. Distillation improves the base but does not recover the full evolved-harness result here.
- **Equal-weight macro-average across domains:** **23.3% → 41.7% → 44.3%**. The distilled result is 21.0 percentage points above the base and 2.6 points above the base with its evolved harness attached. This is not a pooled success rate over interchangeable tasks.

**Training-free review (Table 1):** across six model–benchmark settings, guided agent-as-harness averages **81.1%**, versus **78.1%** with the evolved code harness, **68.6%** with the minimal harness, and **69.2%** with unguided review. Guided review does not win every setting: on AppWorld, DeepSeek-V4-Pro scores **89.3%** with review versus **91.1%** with the evolved code harness; GPT-5.6 Sol already scores **96.4%** without either addition.

**Supervision ablation on USPTO (Table 3):** the distilled student scores **30.0%** after harness-guided review, versus **12.0%** from direct teacher rollouts, **3.0%** from teacher rollouts under the evolved harness, **12.0%** from student rollouts under that harness, **11.0%** from unguided review, and **15.0%** from review given oracle answers. Oracle-assisted collection succeeds on **98.6%** of training tasks, versus **59.4%** with harness guidance, yet transfers worse. A successful teacher run is not necessarily useful student training data.

**Behavior recovery (Table 4):** the authors report a mean **82.3%** recovery over 28 selected harness-exclusive patterns. Examples include inspection before editing, preserving existing data, molecular validation, pagination, and mutation readback. Recovery is uneven: AppWorld complete pagination is **21/53 (40%)** and mutation readback **6/12 (50%)**. These are behavior-detector results, not correctness or safety guarantees; the base model's 0% on the selected support tasks is true by construction.

## Limitations

- **Single-study evidence:** the retained source is a preprint. Independent replication is not established by this ingest. The reported experiments use a single training seed and single-run task metrics; the tables do not report confidence intervals or multi-seed variability. The 2.6-point macro-average advantage over the attached evolved harness should not be treated as statistically established superiority.
- **Limited portability demonstrated:** weight training covers one base model, three domains, and a fixed deployment harness. Each domain is trained separately. The results do not establish cross-domain retention in one model, transfer to Hermes, clinical performance, or universal superiority of minimal harnesses. The weaker general-purpose-harness baselines in Table 2 do not rank those products generally.
- **Reviewer capability matters:** on USPTO with Qwen3.6-35B-A3B playing both roles, guided review scores **36.0%**, below **48.0%** with the evolved code harness. Unguided review scores **12.0%**, below the **16.0%** minimal baseline. Two agents are not automatically better than one.
- **Review costs extra:** every proposal is reviewed. The appendix reports mean USPTO runtime of **237.2 seconds** versus **100.1 seconds** for the minimal harness, about **2.4×**. This is a runtime measurement in that setting, not a general price multiplier; the reviewer overhead disappears after distillation.
- **Incomplete internalization:** USPTO remains below its evolved-harness baseline. The authors suggest deeper domain knowledge may need more training coverage. Some mechanisms, including context management, cannot be fully expressed as ordinary student responses in the current design.
- **Behavior analysis is selected:** patterns come from enabled harness components and are retained only with at least ten support tasks. Matching a command pattern does not prove successful verification or causal improvement. The detectors and selected tasks are not an independent audit of all possible failures.
- **Release status unverified:** v1 advertises `github.com/metaevo-ai/harness-zero` as its project repository, but the preserved text does not establish what code, datasets, or trained weights were actually released. Repository contents and weight availability were not checked; do not infer an available release from the link alone.

## How it connects

- [[concepts/agent-harnesses]] separates the external execution system from the model's learned behavior.
- [[concepts/agent-as-harness]] covers the pass-or-replace review loop and the difference between guided intervention and a generic second opinion.
- [[concepts/harness-distillation]] covers transfer into model weights, including why demonstrations must use the deployment action space.
- [[entities/my-second-brain-architecture]] is the local setup map, not corroboration of the paper's experimental results.

## Implications for my setup

**Possible upgrade, not implemented:** test a reviewer with a short, explicit rubric for source support, missing requirements, and verification evidence, rather than merely asking another model whether an answer looks good. This is an inference from the paper's guided-versus-unguided comparison, not a demonstrated Hermes result. A final-answer-only reviewer would test a narrower idea than this paper: it cannot stop an incorrect tool action that has already executed. The paper motivates checking consequential actions before execution as a separate design question.

The [[entities/my-second-brain-architecture|setup page]] describes external skills and rule files; improving or reusing those files is harness engineering, **not** the weight-training stage of Harness-Zero. There is no basis here to remove approval gates, executable validators, immutable sources, or readback requirements. Any proposed reviewer should be tested for benefit, latency, and harmful edits before changing the live setup; this ingest changes knowledge pages only.
