import json
import random
import nltk
from nltk.stem import PorterStemmer

import nltk

# These lines ensure all necessary NLP data is downloaded automatically
nltk.download('punkt')
nltk.download('punkt_tab')
nltk.download('stopwords')

# Download necessary NLP data
nltk.download('punkt')

# 1. Load the Data
# This opens your intents.json file so the bot can read your patterns.
with open('intents.json', 'r') as file:
    data = json.load(file)

# 2. Initialize the Stemmer
# Stemming reduces words to their root (e.g., "coding" becomes "code").
stemmer = PorterStemmer()

def clean_up_sentence(sentence):
    # Tokenization: Breaking the sentence into individual words.
    sentence_words = nltk.word_tokenize(sentence.lower())
    # Stemming: Reducing words to root form.
    sentence_words = [stemmer.stem(word) for word in sentence_words]
    return sentence_words

# 3. SMARTER Matching Logic
def get_response(user_input):
    # Step A: Clean user input (tokenize, remove stop words, stem)
    user_words = clean_up_sentence(user_input)
    
    best_tag = None
    max_overlap = 0

    for intent in data['intents']:
        for pattern in intent['patterns']:
            # Step B: Clean the pattern from JSON the EXACT SAME WAY
            pattern_words = clean_up_sentence(pattern)
            
            # Count how many stemmed words match
            overlap = len(set(user_words) & set(pattern_words))
            
            if overlap > max_overlap:
                max_overlap = overlap
                best_tag = intent['tag']
    
    # Return a random response from the best matching tag
    if best_tag and max_overlap > 0:
        for intent in data['intents']:
            if intent['tag'] == best_tag:
                return random.choice(intent['responses'])
    
    return "I'm sorry, I don't understand that. Could you try rephrasing?"
# 4. The Chat Loop
print("Bot: Hello! I am your AI assistant. Type 'quit' to exit.")
while True:
    message = input("You: ")
    if message.lower() == "quit":
        break
    
    response = get_response(message)
    print(f"Bot: {response}")

# 3. IMPROVED Matching Logic
def get_response(user_input):
    user_words = clean_up_sentence(user_input)
    
    best_match_tag = None
    max_overlap = 0

    for intent in data['intents']:
        for pattern in intent['patterns']:
            pattern_words = clean_up_sentence(pattern)
            # Find how many words from the user match the pattern
            overlap = len(set(user_words) & set(pattern_words))
            
            # If this pattern has more matches than the previous best, save it
            if overlap > max_overlap:
                max_overlap = overlap
                best_match_tag = intent['tag']
    
    # If we found a match, pick a response from that tag
    if best_match_tag:
        for intent in data['intents']:
            if intent['tag'] == best_match_tag:
                return random.choice(intent['responses'])
    
    return "I'm sorry, I don't understand that. Could you try rephrasing?"

from nltk.corpus import stopwords
stop_words = set(stopwords.words('english'))

def clean_up_sentence(sentence):
    sentence_words = nltk.word_tokenize(sentence.lower())
    # Filter out stop words and stem the rest
    sentence_words = [stemmer.stem(w) for w in sentence_words if w not in stop_words]
    return sentence_words