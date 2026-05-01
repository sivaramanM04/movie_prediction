# Movie Recommendation System (Content-Based)

import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Step 1: Load dataset
data = pd.read_csv("tmdb_5000_movies.csv")

# Step 2: Clean data
data['overview'] = data['overview'].fillna('')

# Step 3: Convert text to numerical vectors
vectorizer = TfidfVectorizer(stop_words='english')
tfidf_matrix = vectorizer.fit_transform(data['overview'])

# Step 4: Compute similarity matrix
similarity = cosine_similarity(tfidf_matrix)

# Step 5: Create a mapping of movie titles
indices = pd.Series(data.index, index=data['title'].str.lower()).drop_duplicates()

# Step 6: Recommendation function
def recommend(movie_name, num_recommendations=5):
    movie_name = movie_name.lower()

    if movie_name not in indices:
        print("\n❌ Movie not found. Check the spelling. Try another name.")
        return

    idx = indices[movie_name]

    # Get similarity scores
    scores = list(enumerate(similarity[idx]))

    # Sort movies based on similarity score
    scores = sorted(scores, key=lambda x: x[1], reverse=True)

    # Get top recommendations (excluding itself)
    top_movies = scores[1:num_recommendations+1]

    print(f"\n🎬 Top {num_recommendations} movies similar to '{movie_name.title()}':\n")

    for i, score in top_movies:
        print(f"✔ {data.iloc[i]['title']}  (Score: {round(score, 3)})")

# Step 7: User input loop
if __name__ == "__main__":
    print("🎥 Movie Recommendation System")
    print("Type 'exit' to quit")

    while True:
        user_input = input("\nEnter a movie name: ")

        if user_input.lower() == 'exit':
            print("👋 Exiting...")
            break

        recommend(user_input)    