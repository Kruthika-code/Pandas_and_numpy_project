Problem Statement:
Build a binary classification model from scratch using only NumPy to predict customer churn risk based 
on normalized account features (Tenure, Monthly_Spend, Support_Tickets).
import numpy as np

rng = np.random.default_rng(42)
n_samples, n_features = 1000, 3

X = rng.standard_normal((n_samples, n_features))
true_w = np.array([1.8, -1.2, 2.5])
true_b = -0.5

logits_true = X @ true_w + true_b + rng.normal(0, 0.5, size=n_samples)
y = (logits_true > 0).astype(np.float64)


def sigmoid(z):
    z_clipped = np.clip(z, -500, 500)
    return 1.0 / (1.0 + np.exp(-z_clipped))


def binary_cross_entropy(y_true, y_pred):
    eps = 1e-12
    p = np.clip(y_pred, eps, 1.0 - eps)
    return -np.mean(y_true * np.log(p) + (1.0 - y_true) * np.log(1.0 - p))


w = np.zeros(n_features, dtype=np.float64)
b = 0.0
lr = 0.1
epochs = 1000

for epoch in range(epochs + 1):
    z = X @ w + b
    y_hat = sigmoid(z)

    error = y_hat - y
    dw = (X.T @ error) / n_samples
    db = np.mean(error)

    w -= lr * dw
    b -= lr * db

    if epoch % 200 == 0:
        loss = binary_cross_entropy(y, y_hat)
        print(f"Epoch {epoch:4d} | BCE Loss: {loss:.4f}")

y_pred_labels = (sigmoid(X @ w + b) >= 0.5).astype(np.float64)
accuracy = np.mean(y_pred_labels == y) * 100

print("\nTrue Weights:   ", np.round(true_w, 3), "| True Bias:", true_b)
print("Learned Weights:", np.round(w, 3), "| Learned Bias:", round(b, 3))
print(f"Training Accuracy: {accuracy:.2f}%")

Epoch    0 | BCE Loss: 0.6931
Epoch  200 | BCE Loss: 0.2194
Epoch  400 | BCE Loss: 0.1729
Epoch  600 | BCE Loss: 0.1521
Epoch  800 | BCE Loss: 0.1397
Epoch 1000 | BCE Loss: 0.1312

True Weights:    [ 1.8 -1.2  2.5] | True Bias: -0.5
Learned Weights: [ 2.73  -1.865  3.914] | Learned Bias: -0.747
Training Accuracy: 97.10%
