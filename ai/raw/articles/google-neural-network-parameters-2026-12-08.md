---
source_url: https://developers.google.com/machine-learning/crash-course/neural-networks/nodes-hidden-layers
ingested: 2026-12-08
sha256: c242018ece7b12003dc820cd6f6b75865c192f0f0b3b15f428b3412b4653eb00
---

[Skip to main content](https://developers.google.com/machine-learning/crash-course/neural-networks/nodes-hidden-layers#main-content)

- [Machine Learning](https://developers.google.com/machine-learning)

`/`

Language

- [English](https://developers.google.com/machine-learning/crash-course/neural-networks/nodes-hidden-layers)
- [Deutsch](https://developers.google.com/machine-learning/crash-course/neural-networks/nodes-hidden-layers?hl=de)
- [Español](https://developers.google.com/machine-learning/crash-course/neural-networks/nodes-hidden-layers?hl=es)
- [Español – América Latina](https://developers.google.com/machine-learning/crash-course/neural-networks/nodes-hidden-layers?hl=es-419)
- [Français](https://developers.google.com/machine-learning/crash-course/neural-networks/nodes-hidden-layers?hl=fr)
- [Indonesia](https://developers.google.com/machine-learning/crash-course/neural-networks/nodes-hidden-layers?hl=id)
- [Italiano](https://developers.google.com/machine-learning/crash-course/neural-networks/nodes-hidden-layers?hl=it)
- [Polski](https://developers.google.com/machine-learning/crash-course/neural-networks/nodes-hidden-layers?hl=pl)
- [Português – Brasil](https://developers.google.com/machine-learning/crash-course/neural-networks/nodes-hidden-layers?hl=pt-br)
- [Tiếng Việt](https://developers.google.com/machine-learning/crash-course/neural-networks/nodes-hidden-layers?hl=vi)
- [Türkçe](https://developers.google.com/machine-learning/crash-course/neural-networks/nodes-hidden-layers?hl=tr)
- [Русский](https://developers.google.com/machine-learning/crash-course/neural-networks/nodes-hidden-layers?hl=ru)
- [Українська](https://developers.google.com/machine-learning/crash-course/neural-networks/nodes-hidden-layers?hl=uk)
- [עברית](https://developers.google.com/machine-learning/crash-course/neural-networks/nodes-hidden-layers?hl=he)
- [العربيّة](https://developers.google.com/machine-learning/crash-course/neural-networks/nodes-hidden-layers?hl=ar)
- [فارسی](https://developers.google.com/machine-learning/crash-course/neural-networks/nodes-hidden-layers?hl=fa)
- [हिंदी](https://developers.google.com/machine-learning/crash-course/neural-networks/nodes-hidden-layers?hl=hi)
- [বাংলা](https://developers.google.com/machine-learning/crash-course/neural-networks/nodes-hidden-layers?hl=bn)
- [ภาษาไทย](https://developers.google.com/machine-learning/crash-course/neural-networks/nodes-hidden-layers?hl=th)
- [中文 – 简体](https://developers.google.com/machine-learning/crash-course/neural-networks/nodes-hidden-layers?hl=zh-cn)
- [中文 – 繁體](https://developers.google.com/machine-learning/crash-course/neural-networks/nodes-hidden-layers?hl=zh-tw)
- [日本語](https://developers.google.com/machine-learning/crash-course/neural-networks/nodes-hidden-layers?hl=ja)
- [한국어](https://developers.google.com/machine-learning/crash-course/neural-networks/nodes-hidden-layers?hl=ko)

[Sign in](https://developers.google.com/_d/signin?continue=https%3A%2F%2Fdevelopers.google.com%2Fmachine-learning%2Fcrash-course%2Fneural-networks%2Fnodes-hidden-layers&prompt=select_account)

- [ML Concepts](https://developers.google.com/machine-learning/crash-course)

- On this page
- [Exercise 1](https://developers.google.com/machine-learning/crash-course/neural-networks/nodes-hidden-layers#exercise_1)
- [Adding layers to the network](https://developers.google.com/machine-learning/crash-course/neural-networks/nodes-hidden-layers#adding_layers_to_the_network)
- [Exercise 2](https://developers.google.com/machine-learning/crash-course/neural-networks/nodes-hidden-layers#exercise_2)

- [Home](https://developers.google.com/)
- [Products](https://developers.google.com/products)
- [Machine Learning](https://developers.google.com/machine-learning)
- [ML Concepts](https://developers.google.com/machine-learning/crash-course)
- [Crash Course](https://developers.google.com/machine-learning/crash-course/prereqs-and-prework)

Was this helpful?



 Send feedback



# Neural networks: Nodes and hidden layers    Stay organized with collections      Save and categorize content based on your preferences.

- On this page
- [Exercise 1](https://developers.google.com/machine-learning/crash-course/neural-networks/nodes-hidden-layers#exercise_1)
- [Adding layers to the network](https://developers.google.com/machine-learning/crash-course/neural-networks/nodes-hidden-layers#adding_layers_to_the_network)
- [Exercise 2](https://developers.google.com/machine-learning/crash-course/neural-networks/nodes-hidden-layers#exercise_2)

To build a [**neural network**](https://developers.google.com/machine-learning/glossary#neural_network)
that learns [**nonlinearities**](https://developers.google.com/machine-learning/glossary#nonlinear),
begin with the following familiar model structure: a
[**linear model**](https://developers.google.com/machine-learning/glossary#linear-model) of the form
y′=b+w1x1+w2x2+w3x3.

We can visualize this equation as shown below, where x1,
x2, and x3 are our three input nodes (in blue), and y′ is our output node
(in green).

Google for DevelopersNeural Networks Interactive

Linear model

Linear model

1.00, 2.00, 3.00

1.00, 2.00, 3.00


Linear

TanH

ReLU

Sigmoid

Linear

replay

first\_page

play\_arrow


last\_page

removeadd0 hidden layers

1.00

2.00

3.00

--

Select a hidden or output node to see how it is calculated.


## Exercise 1

In the model above, the [**weight**](https://developers.google.com/machine-learning/glossary#weight) and
[**bias**](https://developers.google.com/machine-learning/glossary#bias) values have been randomly
initialized. Perform the following tasks to familiarize yourself with the
interface and explore the linear model. You can
ignore the _Activation Function_ dropdown for now; we'll discuss this
topic later on in the module.

1. Click the Play (▶️) button above the network to calculate the value of
the output node for the input values x1=1.00, x2=2.00, and
x3=3.00.

2. Click the second node in the
[**input layer**](https://developers.google.com/machine-learning/glossary#input-layer), and increase
the value from 2.00
to 2.50. Note that the value of the output node changes. Select the output
nodes (in green) and review the _Calculations_ panel to see how the output
value was calculated.

3. Click the output node (in green) to see the weight (w1, w2, w3) and
bias (b) parameter values. Decrease the weight value for
w3 (again, note that the value of the output node and the calculations below
have changed). Then, increase the bias value. Review how these changes
have affected the model output.


## Adding layers to the network

Note that when you adjusted the weight and bias values of the network in
[Exercise 1](https://developers.google.com/machine-learning/crash-course/neural-networks/nodes-hidden-layers#exercise_1), that didn't change the overall mathematical
relationship between input and output. Our model is still a linear model.

But what if we add another layer to the network, in between the input layer
and the output layer? In neural network terminology, additional layers between
the input layer and the output layer are called
[**hidden layers**](https://developers.google.com/machine-learning/glossary#hidden_layer), and the nodes
in these layers are called
[**neurons**](https://developers.google.com/machine-learning/glossary#neuron).

The value of each neuron in the hidden layer is calculated the same way as the
output of a linear model: take the sum of the product of each of its inputs
(the neurons in the previous network layer) and a unique weight parameter,
plus the bias. Similarly, the neurons in the next layer (here, the output layer)
are calculated using the hidden layer's neuron values as inputs.

This new hidden layer allows our model to recombine the input data using another
set of parameters. Can this help our model learn nonlinear relationships?

## Exercise 2

We've added a hidden layer containing four neurons to the model.

Google for DevelopersNeural Networks Interactive

Hidden Layers

Hidden Layers

1.00, 2.00, 3.00

1.00, 2.00, 3.00


Linear

TanH

ReLU

Sigmoid

Linear

replay

first\_page

play\_arrow


last\_page

removeadd1 hidden layer

1.00

2.00

3.00

--

--

--

--

--

Select a hidden or output node to see how it is calculated.


Click the Play (▶️) button above the network to calculate the value of
the four hidden-layer nodes and the output node for the input values
x1=1.00, x2=2.00, and x3=3.00.

Then explore the model, and use it to answer the following questions.

How many [**parameters**](https://developers.google.com/machine-learning/glossary#parameter) (weights and biases) does this neural
network model have?

4

Our original model in [Exercise 1](https://developers.google.com/machine-learning/crash-course/neural-networks/nodes-hidden-layers#exercise-1) had
four parameters: w11, w21,
w31, and b. Because this model contains a
hidden layer, there are more parameters.

12

Note that the total number of parameters includes both the parameters
used to calculate the node values in the hidden layer from the
input values, and the parameters used to calculate the output value
from the node values in the hidden layer.

16

Note that the total number of parameters includes both the weight
parameters and the bias parameters.

21

There are 4 parameters used to calculate each of the 4 node values in
the hidden layer—3 weights (one for each input value) and a
bias—which sums to 16 parameters. Then there are 5 parameters used
to calculate the output value: 4 weights (one for each node in the
hidden layer) and a bias. In total, this neural network has 21
parameters.

Try modifying the model parameters, and observe the effect on the
hidden-layer node values and the output value (you can review the
Calculations panel below to see how these values were
calculated).

Can this model learn nonlinearities?

Yes

Click on each of the nodes in the hidden layer and the output node,
and review the calculations below. What do you notice about
all these calculations?

No

If you click on each of the nodes in the hidden layer and review
the calculations below, you'll see that all of them are linear
(comprising multiplication and addition operations).

If you then click on the output node and review the calculation
below, you'll see that this calculation is also linear. Linear
calculations performed on the output of linear calculations are
also linear, which means this model cannot learn nonlinearities.

[Help Center](https://support.google.com/machinelearningeducation)

[Previous\\
\\
arrow\_back\\
\\
Introduction (5 min)](https://developers.google.com/machine-learning/crash-course/neural-networks)

[Next\\
\\
Activation functions (10 min)\\
\\
arrow\_forward](https://developers.google.com/machine-learning/crash-course/neural-networks/activation-functions)

Was this helpful?



 Send feedback



No recommendations at this time.

Try [signing in](https://developers.google.com/machine-learning/crash-course/neural-networks/nodes-hidden-layers#) to your Google account.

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
- [Exercise 1](https://developers.google.com/machine-learning/crash-course/neural-networks/nodes-hidden-layers#exercise_1)
- [Adding layers to the network](https://developers.google.com/machine-learning/crash-course/neural-networks/nodes-hidden-layers#adding_layers_to_the_network)
- [Exercise 2](https://developers.google.com/machine-learning/crash-course/neural-networks/nodes-hidden-layers#exercise_2)
