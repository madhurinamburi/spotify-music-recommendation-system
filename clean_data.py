import pandas as pd

df = pd.read_csv("spotify_dataset.csv", low_memory=False)

# Keep only useful columns
df = df[['user_id', ' "artistname"', ' "trackname"', ' "playlistname"']]

# Rename columns
df.columns = ['user_id', 'artist_name', 'track_name', 'playlist_name']

# Remove missing values
df.dropna(inplace=True)

print(df.head())
print(df.shape)

# Save cleaned data
df.to_csv("clean_spotify.csv", index=False)