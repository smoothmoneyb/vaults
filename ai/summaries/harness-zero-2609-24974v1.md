---
title: "Harness-Zero: Harness Distillation via Agent-as-Harness (v1)"
created: 2026-12-05
updated: 2026-12-07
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

Reviewing every proposal does not mean unlimited corrections: during SpreadsheetBench and AppWorld trajectory collection, the reviewer is allowed at most **5, 3 or 1 replacements per trial**, depending on the collection setting; USPTO consistently uses a limit of **5**. These are replacement budgets, not limits on how many proposals are reviewed (review-protocol appendix).

Training uses 487 SpreadsheetBench trajectories, 282 AppWorld trajectories, and 500 USPTO trajectories. SpreadsheetBench and AppWorld retain successful, exception-free runs; USPTO retains successes and failures. Private-review strings cause trajectory rejection, and detected reviewer-perspective reasoning is masked from the training loss. The appendix specifies LoRA rank 32, a 65,536-token sequence limit, seed 42, and separate training per domain.

## Results

**All results below are reported by the paper's authors, not independently reproduced here.** SpreadsheetBench Verified uses 100 held-out tasks from 400; AppWorld uses 168 held-out `test_normal` tasks grouped into 56 scenarios; USPTO uses a disjoint 100-task test split after 500 training tasks. SpreadsheetBench and USPTO report single-run pass@1 (task success); AppWorld reports scenario goal completion, a different metric.

**Distillation of Qwen3.5-9B (main Table 2):**

- **SpreadsheetBench:** base with minimal harness **31.0%**; base with evolved harness **39.0%**; distilled model with minimal harness **44.0%**.
- **AppWorld:** **26.8% → 48.2% → 58.9%**, in the same order.
- **USPTO retrosynthesis:** **12.0% → 38.0% → 30.0%**. Distillation improves the base but does not recover the full evolved-harness result here.
- **Equal-weight macro-average across domains:** **23.3% → 41.7% → 44.3%**. The distilled result is 21.0 percentage points above the base and 2.6 points above the base with its evolved harness attached. This is not a pooled success rate over interchangeable tasks.

**Training-free review (Table 1):** across six model–benchmark settings, guided agent-as-harness averages **81.1%**, versus **78.1%** with the evolved code harness, **68.6%** with the minimal harness, and **69.2%** with unguided review. The code harness was evolved on **Qwen3.5-9B and reused on the frontier models**, not separately re-evolved for each. These are **single-run evaluations**, not averages over repeated runs. Guided review does not win every setting: on AppWorld, DeepSeek-V4-Pro scores **89.3%** with review versus **91.1%** with the evolved code harness; GPT-5.6 Sol already scores **96.4%** without either addition.

**What “unguided” means:** the empty-reference condition removes the evolved domain components, not the review protocol or ordinary task context. The shared protocol supplies the student system prompt and task, the current proposal, accepted history and tool observations, and instructions to catch missed requirements, unsupported conclusions, premature completion and missing inspection or verification. Full guidance adds a failure-derived reference library, action recipes, domain workflows and automatically triggered checks—for example, preserving spreadsheet example cells, complete pagination and mutation readback, or chemical candidate enumeration and validation. Thus the reported comparison is not simply a vague second opinion versus a short generic quality rubric (review-protocol and harness-adaptation appendices).

**Supervision ablation on USPTO (Table 3):** the distilled student scores **30.0%** after harness-guided review, versus **12.0%** from direct teacher rollouts, **3.0%** from teacher rollouts under the evolved harness, **12.0%** from student rollouts under that harness, **11.0%** from unguided review, and **15.0%** from review given oracle answers. Plain GPT-5.6 Sol teacher rollouts under the target harness succeed on **52.0%** of collection tasks yet leave the trained student at its **12.0%** base result, so tool mismatch alone does not explain the alternatives' failures. The authors credit starting from the student's own trajectory and correcting it in its current state and target action space. Oracle-assisted collection succeeds on **98.6%** of training tasks, versus **59.4%** with harness guidance, yet transfers worse. A successful teacher run is not necessarily useful student training data. These distillation controls for stronger-teacher supervision are tested **only on USPTO**, not on the other two domains.

**Behavior recovery (Table 4):** the authors report a mean **82.3%** recovery over 28 selected harness-exclusive patterns. Examples include inspection before editing, preserving existing data, molecular validation, pagination, and mutation readback. Recovery is uneven: AppWorld complete pagination is **21/53 (40%)** and mutation readback **6/12 (50%)**. These are behavior-detector results, not correctness or safety guarantees; the base model's 0% on the selected support tasks is true by construction.

## Limitations

