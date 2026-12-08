---
source_url: https://developers.google.com/machine-learning/crash-course/llm/tuning
ingested: 2026-12-08
sha256: 4a20b05debff2d49be0bcb7b6a9908c2525dd4b5ffde466f2567405adad8b17e
---

[Skip to main content](https://developers.google.com/machine-learning/crash-course/llm/tuning#main-content)

- [Machine Learning](https://developers.google.com/machine-learning)

`/`

Language

- [English](https://developers.google.com/machine-learning/crash-course/llm/tuning)
- [Deutsch](https://developers.google.com/machine-learning/crash-course/llm/tuning?hl=de)
- [Español](https://developers.google.com/machine-learning/crash-course/llm/tuning?hl=es)
- [Español – América Latina](https://developers.google.com/machine-learning/crash-course/llm/tuning?hl=es-419)
- [Français](https://developers.google.com/machine-learning/crash-course/llm/tuning?hl=fr)
- [Indonesia](https://developers.google.com/machine-learning/crash-course/llm/tuning?hl=id)
- [Italiano](https://developers.google.com/machine-learning/crash-course/llm/tuning?hl=it)
- [Polski](https://developers.google.com/machine-learning/crash-course/llm/tuning?hl=pl)
- [Português – Brasil](https://developers.google.com/machine-learning/crash-course/llm/tuning?hl=pt-br)
- [Tiếng Việt](https://developers.google.com/machine-learning/crash-course/llm/tuning?hl=vi)
- [Türkçe](https://developers.google.com/machine-learning/crash-course/llm/tuning?hl=tr)
- [Русский](https://developers.google.com/machine-learning/crash-course/llm/tuning?hl=ru)
- [Українська](https://developers.google.com/machine-learning/crash-course/llm/tuning?hl=uk)
- [עברית](https://developers.google.com/machine-learning/crash-course/llm/tuning?hl=he)
- [العربيّة](https://developers.google.com/machine-learning/crash-course/llm/tuning?hl=ar)
- [فارسی](https://developers.google.com/machine-learning/crash-course/llm/tuning?hl=fa)
- [हिंदी](https://developers.google.com/machine-learning/crash-course/llm/tuning?hl=hi)
- [বাংলা](https://developers.google.com/machine-learning/crash-course/llm/tuning?hl=bn)
- [ภาษาไทย](https://developers.google.com/machine-learning/crash-course/llm/tuning?hl=th)
- [中文 – 简体](https://developers.google.com/machine-learning/crash-course/llm/tuning?hl=zh-cn)
- [中文 – 繁體](https://developers.google.com/machine-learning/crash-course/llm/tuning?hl=zh-tw)
- [日本語](https://developers.google.com/machine-learning/crash-course/llm/tuning?hl=ja)
- [한국어](https://developers.google.com/machine-learning/crash-course/llm/tuning?hl=ko)

[Sign in](https://developers.google.com/_d/signin?continue=https%3A%2F%2Fdevelopers.google.com%2Fmachine-learning%2Fcrash-course%2Fllm%2Ftuning&prompt=select_account)

- [ML Concepts](https://developers.google.com/machine-learning/crash-course)

- On this page
- [Fine-tuning](https://developers.google.com/machine-learning/crash-course/llm/tuning#fine-tuning)
- [Distillation](https://developers.google.com/machine-learning/crash-course/llm/tuning#distillation)
- [Prompt engineering](https://developers.google.com/machine-learning/crash-course/llm/tuning#prompt_engineering)
- [Offline inference](https://developers.google.com/machine-learning/crash-course/llm/tuning#offline_inference)
- [Use LLMs responsibly](https://developers.google.com/machine-learning/crash-course/llm/tuning#use_llms_responsibly)
- [Exercise: Check your understanding](https://developers.google.com/machine-learning/crash-course/llm/tuning#exercise_check_your_understanding)

- [Home](https://developers.google.com/)
- [Products](https://developers.google.com/products)
- [Machine Learning](https://developers.google.com/machine-learning)
- [ML Concepts](https://developers.google.com/machine-learning/crash-course)
- [Crash Course](https://developers.google.com/machine-learning/crash-course/prereqs-and-prework)

Was this helpful?



 Send feedback



# LLMs: Fine-tuning, distillation, and prompt engineering    Stay organized with collections      Save and categorize content based on your preferences.

- On this page
- [Fine-tuning](https://developers.google.com/machine-learning/crash-course/llm/tuning#fine-tuning)
- [Distillation](https://developers.google.com/machine-learning/crash-course/llm/tuning#distillation)
- [Prompt engineering](https://developers.google.com/machine-learning/crash-course/llm/tuning#prompt_engineering)
- [Offline inference](https://developers.google.com/machine-learning/crash-course/llm/tuning#offline_inference)
- [Use LLMs responsibly](https://developers.google.com/machine-learning/crash-course/llm/tuning#use_llms_responsibly)
- [Exercise: Check your understanding](https://developers.google.com/machine-learning/crash-course/llm/tuning#exercise_check_your_understanding)

![Spark icon](https://developers.google.com/_static/images/icons/spark.svg)

## Page Summary

outlined\_flag

- Foundation LLMs are pre-trained on vast amounts of text, enabling them to understand language structure and generate creative content, but they require fine-tuning for specific ML tasks like classification or regression.

- Fine-tuning adapts a foundation LLM to a particular task by training it on task-specific data, improving its performance for that task but retaining the original model size.

- Distillation produces a smaller, more efficient version of a fine-tuned LLM, sacrificing some performance for reduced computational and environmental costs.

- Prompt engineering allows users to customize an LLM's output by providing examples or instructions within the prompt, leveraging the model's existing abilities without changing its parameters.

- Offline inference pre-computes and caches LLM predictions for tasks where real-time response isn't critical, saving resources and enabling the use of larger models.


The [previous unit](https://developers.google.com/machine-learning/crash-course/llm/transformers) described general-purpose LLMs, variously
known as:

- **foundation LLMs**
- **base LLMs**
- **pre-trained LLMs**

A foundation LLM is trained on enough natural language to "know" a remarkable
amount about grammar, words, and idioms. A foundation language model can
generate helpful sentences about topics it is trained on.
Furthermore, a foundation LLM can perform certain tasks traditionally called
"creative," like writing poetry. However, a foundation LLM's generative text
output isn't a solution for other kinds of common ML problems, such as
regression or classification. For these use cases, a foundation LLM can serve
as a _platform_ rather than a solution.

Transforming a foundation LLM into a solution that meets an application's
needs requires a process called _fine-tuning_. A secondary process called
_distillation_ generates a smaller (fewer parameters) version of the fine-tuned
model.

## Fine-tuning

Research shows that the pattern-recognition abilities of foundation
language models are so powerful that they sometimes require relatively
little additional training to learn specific tasks.
That additional training helps the model make better predictions
on a specific task. This additional training, called
[**fine-tuning**](https://developers.google.com/machine-learning/glossary#fine-tuning),
unlocks an LLM's practical side.

Fine-tuning trains on examples _specific_ to the task your application
will perform. Engineers can sometimes fine-tune a foundation LLM on just a few
hundred or a few thousand training examples.

Despite the relatively tiny number of training examples, standard fine-tuning
is often computationally expensive. That's because standard fine-tuning involves
updating the weight and bias of every parameter on each
[**backpropagation**](https://developers.google.com/machine-learning/glossary#backpropagation) iteration.
Fortunately, a smarter process called [**parameter-efficient**\\
**tuning**](https://developers.google.com/machine-learning/glossary#parameter-efficient-tuning)
can fine-tune an LLM by adjusting only a _subset_ of parameters on each
backpropagation iteration.

A fine-tuned model's predictions are usually better than the foundation LLM's
predictions. However, a fine-tuned model contains the same number of
parameters as the foundation LLM. So, if a foundation LLM contains ten billion
parameters, then the fine-tuned version will also contain ten billion
parameters.

## Distillation

Most fine-tuned LLMs contain enormous numbers of parameters. Consequently,
foundation LLMs require enormous computational and environmental resources
to generate predictions. Note that large swaths of those parameters are
typically irrelevant for a specific application.

[**Distillation**](https://developers.google.com/machine-learning/glossary#distillation)
creates a smaller version of an LLM. The distilled LLM generates predictions
much faster and requires fewer computational and environmental resources than
the full LLM. However, the distilled model's predictions are generally not
quite as good as the original LLM's predictions. Recall that LLMs with more
parameters almost always generate better predictions than LLMs with fewer
parameters.

**Click the icon to learn how distillation works.**

The most common form of distillation uses bulk inference to label data.
This labeled data is then used to train a new, smaller model (known as the
student model) that can be more affordably served.
The labeled data serves as a channel by which the larger model (known as the
teacher model) funnels its knowledge to the smaller model.

For example, suppose you need an online toxicity scorer for automatic moderation
of comments. In this case, you can use a large offline toxicity scorer to label
training data. Then, you can use that training data to distill a toxicity scorer
model small enough to be served and handle live traffic.

A teacher model can sometimes provide more labeled data than it was trained on.
Alternatively, a teacher model can funnel a numerical score instead of a binary
label to the student model. A numerical score provides a richer training signal
than a binary label, enabling the student model to predict not only positive
and negative classes but also borderline classes.

## Prompt engineering

[**Prompt engineering**](https://developers.google.com/machine-learning/glossary#prompt-engineering)
enables an LLM's _end users_ to customize the model's output.
That is, end users clarify how the LLM should respond to their prompt.

Humans learn well from examples. So do LLMs. Showing one example to an LLM
is called
[**one-shot prompting**](https://developers.google.com/machine-learning/glossary#one-shot-prompting).
For example, suppose you want a model to use the following format to output
a fruit's family:

> User inputs the name of a fruit: LLM outputs that fruit's class.

A one-shot prompt shows the LLM a single example of the preceding format
and then asks the LLM to complete a query based on that example. For instance:

```
peach: drupe
apple: ______
```

A single example is sometimes sufficient. If it is, the LLM outputs a useful
prediction. For instance:

```
apple: pome
```

In other situations, a single example is insufficient. That is, the user must
show the LLM _multiple_ examples. For instance, the following prompt contains
two examples:

```
plum: drupe
pear: pome
lemon: ____
```

Providing multiple examples is called
[**few-shot prompting**](https://developers.google.com/machine-learning/glossary#few-shot-prompting).
You can think of the first two lines of the preceding prompt as training
examples.

Can an LLM provide useful predictions with no examples ( [**zero-shot**\\
**prompting**](https://developers.google.com/machine-learning/glossary#zero-shot-prompting))? Sometimes, but
LLMs like context. Without context, the following zero-shot prompt might
return information about the technology company rather than the fruit:

```
apple: _______
```

## Offline inference

The number of parameters in an LLM is sometimes so
large that [**online inference**](https://developers.google.com/machine-learning/glossary#online-inference)
is too slow to be practical for real-world tasks like regression or
classification. Consequently, many engineering teams rely on
[**offline inference**](https://developers.google.com/machine-learning/glossary#offline-inference) (also
known as _bulk inference_ or _static inference_) instead.
In other words, rather than responding to queries at serving time, the
trained model makes predictions in advance and then caches those predictions.

It doesn't matter if it takes a long time for an LLM to complete its task if
the LLM only has to perform the task once a week or once a month.

For example, Google Search
[used an LLM](https://blog.google/products/search/how-mum-improved-google-searches-vaccine-information/)
to perform offline inference in order to cache a list of over 800 synonyms
for Covid vaccines in more than 50 languages. Google Search then used the
cached list to identify queries about vaccines in live traffic.

## Use LLMs responsibly

Like any form of machine learning, LLMs generally share the biases of:

- The data they were trained on.
- The data they were distilled on.

Use LLMs fairly and responsibly, following the guidelines presented
in the [**data modules**](https://developers.google.com/machine-learning/crash-course/numerical-data) and the
[**Fairness module**](https://developers.google.com/machine-learning/crash-course/fairness).

## Exercise: Check your understanding

Which of the following statements is true about LLMs?

As users perform more prompt engineering, the number of parameters
in an LLM grows.

Prompt engineering doesn't add (or remove or alter) LLM
parameters.

A fine-tuned LLM contains fewer parameters than the foundation
language model it was trained on.

A fine-tuned model contains the _same number_ of parameters as
the original foundation language model.

A distilled LLM contains fewer parameters than the foundation
language model it sprung from.

Yes, distillation reduces the number of parameters.

[Help Center](https://support.google.com/machinelearningeducation)

[Previous\\
\\
arrow\_back\\
\\
What's a Large Language Model? (15 min)](https://developers.google.com/machine-learning/crash-course/llm/transformers)

[Next\\
\\
Test your knowledge (10 min)\\
\\
arrow\_forward](https://developers.google.com/machine-learning/crash-course/llm/test-your-knowledge)

Was this helpful?



 Send feedback



No recommendations at this time.

Try [signing in](https://developers.google.com/machine-learning/crash-course/llm/tuning#) to your Google account.

Except as otherwise noted, the content of this page is licensed under the [Creative Commons Attribution 4.0 License](https://creativecommons.org/licenses/by/4.0/), and code samples are licensed under the [Apache 2.0 License](https://www.apache.org/licenses/LICENSE-2.0). For details, see the [Google Developers Site Policies](https://developers.google.com/site-policies). Java is a registered trademark of Oracle and/or its affiliates.

Last updated 2025-12-03 UTC.


Need to tell us more?






\[\[\["Easy to understand","easyToUnderstand","thumb-up"\],\["Solved my problem","solvedMyProblem","thumb-up"\],\["Other","otherUp","thumb-up"\]\],\[\["Missing the information I need","missingTheInformationINeed","thumb-down"\],\["Too complicated / too many steps","tooComplicatedTooManySteps","thumb-down"\],\["Out of date","outOfDate","thumb-down"\],\["Samples / code issue","samplesCodeIssue","thumb-down"\],\["Other","otherDown","thumb-down"\]\],\["Last updated 2025-12-03 UTC."\],\[\],\[\]\]



Info


Chat


API


## Page info

bug\_reportfullscreenclose\_fullscreenclose

### On this page

- On this page
- [Fine-tuning](https://developers.google.com/machine-learning/crash-course/llm/tuning#fine-tuning)
- [Distillation](https://developers.google.com/machine-learning/crash-course/llm/tuning#distillation)
- [Prompt engineering](https://developers.google.com/machine-learning/crash-course/llm/tuning#prompt_engineering)
- [Offline inference](https://developers.google.com/machine-learning/crash-course/llm/tuning#offline_inference)
- [Use LLMs responsibly](https://developers.google.com/machine-learning/crash-course/llm/tuning#use_llms_responsibly)
- [Exercise: Check your understanding](https://developers.google.com/machine-learning/crash-course/llm/tuning#exercise_check_your_understanding)
