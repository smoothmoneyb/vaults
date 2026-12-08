---
source_url: https://developers.google.com/machine-learning/crash-course/llm
ingested: 2026-12-08
sha256: c184cc1a10e09b5ee5a2ca1ea4bc99efbd5a1c3edab99ac574d467dc06ef9c08
---

[Skip to main content](https://developers.google.com/machine-learning/crash-course/llm#main-content)

- [Machine Learning](https://developers.google.com/machine-learning)

`/`

Language

- [English](https://developers.google.com/machine-learning/crash-course/llm)
- [Deutsch](https://developers.google.com/machine-learning/crash-course/llm?hl=de)
- [Español](https://developers.google.com/machine-learning/crash-course/llm?hl=es)
- [Español – América Latina](https://developers.google.com/machine-learning/crash-course/llm?hl=es-419)
- [Français](https://developers.google.com/machine-learning/crash-course/llm?hl=fr)
- [Indonesia](https://developers.google.com/machine-learning/crash-course/llm?hl=id)
- [Italiano](https://developers.google.com/machine-learning/crash-course/llm?hl=it)
- [Polski](https://developers.google.com/machine-learning/crash-course/llm?hl=pl)
- [Português – Brasil](https://developers.google.com/machine-learning/crash-course/llm?hl=pt-br)
- [Tiếng Việt](https://developers.google.com/machine-learning/crash-course/llm?hl=vi)
- [Türkçe](https://developers.google.com/machine-learning/crash-course/llm?hl=tr)
- [Русский](https://developers.google.com/machine-learning/crash-course/llm?hl=ru)
- [Українська](https://developers.google.com/machine-learning/crash-course/llm?hl=uk)
- [עברית](https://developers.google.com/machine-learning/crash-course/llm?hl=he)
- [العربيّة](https://developers.google.com/machine-learning/crash-course/llm?hl=ar)
- [فارسی](https://developers.google.com/machine-learning/crash-course/llm?hl=fa)
- [हिंदी](https://developers.google.com/machine-learning/crash-course/llm?hl=hi)
- [বাংলা](https://developers.google.com/machine-learning/crash-course/llm?hl=bn)
- [ภาษาไทย](https://developers.google.com/machine-learning/crash-course/llm?hl=th)
- [中文 – 简体](https://developers.google.com/machine-learning/crash-course/llm?hl=zh-cn)
- [中文 – 繁體](https://developers.google.com/machine-learning/crash-course/llm?hl=zh-tw)
- [日本語](https://developers.google.com/machine-learning/crash-course/llm?hl=ja)
- [한국어](https://developers.google.com/machine-learning/crash-course/llm?hl=ko)

[Sign in](https://developers.google.com/_d/signin?continue=https%3A%2F%2Fdevelopers.google.com%2Fmachine-learning%2Fcrash-course%2Fllm&prompt=select_account)

- [ML Concepts](https://developers.google.com/machine-learning/crash-course)

- On this page
- [What is a language model?](https://developers.google.com/machine-learning/crash-course/llm#what_is_a_language_model)
  - [N-gram language models](https://developers.google.com/machine-learning/crash-course/llm#n-gram_language_models)
- [Context](https://developers.google.com/machine-learning/crash-course/llm#context)
  - [Recurrent neural networks](https://developers.google.com/machine-learning/crash-course/llm#recurrent_neural_networks)
- [Exercise: Check your understanding](https://developers.google.com/machine-learning/crash-course/llm#exercise_check_your_understanding)

- [Home](https://developers.google.com/)
- [Products](https://developers.google.com/products)
- [Machine Learning](https://developers.google.com/machine-learning)
- [ML Concepts](https://developers.google.com/machine-learning/crash-course)
- [Crash Course](https://developers.google.com/machine-learning/crash-course/prereqs-and-prework)

Was this helpful?



 Send feedback



# Introduction to Large Language Models    Stay organized with collections      Save and categorize content based on your preferences.

- On this page
- [What is a language model?](https://developers.google.com/machine-learning/crash-course/llm#what_is_a_language_model)
  - [N-gram language models](https://developers.google.com/machine-learning/crash-course/llm#n-gram_language_models)
- [Context](https://developers.google.com/machine-learning/crash-course/llm#context)
  - [Recurrent neural networks](https://developers.google.com/machine-learning/crash-course/llm#recurrent_neural_networks)
- [Exercise: Check your understanding](https://developers.google.com/machine-learning/crash-course/llm#exercise_check_your_understanding)

![Spark icon](https://developers.google.com/_static/images/icons/spark.svg)

## Page Summary

outlined\_flag

- This module explores language models, which estimate the probability of a token or sequence of tokens occurring within a longer sequence, enabling tasks like text generation, translation, and summarization.

- Language models utilize context, the surrounding information of a target token, to enhance prediction accuracy, with recurrent neural networks offering more context than traditional N-grams.

- N-grams are ordered sequences of words used to build language models, with longer N-grams providing more context but potentially encountering sparsity issues.

- Tokens, the atomic units of language modeling, represent words, subwords, or characters and are crucial for understanding and processing language.

- While recurrent neural networks improve context understanding compared to N-grams, they have limitations, paving the way for the emergence of large language models that evaluate the whole context simultaneously.


## What is a language model?

A [**language model**](https://developers.google.com/machine-learning/glossary#language-model)
estimates the probability of a [**token**](https://developers.google.com/machine-learning/glossary#token)
or sequence of tokens occurring within a longer sequence of tokens. A token
could be a word, a subword (a subset of a word), or even a single character.

**Click the icon to learn more about tokens.**

Most modern language models tokenize by subwords, that is, by chunks of
text containing semantic meaning. The chunks could vary in length from
single characters like punctuation or the possessive _s_ to whole words.
Prefixes and suffixes might be represented as separate subwords.
For example, the word _unwatched_ might be represented by the following
three subwords:

- un (the prefix)
- watch (the root)
- ed (the suffix)

The word _cats_ might be represented by the following two subwords:

- cat (the root)
- s (the suffix)

A more complex word like "antidisestablishmentarianism" might be represented
as six subwords:

- anti
- dis
- establish
- ment
- arian
- ism

Tokenization is language specific, so the number of characters per token
differs across languages. For English, one token corresponds to ~4 characters
or about 3/4 of a word, so 400 tokens ~= 300 English words.

Tokens are the atomic unit or smallest unit of language modeling.

Tokens are now also being successfully applied to
[computer vision](https://ai.googleblog.com/2023/03/scaling-vision-transformers-to-22.html) and
[audio generation](https://ai.googleblog.com/2022/10/audiolm-language-modeling-approach-to.html).

Consider the following sentence and the token(s) that might complete it:

```
When I hear rain on my roof, I _______ in my kitchen.
```

A language model determines the probabilities of different tokens or
sequences of tokens to complete that blank. For example, the following
probability table identifies some possible tokens and their probabilities:

| Probability | Token(s) |
| --- | --- |
| 9.4% | cook soup |
| 5.2% | warm up a kettle |
| 3.6% | cower |
| 2.5% | nap |
| 2.2% | relax |

In some situations, the sequence of tokens could be an entire sentence,
paragraph, or even an entire essay.

An application can use the probability table to make predictions.
The prediction might be the highest probability (for example, "cook soup")
or a random selection from tokens having a probability greater than a certain
threshold.

Estimating the probability of what fills in the blank in a text sequence can
be extended to more complex tasks, including:

- Generating text.
- Translating text from one language to another.
- Summarizing documents.

By modeling the statistical patterns of tokens, modern language models develop
extremely powerful internal representations of language and can generate
plausible language.

### N-gram language models

[**N-grams**](https://developers.google.com/machine-learning/glossary#n-gram) are ordered sequences of words
used to build language models, where N is the number of words in the sequence.
For example, when N is 2, the N-gram is called a **2-gram** (or a
[**bigram**](https://developers.google.com/machine-learning/glossary#bigram)); when N is 5, the N-gram is
called a 5-gram. Given the following phrase in a training document:

```
you are very nice
```

The resulting 2-grams are as follows:

- you are
- are very
- very nice

When N is 3, the N-gram is called a **3-gram** (or a
[**trigram**](https://developers.google.com/machine-learning/glossary#trigram)). Given that same phrase, the
resulting 3-grams are:

- you are very
- are very nice

Given two words as input, a language model based on 3-grams can predict the
likelihood of the third word. For example, given the following two words:

```
orange is
```

A language model examines all the different 3-grams derived from its training
corpus that start with `orange is` to determine the most likely third word.
Hundreds of 3-grams could start with the two words `orange is`, but you can
focus solely on the following two possibilities:

```
orange is ripe
orange is cheerful
```

The first possibility (`orange is ripe`) is about orange the fruit,
while the second possibility (`orange is cheerful`) is about the color
orange.

## Context

Humans can retain relatively long contexts. While watching Act 3 of a play, you
retain knowledge of characters introduced in Act 1. Similarly, the
punchline of a long joke makes you laugh because you can remember the context
from the joke's setup.

In language models, **context** is helpful information before or after the
target token. Context can help a language model determine whether "orange"
refers to a citrus fruit or a color.

Context can help a language model make better predictions, but does a
3-gram provide sufficient context? Unfortunately, the only context a 3-gram
provides is the first two words. For example, the two words `orange is` doesn't
provide enough context for the language model to predict the third word.
Due to lack of context, language models based on 3-grams make a lot of mistakes.

Longer N-grams would certainly provide more context than shorter N-grams.
However, as N grows, the relative occurrence of each instance decreases.
When N becomes very large, the language model typically has only a single
instance of each occurrence of N tokens, which isn't very helpful in
predicting the target token.

### Recurrent neural networks

[**Recurrent neural**\\
**networks**](https://developers.google.com/machine-learning/glossary#recurrent-neural-network)
provide more context than N-grams. A recurrent neural network is a type of
[**neural network**](https://developers.google.com/machine-learning/glossary#neural-network) that trains on
a sequence of tokens. For example, a recurrent neural network
can _gradually_ learn (and learn to ignore) selected context from each word
in a sentence, kind of like you would when listening to someone speak.
A large recurrent neural network can gain context from a passage of several
sentences.

Although recurrent neural networks learn more context than N-grams, the amount
of useful context recurrent neural networks can intuit is still relatively
limited. Recurrent neural networks evaluate information "token by token."
In contrast, large language models—the topic of the next
section—can evaluate the whole context at once.

Note that training recurrent neural networks for long contexts is constrained by
the [**vanishing gradient**\\
**problem**](https://developers.google.com/machine-learning/glossary#vanishing-gradient-problem).

## Exercise: Check your understanding

Which language model makes better predictions for English text?


- A language model based on 6-grams
- A language model based on 5-grams

The language model based on 6-grams.

This language model has more context, but unless this model
has trained on a lot of documents, most of the 6-grams will
be rare.

The language model based on 5-grams.

This language model has less context, so it is unlikely to
outperform the language model based on 6-grams.

The answer depends on the size and diversity of the training
set.

If the training set spans millions of diverse documents, then
the model based on 6-grams will probably outperform the model
based on 5-grams.

[Help Center](https://support.google.com/machinelearningeducation)

[Previous\\
\\
arrow\_back\\
\\
Test your knowledge (10 min)](https://developers.google.com/machine-learning/crash-course/embeddings/test-your-knowledge)

[Next\\
\\
What's a Large Language Model? (15 min)\\
\\
arrow\_forward](https://developers.google.com/machine-learning/crash-course/llm/transformers)

Was this helpful?



 Send feedback



No recommendations at this time.

Try [signing in](https://developers.google.com/machine-learning/crash-course/llm#) to your Google account.

Except as otherwise noted, the content of this page is licensed under the [Creative Commons Attribution 4.0 License](https://creativecommons.org/licenses/by/4.0/), and code samples are licensed under the [Apache 2.0 License](https://www.apache.org/licenses/LICENSE-2.0). For details, see the [Google Developers Site Policies](https://developers.google.com/site-policies). Java is a registered trademark of Oracle and/or its affiliates.

Last updated 2026-01-09 UTC.


Need to tell us more?






\[\[\["Easy to understand","easyToUnderstand","thumb-up"\],\["Solved my problem","solvedMyProblem","thumb-up"\],\["Other","otherUp","thumb-up"\]\],\[\["Missing the information I need","missingTheInformationINeed","thumb-down"\],\["Too complicated / too many steps","tooComplicatedTooManySteps","thumb-down"\],\["Out of date","outOfDate","thumb-down"\],\["Samples / code issue","samplesCodeIssue","thumb-down"\],\["Other","otherDown","thumb-down"\]\],\["Last updated 2026-01-09 UTC."\],\[\],\[\]\]



Info


Chat


API


## Page info

bug\_reportfullscreenclose\_fullscreenclose

### On this page

- On this page
- [What is a language model?](https://developers.google.com/machine-learning/crash-course/llm#what_is_a_language_model)
  - [N-gram language models](https://developers.google.com/machine-learning/crash-course/llm#n-gram_language_models)
- [Context](https://developers.google.com/machine-learning/crash-course/llm#context)
  - [Recurrent neural networks](https://developers.google.com/machine-learning/crash-course/llm#recurrent_neural_networks)
- [Exercise: Check your understanding](https://developers.google.com/machine-learning/crash-course/llm#exercise_check_your_understanding)
