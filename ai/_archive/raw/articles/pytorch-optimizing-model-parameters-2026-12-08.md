---
source_url: https://docs.pytorch.org/tutorials/beginner/basics/optimization_tutorial.html
ingested: 2026-12-08
sha256: 9c57a0b44eafb9c0a94f3dcae91087d336bc4922dfbf543acad8778129311fdc
---

[Skip to main content](https://docs.pytorch.org/tutorials/beginner/basics/optimization_tutorial.html#main-content)

Back to top

`Ctrl` + `K`

[v2.15.0+cu132](https://docs.pytorch.org/tutorials/index.html)

[Go topytorch.org](https://pytorch.org/)

`Ctrl` + `K`

|     |     |     |
| --- | --- | --- |
| |     |     |
| --- | --- |
|  | × | | search |  |

Custom Search

|     |     |
| --- | --- |
|  | Sort by<br>Relevance<br>Date |

- [X](https://x.com/PyTorch)
- [GitHub](https://github.com/pytorch/tutorials)
- [Discourse](https://dev-discuss.pytorch.org/)
- [PyPi](https://pypi.org/project/torch/)

Rate this Page


★★★★★

beginner/basics/optimization\_tutorial

[![](https://docs.pytorch.org/tutorials/_static/img/pytorch-colab.svg)\\
\\
Run in Google Colab\\
\\
Colab](https://colab.research.google.com/github/pytorch/tutorials/blob/gh-pages/_downloads/91d72708edab956d7293bb263e2ab53f/optimization_tutorial.ipynb) [![](https://docs.pytorch.org/tutorials/_static/img/pytorch-download.svg)\\
\\
Download Notebook\\
\\
Notebook](https://docs.pytorch.org/tutorials/_downloads/91d72708edab956d7293bb263e2ab53f/optimization_tutorial.ipynb) [![](https://docs.pytorch.org/tutorials/_static/img/pytorch-github.svg)\\
\\
View on GitHub\\
\\
GitHub](https://github.com/pytorch/tutorials/blob/main/beginner_source/basics/optimization_tutorial.py)

Note

[Go to the end](https://docs.pytorch.org/tutorials/beginner/basics/optimization_tutorial.html#sphx-glr-download-beginner-basics-optimization-tutorial-py)
to download the full example code.

[Learn the Basics](https://docs.pytorch.org/tutorials/beginner/basics/intro.html) \|\|
[Quickstart](https://docs.pytorch.org/tutorials/beginner/basics/quickstart_tutorial.html) \|\|
[Tensors](https://docs.pytorch.org/tutorials/beginner/basics/tensorqs_tutorial.html) \|\|
[Datasets & DataLoaders](https://docs.pytorch.org/tutorials/beginner/basics/data_tutorial.html) \|\|
[Transforms](https://docs.pytorch.org/tutorials/beginner/basics/transforms_tutorial.html) \|\|
[Build Model](https://docs.pytorch.org/tutorials/beginner/basics/buildmodel_tutorial.html) \|\|
[Autograd](https://docs.pytorch.org/tutorials/beginner/basics/autogradqs_tutorial.html) \|\|
**Optimization** \|\|
[Save & Load Model](https://docs.pytorch.org/tutorials/beginner/basics/saveloadrun_tutorial.html)

# Optimizing Model Parameters [\#](https://docs.pytorch.org/tutorials/beginner/basics/optimization_tutorial.html\#optimizing-model-parameters "Link to this heading")

Created On: Feb 09, 2021 \| Last Updated: Jul 31, 2026 \| Last Verified: Nov 05, 2024

Now that we have a model and data it’s time to train, validate and test our model by optimizing its parameters on
our data. Training a model is an iterative process; in each iteration the model makes a guess about the output, calculates
the error in its guess ( _loss_), collects the derivatives of the error with respect to its parameters (as we saw in
the [previous section](https://docs.pytorch.org/tutorials/beginner/basics/autogradqs_tutorial.html)), and **optimizes** these parameters using gradient descent. For a more
detailed walkthrough of this process, check out this video on [backpropagation from 3Blue1Brown](https://www.youtube.com/watch?v=tIeHLnjs5U8).

## Prerequisite Code [\#](https://docs.pytorch.org/tutorials/beginner/basics/optimization_tutorial.html\#prerequisite-code "Link to this heading")

We load the code from the previous sections on [Datasets & DataLoaders](https://docs.pytorch.org/tutorials/beginner/basics/data_tutorial.html)
and [Build Model](https://docs.pytorch.org/tutorials/beginner/basics/buildmodel_tutorial.html).

```
import torch
from torch import nn
from torch.utils.data import DataLoader
from torchvision import datasets
from torchvision.transforms import v2

training_data = datasets.FashionMNIST(
    root="data",
    train=True,
    download=True,
    transform=v2.Compose([v2.ToImage(), v2.ToDtype(torch.float32, scale=True)])
)

test_data = datasets.FashionMNIST(
    root="data",
    train=False,
    download=True,
    transform=v2.Compose([v2.ToImage(), v2.ToDtype(torch.float32, scale=True)])
)

train_dataloader = DataLoader(training_data, batch_size=64)
test_dataloader = DataLoader(test_data, batch_size=64)

class NeuralNetwork(nn.Module):
    def __init__(self):
        super().__init__()
        self.flatten = nn.Flatten()
        self.linear_relu_stack = nn.Sequential(
            nn.Linear(28*28, 512),
            nn.ReLU(),
            nn.Linear(512, 512),
            nn.ReLU(),
            nn.Linear(512, 10),
        )

    def forward(self, x):
        x = self.flatten(x)
        logits = self.linear_relu_stack(x)
        return logits

model = NeuralNetwork()
```

Copy to clipboard

```
  0%|          | 0.00/26.4M [00:00<?, ?B/s]
  0%|          | 65.5k/26.4M [00:00<01:20, 329kB/s]
  0%|          | 131k/26.4M [00:00<00:56, 464kB/s]
  1%|          | 197k/26.4M [00:00<00:48, 535kB/s]
  2%|▏         | 426k/26.4M [00:00<00:22, 1.14MB/s]
  3%|▎         | 819k/26.4M [00:00<00:12, 2.06MB/s]
  6%|▌         | 1.64M/26.4M [00:00<00:06, 4.01MB/s]
 12%|█▏        | 3.24M/26.4M [00:00<00:02, 7.79MB/s]
 21%|██        | 5.57M/26.4M [00:00<00:01, 12.6MB/s]
 30%|███       | 7.96M/26.4M [00:01<00:01, 16.0MB/s]
 39%|███▉      | 10.4M/26.4M [00:01<00:00, 18.6MB/s]
 49%|████▉     | 12.9M/26.4M [00:01<00:00, 20.5MB/s]
 58%|█████▊    | 15.4M/26.4M [00:01<00:00, 21.7MB/s]
 68%|██████▊   | 17.9M/26.4M [00:01<00:00, 22.6MB/s]
 77%|███████▋  | 20.4M/26.4M [00:01<00:00, 23.5MB/s]
 87%|████████▋ | 23.1M/26.4M [00:01<00:00, 24.4MB/s]
 98%|█████████▊| 25.8M/26.4M [00:01<00:00, 25.1MB/s]
100%|██████████| 26.4M/26.4M [00:01<00:00, 15.5MB/s]

  0%|          | 0.00/29.5k [00:00<?, ?B/s]
100%|██████████| 29.5k/29.5k [00:00<00:00, 296kB/s]

  0%|          | 0.00/4.42M [00:00<?, ?B/s]
  1%|▏         | 65.5k/4.42M [00:00<00:12, 341kB/s]
  4%|▎         | 164k/4.42M [00:00<00:09, 441kB/s]
  7%|▋         | 328k/4.42M [00:00<00:06, 626kB/s]
 22%|██▏       | 983k/4.42M [00:00<00:01, 1.72MB/s]
 72%|███████▏  | 3.18M/4.42M [00:00<00:00, 6.30MB/s]
100%|██████████| 4.42M/4.42M [00:00<00:00, 4.58MB/s]

  0%|          | 0.00/5.15k [00:00<?, ?B/s]
100%|██████████| 5.15k/5.15k [00:00<00:00, 33.2MB/s]
```

Copy to clipboard

## Hyperparameters [\#](https://docs.pytorch.org/tutorials/beginner/basics/optimization_tutorial.html\#hyperparameters "Link to this heading")

Hyperparameters are adjustable parameters that let you control the model optimization process.
Different hyperparameter values can impact model training and convergence rates
( [read more](https://pytorch.org/tutorials/beginner/hyperparameter_tuning_tutorial.html) about hyperparameter tuning)

We define the following hyperparameters for training:

- **Number of Epochs** \- the number of times to iterate over the dataset

- **Batch Size** \- the number of data samples propagated through the network before the parameters are updated

- **Learning Rate** \- how much to update models parameters at each batch/epoch. Smaller values yield slow learning speed, while large values may result in unpredictable behavior during training.


```
learning_rate = 1e-3
batch_size = 64
epochs = 5
```

Copy to clipboard

## Optimization Loop [\#](https://docs.pytorch.org/tutorials/beginner/basics/optimization_tutorial.html\#optimization-loop "Link to this heading")

Once we set our hyperparameters, we can then train and optimize our model with an optimization loop. Each
iteration of the optimization loop is called an **epoch**.

Each epoch consists of two main parts:

- **The Train Loop** \- iterate over the training dataset and try to converge to optimal parameters.

- **The Validation/Test Loop** \- iterate over the test dataset to check if model performance is improving.


Let’s briefly familiarize ourselves with some of the concepts used in the training loop. Jump ahead to
see the [Full Implementation](https://docs.pytorch.org/tutorials/beginner/basics/optimization_tutorial.html#full-impl-label) of the optimization loop.

### Loss Function [\#](https://docs.pytorch.org/tutorials/beginner/basics/optimization_tutorial.html\#loss-function "Link to this heading")

When presented with some training data, our untrained network is likely not to give the correct
answer. **Loss function** measures the degree of dissimilarity of obtained result to the target value,
and it is the loss function that we want to minimize during training. To calculate the loss we make a
prediction using the inputs of our given data sample and compare it against the true data label value.

Common loss functions include [nn.MSELoss](https://pytorch.org/docs/stable/generated/torch.nn.MSELoss.html#torch.nn.MSELoss) (Mean Square Error) for regression tasks, and
[nn.NLLLoss](https://pytorch.org/docs/stable/generated/torch.nn.NLLLoss.html#torch.nn.NLLLoss) (Negative Log Likelihood) for classification.
[nn.CrossEntropyLoss](https://pytorch.org/docs/stable/generated/torch.nn.CrossEntropyLoss.html#torch.nn.CrossEntropyLoss) combines `nn.LogSoftmax` and `nn.NLLLoss`.

We pass our model’s output logits to `nn.CrossEntropyLoss`, which will normalize the logits and compute the prediction error.

```
# Initialize the loss function
loss_fn = nn.CrossEntropyLoss()
```

Copy to clipboard

### Optimizer [\#](https://docs.pytorch.org/tutorials/beginner/basics/optimization_tutorial.html\#optimizer "Link to this heading")

Optimization is the process of adjusting model parameters to reduce model error in each training step. **Optimization algorithms** define how this process is performed (in this example we use Stochastic Gradient Descent).
All optimization logic is encapsulated in the `optimizer` object. Here, we use the SGD optimizer; additionally, there are many [different optimizers](https://pytorch.org/docs/stable/optim.html)
available in PyTorch such as ADAM and RMSProp, that work better for different kinds of models and data.

We initialize the optimizer by registering the model’s parameters that need to be trained, and passing in the learning rate hyperparameter.

```
optimizer = torch.optim.SGD(model.parameters(), lr=learning_rate)
```

Copy to clipboard

Inside the training loop, optimization happens in three steps:

- Call `optimizer.zero_grad()` to reset the gradients of model parameters. Gradients by default add up; to prevent double-counting, we explicitly zero them at each iteration.

- Backpropagate the prediction loss with a call to `loss.backward()`. PyTorch deposits the gradients of the loss w.r.t. each parameter.

- Once we have our gradients, we call `optimizer.step()` to adjust the parameters by the gradients collected in the backward pass.


## Full Implementation [\#](https://docs.pytorch.org/tutorials/beginner/basics/optimization_tutorial.html\#full-implementation "Link to this heading")

We define `train_loop` that loops over our optimization code, and `test_loop` that
evaluates the model’s performance against our test data.

```
def train_loop(dataloader, model, loss_fn, optimizer):
    size = len(dataloader.dataset)
    # Set the model to training mode - important for batch normalization and dropout layers
    # Unnecessary in this situation but added for best practices
    model.train()
    for batch, (X, y) in enumerate(dataloader):
        # Compute prediction and loss
        pred = model(X)
        loss = loss_fn(pred, y)

        # Backpropagation
        loss.backward()
        optimizer.step()
        optimizer.zero_grad()

        if batch % 100 == 0:
            loss, current = loss.item(), batch * batch_size + len(X)
            print(f"loss: {loss:>7f}  [{current:>5d}/{size:>5d}]")

def test_loop(dataloader, model, loss_fn):
    # Set the model to evaluation mode - important for batch normalization and dropout layers
    # Unnecessary in this situation but added for best practices
    model.eval()
    size = len(dataloader.dataset)
    num_batches = len(dataloader)
    test_loss, correct = 0, 0

    # Evaluating the model with torch.no_grad() ensures that no gradients are computed during test mode
    # also serves to reduce unnecessary gradient computations and memory usage for tensors with requires_grad=True
    with torch.no_grad():
        for X, y in dataloader:
            pred = model(X)
            test_loss += loss_fn(pred, y).item()
            correct += (pred.argmax(1) == y).type(torch.float).sum().item()

    test_loss /= num_batches
    correct /= size
    print(f"Test Error: \n Accuracy: {(100*correct):>0.1f}%, Avg loss: {test_loss:>8f} \n")
```

Copy to clipboard

We initialize the loss function and optimizer, and pass it to `train_loop` and `test_loop`.
Feel free to increase the number of epochs to track the model’s improving performance.

```
loss_fn = nn.CrossEntropyLoss()
optimizer = torch.optim.SGD(model.parameters(), lr=learning_rate)

epochs = 10
for t in range(epochs):
    print(f"Epoch {t+1}\n-------------------------------")
    train_loop(train_dataloader, model, loss_fn, optimizer)
    test_loop(test_dataloader, model, loss_fn)
print("Done!")
```

Copy to clipboard

```
Epoch 1
-------------------------------
loss: 2.304587  [   64/60000]
loss: 2.286348  [ 6464/60000]
loss: 2.274027  [12864/60000]
loss: 2.264260  [19264/60000]
loss: 2.241716  [25664/60000]
loss: 2.219365  [32064/60000]
loss: 2.220220  [38464/60000]
loss: 2.197055  [44864/60000]
loss: 2.196571  [51264/60000]
loss: 2.151650  [57664/60000]
Test Error:
 Accuracy: 48.8%, Avg loss: 2.151950

Epoch 2
-------------------------------
loss: 2.168297  [   64/60000]
loss: 2.150551  [ 6464/60000]
loss: 2.096209  [12864/60000]
loss: 2.106180  [19264/60000]
loss: 2.047619  [25664/60000]
loss: 1.991165  [32064/60000]
loss: 2.015013  [38464/60000]
loss: 1.944549  [44864/60000]
loss: 1.954396  [51264/60000]
loss: 1.858523  [57664/60000]
Test Error:
 Accuracy: 57.5%, Avg loss: 1.869946

Epoch 3
-------------------------------
loss: 1.908793  [   64/60000]
loss: 1.873859  [ 6464/60000]
loss: 1.756977  [12864/60000]
loss: 1.794944  [19264/60000]
loss: 1.680021  [25664/60000]
loss: 1.630193  [32064/60000]
loss: 1.647089  [38464/60000]
loss: 1.560465  [44864/60000]
loss: 1.590943  [51264/60000]
loss: 1.468327  [57664/60000]
Test Error:
 Accuracy: 61.2%, Avg loss: 1.501634

Epoch 4
-------------------------------
loss: 1.570732  [   64/60000]
loss: 1.538576  [ 6464/60000]
loss: 1.389437  [12864/60000]
loss: 1.461775  [19264/60000]
loss: 1.341071  [25664/60000]
loss: 1.336515  [32064/60000]
loss: 1.343710  [38464/60000]
loss: 1.280685  [44864/60000]
loss: 1.319799  [51264/60000]
loss: 1.207912  [57664/60000]
Test Error:
 Accuracy: 62.9%, Avg loss: 1.245380

Epoch 5
-------------------------------
loss: 1.324850  [   64/60000]
loss: 1.309805  [ 6464/60000]
loss: 1.143787  [12864/60000]
loss: 1.250905  [19264/60000]
loss: 1.124508  [25664/60000]
loss: 1.148601  [32064/60000]
loss: 1.162665  [38464/60000]
loss: 1.110826  [44864/60000]
loss: 1.152740  [51264/60000]
loss: 1.058316  [57664/60000]
Test Error:
 Accuracy: 64.5%, Avg loss: 1.088980

Epoch 6
-------------------------------
loss: 1.161524  [   64/60000]
loss: 1.167509  [ 6464/60000]
loss: 0.985241  [12864/60000]
loss: 1.120713  [19264/60000]
loss: 0.994004  [25664/60000]
loss: 1.023025  [32064/60000]
loss: 1.051639  [38464/60000]
loss: 1.003374  [44864/60000]
loss: 1.042971  [51264/60000]
loss: 0.964911  [57664/60000]
Test Error:
 Accuracy: 65.8%, Avg loss: 0.988104

Epoch 7
-------------------------------
loss: 1.047038  [   64/60000]
loss: 1.074613  [ 6464/60000]
loss: 0.876145  [12864/60000]
loss: 1.033031  [19264/60000]
loss: 0.910944  [25664/60000]
loss: 0.932379  [32064/60000]
loss: 0.978117  [38464/60000]
loss: 0.931797  [44864/60000]
loss: 0.965158  [51264/60000]
loss: 0.900484  [57664/60000]
Test Error:
 Accuracy: 67.2%, Avg loss: 0.917691

Epoch 8
-------------------------------
loss: 0.961018  [   64/60000]
loss: 1.008253  [ 6464/60000]
loss: 0.796216  [12864/60000]
loss: 0.968616  [19264/60000]
loss: 0.853584  [25664/60000]
loss: 0.863224  [32064/60000]
loss: 0.924886  [38464/60000]
loss: 0.881842  [44864/60000]
loss: 0.907068  [51264/60000]
loss: 0.851946  [57664/60000]
Test Error:
 Accuracy: 68.4%, Avg loss: 0.865309

Epoch 9
-------------------------------
loss: 0.893247  [   64/60000]
loss: 0.956824  [ 6464/60000]
loss: 0.734902  [12864/60000]
loss: 0.918320  [19264/60000]
loss: 0.810968  [25664/60000]
loss: 0.809175  [32064/60000]
loss: 0.883354  [38464/60000]
loss: 0.845642  [44864/60000]
loss: 0.862286  [51264/60000]
loss: 0.813327  [57664/60000]
Test Error:
 Accuracy: 69.3%, Avg loss: 0.824519

Epoch 10
-------------------------------
loss: 0.838114  [   64/60000]
loss: 0.914592  [ 6464/60000]
loss: 0.686252  [12864/60000]
loss: 0.877900  [19264/60000]
loss: 0.777599  [25664/60000]
loss: 0.766460  [32064/60000]
loss: 0.849132  [38464/60000]
loss: 0.818248  [44864/60000]
loss: 0.827007  [51264/60000]
loss: 0.781430  [57664/60000]
Test Error:
 Accuracy: 70.6%, Avg loss: 0.791558

Done!
```

Copy to clipboard

## Further Reading [\#](https://docs.pytorch.org/tutorials/beginner/basics/optimization_tutorial.html\#further-reading "Link to this heading")

- [Loss Functions](https://pytorch.org/docs/stable/nn.html#loss-functions)

- [torch.optim](https://pytorch.org/docs/stable/optim.html)

- [Warmstart Training a Model](https://pytorch.org/tutorials/recipes/recipes/warmstarting_model_using_parameters_from_a_different_model.html)


**Total running time of the script:** (1 minutes 45.012 seconds)

[`Download Jupyter notebook: optimization_tutorial.ipynb`](https://docs.pytorch.org/tutorials/_downloads/91d72708edab956d7293bb263e2ab53f/optimization_tutorial.ipynb)

[`Download Python source code: optimization_tutorial.py`](https://docs.pytorch.org/tutorials/_downloads/0662a149d54bd776924742c96eb6282d/optimization_tutorial.py)

[`Download zipped: optimization_tutorial.zip`](https://docs.pytorch.org/tutorials/_downloads/1667c8f6aca240f9985540ba73f6cd3d/optimization_tutorial.zip)

On this page


PyTorch Libraries

- [ExecuTorch](https://docs.pytorch.org/executorch)
- [Helion](https://docs.pytorch.org/helion)
- [torchao](https://docs.pytorch.org/ao)
- [kineto](https://github.com/pytorch/kineto)
- [torchtitan](https://github.com/pytorch/torchtitan)
- [TorchRL](https://docs.pytorch.org/rl)
- [torchvision](https://docs.pytorch.org/vision)
- [torchaudio](https://docs.pytorch.org/audio)
- [tensordict](https://docs.pytorch.org/tensordict)
- [PyTorch on XLA Devices](https://docs.pytorch.org/xla)

## Docs

Access comprehensive developer documentation for PyTorch

[View Docs](https://docs.pytorch.org/docs/stable/index.html)

## Tutorials

Get in-depth tutorials for beginners and advanced developers

[View Tutorials](https://docs.pytorch.org/tutorials)

## Resources

Find development resources and get your questions answered

[View Resources](https://pytorch.org/resources)

To analyze traffic and optimize your experience, we serve cookies on this site. By clicking or navigating, you agree to allow our usage of cookies. As the current maintainers of this site, Facebook’s Cookies Policy applies. Learn more, including about available controls: [Cookies Policy](https://opensource.fb.com/legal/cookie-policy).

|     |     |
| --- | --- |
|  |  |

|     |     |
| --- | --- |
|  |  |
