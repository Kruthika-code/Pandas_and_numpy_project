Project Scenario:
You are building the inference core of an edge-AI customer-churn classifier in pure NumPy—no PyTorch or TensorFlow allowed. 
Given a mini-batch of 4 customer feature vectors (3 input features each), 
  pass the batch forward through a 2-layer neural network (Input(3) -> Hidden(4, ReLU) -> Output(2, Softmax)),
compute predicted class probabilities ([Stay, Churn]), determine predicted class labels (np.argmax), 
and calculate the numerical-stability-safe Categorical Cross-Entropy Loss

import numpy as np

# Project Scenario:
# Implement a pure-NumPy 2-layer neural network forward pass (Linear -> ReLU -> Linear -> Softmax)
# and compute batch cross-entropy loss for a 4-customer churn mini-batch.

# Input mini-batch X: 4 customers x 3 normalized features
X = np.array([
    [ 0.5, -1.2,  0.8],
    [-0.9,  0.4, -0.3],
    [ 1.4,  0.7, -1.1],
    [-0.2, -0.8,  1.2]
], dtype=float)

# True one-hot labels Y: [Stay, Churn]
Y_true = np.array([
    [1, 0],  # Customer 0: Stay
    [0, 1],  # Customer 1: Churn
    [1, 0],  # Customer 2: Stay
    [0, 1]   # Customer 3: Churn
], dtype=float)

# Pre-trained layer weights and biases
W1 = np.array([
    [ 0.6, -0.4,  0.8,  0.2],
    [-0.5,  0.9, -0.3,  0.7],
    [ 0.3,  0.2, -0.6,  0.5]
])
b1 = np.array([0.1, -0.1, 0.2, 0.0])

W2 = np.array([
    [ 0.7, -0.6],
    [-0.5,  0.8],
    [ 0.9, -0.4],
    [-0.3,  0.6]
])
b2 = np.array([0.05, -0.05])

# Tasks:
# 1. Hidden Layer Forward Pass:
#    Compute linear pre-activation `Z1 = X @ W1 + b1` and apply ReLU activation
#    `A1 = np.maximum(0, Z1)`. Print `np.round(A1, 3)`.
Z1 = X @ W1 + b1
A1 = np.maximum(0, Z1)
print("Hidden Layer ReLU Activations (A1):\n", np.round(A1, 3))

# 2. Output Layer & Numerically Stable Softmax:
#    Compute output logits `Z2 = A1 @ W2 + b2`.
#    Shift logits per row for numerical stability (`shifted_Z2 = Z2 - np.max(Z2, axis=1, keepdims=True)`),
#    exponentiate `exp_Z2 = np.exp(shifted_Z2)`, and normalize rows to get class probabilities:
#    `probs = exp_Z2 / np.sum(exp_Z2, axis=1, keepdims=True)`. Print `np.round(probs, 4)`.
Z2 = A1 @ W2 + b2
shifted_Z2 = Z2 - np.max(Z2, axis=1, keepdims=True)
exp_Z2 = np.exp(shifted_Z2)
probs = exp_Z2 / np.sum(exp_Z2, axis=1, keepdims=True)
print("\nPredicted Class Probabilities [Stay, Churn]:\n", np.round(probs, 4))

# 3. Extract predicted classes `pred_classes = np.argmax(probs, axis=1)` and compare with
#    `true_classes = np.argmax(Y_true, axis=1)` to compute batch accuracy (%).
pred_classes = np.argmax(probs, axis=1)
true_classes = np.argmax(Y_true, axis=1)
accuracy = np.mean(pred_classes == true_classes) * 100

print("\nPredicted Classes:", pred_classes)
print("True Classes     :", true_classes)
print(f"Batch Accuracy   : {accuracy:.1f}%")

# 4. Compute mean Cross-Entropy Loss:
#    `loss = -np.mean(np.sum(Y_true * np.log(probs + 1e-12), axis=1))` rounded to 4 decimal places.
loss = round(float(-np.mean(np.sum(Y_true * np.log(probs + 1e-12), axis=1))), 4)
print("Cross-Entropy Loss:", loss)

Hidden Layer ReLU Activations (A1):
 [[1.24 0.   0.48 0.  ]
 [0.   0.56 0.   0.  ]
 [0.26 0.   1.77 0.22]
 [0.74 0.   0.   0.  ]]

Predicted Class Probabilities [Stay, Churn]:
 [[0.9118 0.0882]
 [0.348  0.652 ]
 [0.927  0.073 ]
 [0.7431 0.2569]]

Predicted Classes: [0 1 0 0]
True Classes     : [0 1 0 1]
Batch Accuracy   : 75.0%
Cross-Entropy Loss: 0.4887
