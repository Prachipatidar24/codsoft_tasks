import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity
from sklearn.preprocessing import StandardScaler

movies = pd.DataFrame({
    'movie_id': [1, 2, 3, 4, 5],
    'title': ['Action Movie', 'Romantic Movie', 'Sci-Fi Movie', 'Comedy Movie', 'Horror Movie'],
    'genre_action': [1, 0, 0, 0, 0],
    'genre_romance': [0, 1, 0, 0, 0],
    'genre_sci-fi': [0, 0, 1, 0, 0],
    'genre_comedy': [0, 0, 0, 1, 0],
    'genre_horror': [0, 0, 0, 0, 1]
})

user_preferences = [1, 0, 1, 0, 0]

scaler = StandardScaler()
movies_scaled = scaler.fit_transform(movies.iloc[:, 2:])
user_pref_scaled = scaler.transform([user_preferences])

similarities = cosine_similarity(movies_scaled, user_pref_scaled).flatten()

recommendations = movies.iloc[similarities.argsort()[::-1]]

print("Recommended movies based on your preferences:")
for index, row in recommendations.iterrows():
    print(f"{row['title']} (Similarity: {similarities[index]:.2f})")