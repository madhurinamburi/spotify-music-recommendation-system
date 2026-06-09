import pandas as pd

df = pd.read_csv("clean_spotify.csv")

sample_df = df.sample(n=50000, random_state=42)

sample_df.to_csv("spotify_sample.csv", index=False)

print(sample_df.shape)