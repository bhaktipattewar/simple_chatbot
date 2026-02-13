import streamlit as st
import json
import random
import nltk
from nltk.stem import PorterStemmer

# Load NLTK resources
nltk.download('punkt_tab', quiet=True)

# Load data
with open('intents.json', 'r') as file:
    data = json.load(file)

stemmer = PorterStemmer()

def clean_up_sentence(sentence):
    words = nltk.word_tokenize(sentence.lower())
    return [stemmer.stem(w) for w in words]

def get_response(user_input):
    user_words = clean_up_sentence(user_input)
    best_tag = None
    max_overlap = 0
    for intent in data['intents']:
        for pattern in intent['patterns']:
            pattern_words = clean_up_sentence(pattern)
            overlap = len(set(user_words) & set(pattern_words))
            if overlap > max_overlap:
                max_overlap, best_tag = overlap, intent['tag']
    if best_tag and max_overlap > 0:
        for intent in data['intents']:
            if intent['tag'] == best_tag:
                return random.choice(intent['responses'])
    return "I'm sorry, I don't understand that."

# STREAMLIT UI
st.title("🤖 My AI Chatbot Project")
st.write("This is my final year minor project demonstration.")

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("Ask me something..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    response = get_response(prompt)
    with st.chat_message("assistant"):
        st.markdown(response)
    st.session_state.messages.append({"role": "assistant", "content": response})