import numpy as np

rng = np.random.default_rng(42)

cluster_a = rng.normal(loc=[2.0, 2.0], scale=0.6, size=(40, 2))
cluster_b = rng.normal(loc=[8.0, 3.0], scale=0.7, size=(40, 2))
cluster_c = rng.normal(loc=[5.0, 8.0], scale=0.6, size=(40, 2))

points = np.vstack([cluster_a, cluster_b, cluster_c])

k = 3
max_iters = 100
init_indices = rng.choice(len(points), size=k, replace=False)
centroids = points[init_indices].copy()

for iteration in range(1, max_iters + 1):
    distances = np.linalg.norm(points[:, np.newaxis, :] - centroids[np.newaxis, :, :], axis=2)
    labels = np.argmin(distances, axis=1)

    new_centroids = np.array([
        points[labels == c].mean(axis=0) if np.any(labels == c) else centroids[c]
        for c in range(k)
    ])

    if np.allclose(centroids, new_centroids):
        print(f"Converged at iteration {iteration}")
        break

    centroids = new_centroids

assigned_distances = np.linalg.norm(points - centroids[labels], axis=1)
inertia = np.sum(assigned_distances ** 2)

counts = np.bincount(labels, minlength=k)

print("\nFinal Centroids:")
print(np.round(centroids, 3))

print("\nPoints per Cluster:")
for c in range(k):
    print(f"Cluster {c}: {counts[c]} points")

print(f"\nFinal Inertia (WCSS): {inertia:.2f}")
