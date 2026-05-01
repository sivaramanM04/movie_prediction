import streamlit as st
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Title
st.title("🎬 Movie Recommendation System")

# Load dataset
data = pd.read_csv("tmdb_5000_movies.csv")

# Clean data
data['overview'] = data['overview'].fillna('')

# TF-IDF
vectorizer = TfidfVectorizer(stop_words='english')
tfidf_matrix = vectorizer.fit_transform(data['overview'])

# Similarity
similarity = cosine_similarity(tfidf_matrix)

# Index mapping
indices = pd.Series(data.index, index=data['title'].str.lower()).drop_duplicates()

# Input box
movie_name = st.text_input("Enter a movie name")

# Recommendation function
def recommend(movie):
    movie = movie.lower()

    if movie not in indices:
        st.write("❌ Movie not found")
        return

    idx = indices[movie]
    scores = list(enumerate(similarity[idx]))
    scores = sorted(scores, key=lambda x: x[1], reverse=True)[1:6]

    st.subheader("🎯 Recommended Movies:")
    for i in scores:
        st.write("✔", data.iloc[i[0]]['title'])

# Button
if st.button("Recommend"):
    recommend(movie_name) 