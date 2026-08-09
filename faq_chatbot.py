import json
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Load FAQs from JSON file
with open("faqs.json", "r") as file:
    faqs = json.load(file)

questions = list(faqs.keys())
answers = list(faqs.values())

vectorizer = TfidfVectorizer()
X = vectorizer.fit_transform(questions)

def get_answer(user_query):
    user_vec = vectorizer.transform([user_query])
    similarity = cosine_similarity(user_vec, X)
    best_match_idx = similarity.argmax()
    
    if similarity[0, best_match_idx] < 0.2:
        return "I'm sorry, I don't understand that question."
    
    return answers[best_match_idx]

print("FAQ Chatbot is running! Type 'exit' to quit.")
while True:
    user_input = input("You: ")
    if user_input.lower() == 'exit':
        break
    response = get_answer(user_input)
    print("Bot:", response)