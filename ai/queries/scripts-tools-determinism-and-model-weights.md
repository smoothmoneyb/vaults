---
title: Scripts, tools, determinism, and model weights
created: 2026-12-08
updated: 2026-12-08
type: query
tags: [agent, architecture, training, fine-tuning]
sources: [_archive/raw/articles/python-script-execution-2026-12-08.md, _archive/raw/articles/sqlite-deterministic-functions-2026-12-08.md, _archive/raw/articles/anthropic-building-effective-agents-2026-12-08.md, _archive/raw/articles/google-neural-network-parameters-2026-12-08.md, _archive/raw/articles/pytorch-optimizing-model-parameters-2026-12-08.md, _archive/raw/articles/google-language-models-2026-12-08.md, _archive/raw/articles/google-fine-tuning-distillation-prompts-2026-12-08.md, _archive/raw/articles/huggingface-lora-2026-12-08.md, _archive/raw/articles/google-model-tuning-methods-2026-12-08.md, _archive/raw/articles/rome-targeted-weight-editing-2026-12-08.md, _archive/raw/articles/pytorch-reproducibility-2026-12-08.md, raw/papers/2609.24974v1.md]
confidence: high
---

# Scripts, tools, determinism, and model weights

## Question

What is a script in an agent harness, what tools might a harness expose, does deterministic mean binary or unambiguous, what are model weights, and how are they changed?

## Scripts: runnable programs, not prose instructions

In this context, a **script** is a program, commonly saved as a text file, that a runtime executes. A Python script can be saved as a `.py` file and run by Python. Calling the runtime an *interpreter* means that it executes Python's language rules, not that it guesses the intent of an English request. Scripts can automate checks or workflows; they are not limited to a straight list of steps.[1] ^[_archive/raw/articles/python-script-execution-2026-12-08.md]

A script may call tools, external services, or an AI model. Therefore, **script** describes how a program is packaged or run; it does not promise deterministic behavior. **Illustrative example:** a file-reporting script might read an input folder, select matching filenames, sort them, and produce a report. Adding an AI classification call changes the workflow's dependencies without making it stop being a script.[1][2][3] ^[_archive/raw/articles/python-script-execution-2026-12-08.md] ^[_archive/raw/articles/sqlite-deterministic-functions-2026-12-08.md] ^[_archive/raw/articles/anthropic-building-effective-agents-2026-12-08.md]

## Tools: the agent's callable capabilities

A **tool** is a capability the harness makes available for the model to request; ordinary software implements the request and returns a result. There is no universal mandatory tool set. Anthropic describes the augmented language model in terms of retrieval, tools, and memory, with agents dynamically choosing their actions.[3] ^[_archive/raw/articles/anthropic-building-effective-agents-2026-12-08.md]

**Illustrative selection, not a specification for every harness:** file reading/search; file editing; a terminal or code runner; web retrieval or browser interaction; database or service APIs; and delegation or task-state helpers. These are examples of possible interfaces, not a claim that each is installed in Brian's setup. A minimal interface can expose only a general execution tool: Harness-Zero's target harness has one Bash `execute` tool backed by a sandbox and installed software.[3] ^[_archive/raw/articles/anthropic-building-effective-agents-2026-12-08.md] ^[raw/papers/2609.24974v1.md]

The harness is broader than its tools: it also handles the action/observation loop, context, permissions, and supporting instructions. See [[concepts/agent-harnesses]]. This separates a callable capability from the surrounding controls and from the model making the request.[3] ^[_archive/raw/articles/anthropic-building-effective-agents-2026-12-08.md] ^[raw/papers/2609.24974v1.md]

## Determinism: repeatability, not a yes/no output

A deterministic computation produces the same result from the same relevant inputs and starting state under the assumed execution conditions. **Binary** instead describes the number of possible outcomes. Sorting names can be deterministic while returning a list; a random yes/no choice is binary without being deterministic. Determinism also does not imply correctness: a buggy procedure can repeat the same mistake.[2] ^[_archive/raw/articles/sqlite-deterministic-functions-2026-12-08.md]

Code is not automatically deterministic. Randomness, changing database contents, the current time, remote service responses, or nondeterministic execution can change results. PyTorch explicitly distinguishes controlling randomness from selecting deterministic algorithms and cautions that reproducibility can differ across platforms and releases. All relevant dependencies matter, not just the visible function arguments.[2][11] ^[_archive/raw/articles/sqlite-deterministic-functions-2026-12-08.md] ^[_archive/raw/articles/pytorch-reproducibility-2026-12-08.md]

An explicit executable condition can enforce a defined rule without asking an LLM to interpret its intent. But **code-as-harness is not a synonym for an entirely deterministic system**: the paper's code harness also supplies skills and memory instructions to a model. Conversely, LLMs are software too, and token selection can choose the most likely token or sample from probabilities; model-based interpretation and computational determinism are different dimensions.[6] ^[_archive/raw/articles/google-language-models-2026-12-08.md] ^[raw/papers/2609.24974v1.md]

**Practical synthesis:** use executable checks where a requirement can be specified precisely, and separately evaluate judgment-based review. Neither repeating an outcome nor presenting a binary approval decision establishes that the underlying decision is correct. This is an engineering distinction, not evidence that any particular reviewer improves a real deployment.[2][3] ^[_archive/raw/articles/sqlite-deterministic-functions-2026-12-08.md] ^[_archive/raw/articles/anthropic-building-effective-agents-2026-12-08.md]

## Model weights: learned numbers inside the network

