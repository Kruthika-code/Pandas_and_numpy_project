import numpy as np

movies = np.array([
    "Inception",
    "Interstellar",
    "The Dark Knight",
    "Toy Story",
    "Finding Nemo",
    "Superbad",
    "The Hangover",
    "Blade Runner 2049"
])

users = np.array(["Aarav", "Diya", "Kabir"])

movie_features = np.array([
    [5, 4, 1, 0, 1],
    [5, 3, 1, 0, 0],
    [4, 5, 1, 0, 0],
    [0, 1, 5, 5, 0],
    [0, 1, 4, 5, 1],
    [0, 1, 5, 0, 2],
    [0, 2, 5, 0, 1],
    [5, 3, 0, 0, 2]
], dtype=float)

user_profiles = np.array([
    [5, 4, 0, 0, 1],
    [0, 1, 5, 5, 0],
    [2, 4, 4, 0, 1]
], dtype=float)

watched_mask = np.array([
    [True, False, False, False, False, False, False, False],
    [False, False, False, True, False, False, False, False],
    [False, False, False, False, False, True, False, False]
])

movie_norms = np.linalg.norm(movie_features, axis=1, keepdims=True)
user_norms = np.linalg.norm(user_profiles, axis=1, keepdims=True)

movies_normalized = movie_features / movie_norms
users_normalized = user_profiles / user_norms

similarity_matrix = users_normalized @ movies_normalized.T

masked_similarity = np.where(watched_mask, -1.0, similarity_matrix)

top_k = 3
top_indices = np.argsort(masked_similarity, axis=1)[:, ::-1][:, :top_k]

print("Cosine Similarity Matrix (Users x Movies):")
print(np.round(similarity_matrix, 3))

print("\nTop 3 Recommendations per User:")
for i, user in enumerate(users):
    rec_indices = top_indices[i]
    rec_titles = movies[rec_indices]
    rec_scores = np.round(similarity_matrix[i, rec_indices], 3)
    print(f"{user}:")
    for title, score in zip(rec_titles, rec_scores):
        print(f"  - {title} (similarity: {score})")
