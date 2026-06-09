import pandas as pd
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity

print("Loading Data...")

# Load dataset
df = pd.read_csv("data/spotify_sample.csv")

# Create interaction column
df["interaction"] = 1

# Create User-Song Matrix
user_song_matrix = df.pivot_table(
    index="user_id",
    columns="track_name",
    values="interaction",
    fill_value=0
)

print("User-Song Matrix Shape:")
print(user_song_matrix.shape)

# Calculate Similarity
print("\nCalculating Similarity...")

similarity_matrix = cosine_similarity(user_song_matrix)

print("Similarity Matrix Shape:")
print(similarity_matrix.shape)

# Recommendation Function
def recommend_songs(user_id, top_n=10):

    if user_id not in user_song_matrix.index:
        return []

    user_idx = user_song_matrix.index.get_loc(user_id)

    similarity_scores = similarity_matrix[user_idx]

    similar_users = np.argsort(similarity_scores)[::-1][1:11]

    recommendations = set()

    for idx in similar_users:

        songs = user_song_matrix.iloc[idx]

        liked_songs = songs[songs > 0].index

        recommendations.update(liked_songs)

    return list(recommendations)[:top_n]


# Test User
test_user = user_song_matrix.index[0]

print("\nTest User:")
print(test_user)

print("\nRecommended Songs:")

for i, song in enumerate(recommend_songs(test_user), start=1):
    print(f"{i}. {song}")