- **My assessment — single-study evidence:** the retained source is a preprint. Independent replication is not established by this ingest. The reported experiments use a single training seed and single-run task metrics; the tables do not report confidence intervals or multi-seed variability. The 2.6-point macro-average advantage over the attached evolved harness should not be treated as statistically established superiority.
- **My assessment — limited portability demonstrated:** weight training covers one base model, three domains, and a fixed deployment harness. Each domain is trained separately. The results do not establish cross-domain retention in one model, transfer to Hermes, clinical performance, or universal superiority of minimal harnesses. The training-free comparison reuses a Qwen3.5-9B-evolved code harness rather than separately optimizing it for each frontier model. The general-purpose-harness baselines in Table 2 do not rank those products generally.
- **My assessment — scope of the stronger-teacher control:** the alternative-supervision ablation tests whether stronger-teacher demonstrations explain the distillation gain **only on USPTO**. It does not establish the same control on SpreadsheetBench or AppWorld. Separately, the training-free review comparison uses the same model in both roles, so its gains cannot be attributed to a stronger supervising model.
- **Authors' limitation — reviewer capability matters:** on USPTO with Qwen3.6-35B-A3B playing both roles, guided review scores **36.0%**, below **48.0%** with the evolved code harness but above the **16.0%** minimal baseline. Unguided review scores **12.0%**. For DeepSeek-V4-Flash the corresponding scores are **57.0%**, **58.0%**, **33.0%**, and **32.3%**. Generic review can hurt, and weaker-model guided review can underperform enforced guidance without being worse than the minimal no-review baseline. **My qualification:** these experiments change the student and reviewer together; they do not isolate swapping a cheaper reviewer onto a fixed stronger student.
- **Authors' limitation — review costs extra:** every proposal is reviewed. The appendix reports mean USPTO runtime of **237.2 seconds** versus **100.1 seconds** for the minimal harness, about **2.4×**; the reviewer overhead disappears after distillation. **My qualification:** this is a runtime measurement in that setting, not a general price multiplier.
- **Authors' limitation — incomplete internalization:** USPTO remains below its evolved-harness baseline. The authors suggest deeper domain knowledge may need more training coverage. Some mechanisms, including context management, cannot be fully expressed as ordinary student responses in the current design.
- **My assessment — behavior analysis is selected:** patterns come from enabled harness components and are retained only with at least ten support tasks. Matching a command pattern does not prove successful verification or causal improvement. The detectors and selected tasks are not an independent audit of all possible failures.
- **My verification limit — release status unverified:** v1 advertises `github.com/metaevo-ai/harness-zero` as its project repository, but the preserved text does not establish what code, datasets, or trained weights were actually released. Repository contents and weight availability were not checked; do not infer an available release from the link alone.

## How it connects

- [[concepts/agent-harnesses]] separates the external execution system from the model's learned behavior.
- [[concepts/agent-as-harness]] covers the pass-or-replace review loop and the difference between guided intervention and a generic second opinion.
- [[concepts/harness-distillation]] covers transfer into model weights, including why demonstrations must use the deployment action space.
- [[entities/my-second-brain-architecture]] is the local setup map, not corroboration of the paper's experimental results.

## Implications for my setup

**Untested experiment, not an evidence-backed upgrade:** a short generic rubric for source support, missing requirements and verification evidence is closer to the paper's **empty-reference review control** than to its successful full-guidance condition. The shared review prompt already includes these kinds of criteria; empty-reference review averages **69.2% versus 68.6% without review**, with some regressions. My proposed rubric is not an identical prompt or a separately tested condition, so these figures neither prove its benefit nor establish its exact expected effect. The original suggestion overstated how closely a short rubric resembles the intervention responsible for the large reported gains.

**More faithful research hypothesis:** give a capable reviewer relevant, failure-derived procedures from actual task rules and skills, concrete checking recipes and the evidence needed to apply them—not just category labels such as “verify.” Even that is not demonstrated to improve Hermes. Inference-time review here uses GPT-5.6 Sol or DeepSeek-V4-Pro in both roles; the weaker-model experiments warn against assuming a small reviewer is sufficient. Compare any proposed reviewer with no review, counting corrected errors, introduced errors and latency. A final-answer-only reviewer is a separate, untested extrapolation: the paper reviews every proposed action before execution, and a later text check cannot prevent an action that already executed.

The [[entities/my-second-brain-architecture|setup page]] describes external skills and rule files; improving or reusing those files is harness engineering, **not** the weight-training stage of Harness-Zero. There is no basis here to remove approval gates, executable validators, immutable sources, or readback requirements. Any proposed reviewer should be tested for benefit, latency, and harmful edits before changing the live setup; this ingest changes knowledge pages only.