A neural network's **architecture** is its structure and computation. Its **weights** are learned numerical values that influence how signals are combined and transformed. Networks also have other learned parameters, such as biases; people often use *weights* informally for the learned parameter set. These numbers are not human-readable policy rules or a separate external memory file.[4][5] ^[_archive/raw/articles/google-neural-network-parameters-2026-12-08.md] ^[_archive/raw/articles/pytorch-optimizing-model-parameters-2026-12-08.md]

**Analogy, not literal neuroscience:** architecture is the layout of a mixing console and signal-processing chain; weights are its many adjustable settings; the prompt and retrieved material are inputs passing through it. The brain comparison is useful at this broad level, but artificial neurons and numerical parameters should not be mistaken for a biological brain.[4] ^[_archive/raw/articles/google-neural-network-parameters-2026-12-08.md]

During training, the model makes predictions; a **loss function** measures a training error; **backpropagation** computes gradients describing how parameters affect that error; and an **optimizer** applies updates. The cycle repeats across examples. Lower training loss is not by itself proof of reliable performance on new tasks, so evaluation remains separate.[5] ^[_archive/raw/articles/pytorch-optimizing-model-parameters-2026-12-08.md]

## Ways to change learned behavior through parameters

| Method | What changes and how | Important qualification |
|---|---|---|
| Pretraining | Broad training on large datasets establishes the base model's learned patterns and language-prediction behavior.[6] | This is initial large-scale learning, rather than adding instructions to the current prompt. ^[_archive/raw/articles/google-language-models-2026-12-08.md] |
| Supervised fine-tuning (SFT) | Further training on examples of the responses or task behavior wanted.[7][9] | The saved model parameters change; a task description alone is not this training step. ^[_archive/raw/articles/google-fine-tuning-distillation-prompts-2026-12-08.md] ^[_archive/raw/articles/google-model-tuning-methods-2026-12-08.md] |
| Reinforcement learning and preference tuning | Reward-driven updates, or training from chosen/rejected response pairs, favor desired outputs.[9] | These are related but distinct approaches: the documentation distinguishes pairwise preference optimization from reward-maximizing reinforcement learning. ^[_archive/raw/articles/google-model-tuning-methods-2026-12-08.md] |
| LoRA / adapters | Train a smaller additional parameter set while keeping the original base weights frozen.[8] | Effective model behavior changes when the adapter is loaded; LoRA updates can also be merged into the base. This is an efficient training method, not an independent learning objective. ^[_archive/raw/articles/huggingface-lora-2026-12-08.md] |
| Distillation | Train a student using guidance or outputs from a teacher.[7] | It can use SFT. In Harness-Zero, accepted reviewed trajectories supply the demonstrations; merely running a reviewer is not distillation. ^[_archive/raw/articles/google-fine-tuning-distillation-prompts-2026-12-08.md] ^[raw/papers/2609.24974v1.md] |
| Targeted model editing | Research methods such as ROME make localized parameter changes aimed at specific factual associations.[10] | This is not equivalent to editing a clean, human-readable fact database, and the demonstrated scope should not be generalized into a guarantee for arbitrary models or knowledge. ^[_archive/raw/articles/rome-targeted-weight-editing-2026-12-08.md] |

These categories overlap. **SFT** describes training from desired examples; **LoRA** describes which additional parameters are trained; **distillation** describes where the teaching signal comes from. One run can therefore be LoRA-based SFT on teacher-produced demonstrations.[7][8] ^[_archive/raw/articles/google-fine-tuning-distillation-prompts-2026-12-08.md] ^[_archive/raw/articles/huggingface-lora-2026-12-08.md] ^[raw/papers/2609.24974v1.md]

## Context changes are not weight changes

Ordinary prompts, retrieved documents, skill/rule files, and external memory can change an answer by changing the information supplied at inference time. They do not, by themselves, update the model's learned parameters. A separate training or editing operation is needed for that. Ordinary inference uses the current model rather than automatically performing an optimizer update on each conversation.[3][5][7] ^[_archive/raw/articles/anthropic-building-effective-agents-2026-12-08.md] ^[_archive/raw/articles/pytorch-optimizing-model-parameters-2026-12-08.md] ^[_archive/raw/articles/google-fine-tuning-distillation-prompts-2026-12-08.md]

## Related wiki pages

- [[concepts/agent-harnesses]] — external execution and support systems.
- [[concepts/agent-as-harness]] — a guided reviewer before execution, not a replacement for every control.
- [[concepts/harness-distillation]] — training on target-compatible demonstrations.

## Limits

The software examples are illustrative, not descriptions of verified Hermes configuration. Documentation establishes the definitions and advertised mechanisms, not guaranteed training outcomes. ROME is a specific research method, and the local Harness-Zero source remains a preprint with author-run evaluations.[3][10] ^[_archive/raw/articles/anthropic-building-effective-agents-2026-12-08.md] ^[_archive/raw/articles/rome-targeted-weight-editing-2026-12-08.md] ^[raw/papers/2609.24974v1.md]

## Sources

[1] https://docs.python.org/3.14/tutorial/interpreter.html
[2] https://sqlite.org/deterministic.html
[3] https://www.anthropic.com/research/building-effective-agents
[4] https://developers.google.com/machine-learning/crash-course/neural-networks/nodes-hidden-layers
[5] https://docs.pytorch.org/tutorials/beginner/basics/optimization_tutorial.html
[6] https://developers.google.com/machine-learning/crash-course/llm
[7] https://developers.google.com/machine-learning/crash-course/llm/tuning
[8] https://huggingface.co/docs/peft/main/en/conceptual_guides/lora
[9] https://docs.cloud.google.com/gemini/platform/models/capabilities/tuning
[10] https://rome.baulab.info
[11] https://docs.pytorch.org/docs/2.15/notes/randomness.html — PyTorch reproducibility
