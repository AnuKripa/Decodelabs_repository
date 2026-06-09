import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Load dataset
movies = pd.read_csv("movies.csv")

# Convert genres into vectors
vectorizer = TfidfVectorizer()

tfidf_matrix = vectorizer.fit_transform(movies["genre"])

# User input
user_interest = input("Enter movie interest: ")

# Convert user interest to vector
user_vector = vectorizer.transform([user_interest])

# Similarity calculation
similarity = cosine_similarity(user_vector, tfidf_matrix)

# Get best matches
scores = similarity.flatten()

movies["score"] = scores

recommended = movies.sort_values(by="score", ascending=False)

print("\nRecommended Movies:\n")

for index, row in recommended.head(5).iterrows():
    print(f"{row['title']}  --> Match Score: {row['score']:.2f}")