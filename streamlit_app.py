import streamlit as st
import pandas as pd
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity

# Load Data
df = pd.read_csv("data/spotify_sample.csv")

df["interaction"] = 1

# User-Song Matrix
user_song_matrix = df.pivot_table(
    index="user_id",
    columns="track_name",
    values="interaction",
    fill_value=0
)

# Similarity Matrix
similarity_matrix = cosine_similarity(user_song_matrix)

# Recommendation Function
def recommend_songs(user_id, top_n=10):

    if user_id not in user_song_matrix.index:
        return ["User Not Found"]

    user_idx = user_song_matrix.index.get_loc(user_id)

    similarity_scores = similarity_matrix[user_idx]

    similar_users = np.argsort(similarity_scores)[::-1][1:11]

    recommendations = set()

    for idx in similar_users:

        songs = user_song_matrix.iloc[idx]

        liked_songs = songs[songs > 0].index

        recommendations.update(liked_songs)

    return list(recommendations)[:top_n]


# UI
st.title("🎵 Spotify Music Recommendation System")

user_id = st.text_input("Enter User ID")

if st.button("Recommend Songs"):

    songs = recommend_songs(user_id)

    st.subheader("Recommended Songs")

    for song in songs:
        st.write(song)