from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Two questions to compare
question1 = input("Enter first question: ")
question2 = input("Enter second question: ")

# Convert text into numerical vectors
vectorizer = TfidfVectorizer()

vectors = vectorizer.fit_transform([question1, question2])

# Calculate similarity
similarity = cosine_similarity(vectors[0:1], vectors[1:2])

score = similarity[0][0]

print("Similarity Score:", score)

# Decide if they are duplicates
if score > 0.7:
    print("These questions are likely DUPLICATES.")
else:
    print("These questions are DIFFERENT.")