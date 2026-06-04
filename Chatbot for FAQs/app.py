import streamlit as st
import json
import nltk
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import string

# Download NLTK data (cache it so it only runs once)
@st.cache_resource
def download_nltk_data():
    try:
        nltk.download('punkt')
        nltk.download('punkt_tab')
        nltk.download('stopwords')
        nltk.download('wordnet')
    except Exception as e:
        st.error(f"Error downloading NLTK data: {e}")

download_nltk_data()

# Initialize NLTK tools
lemmatizer = WordNetLemmatizer()
stop_words = set(stopwords.words('english'))

def preprocess_text(text):
    """
    Tokenizes, lowercases, removes punctuation, stopwords, and lemmatizes the text.
    """
    text = text.lower()
    text = text.translate(str.maketrans('', '', string.punctuation))
    tokens = word_tokenize(text)
    processed_tokens = [lemmatizer.lemmatize(word) for word in tokens if word not in stop_words]
    return " ".join(processed_tokens)

# Load FAQs
@st.cache_data
def load_faqs():
    with open('faqs.json', 'r') as f:
        data = json.load(f)
    return data['faqs']

faqs = load_faqs()

# Preprocess FAQ questions
@st.cache_data
def get_processed_faqs():
    faq_questions = [faq['question'] for faq in faqs]
    faq_answers = [faq['answer'] for faq in faqs]
    processed_faq_questions = [preprocess_text(q) for q in faq_questions]
    return faq_questions, faq_answers, processed_faq_questions

faq_questions, faq_answers, processed_faq_questions = get_processed_faqs()

# Initialize TF-IDF Vectorizer
@st.cache_resource
def get_vectorizer_and_matrix(processed_docs):
    vectorizer = TfidfVectorizer()
    tfidf_matrix = vectorizer.fit_transform(processed_docs)
    return vectorizer, tfidf_matrix

vectorizer, tfidf_matrix = get_vectorizer_and_matrix(processed_faq_questions)

def get_best_match(user_query, threshold=0.1):
    processed_query = preprocess_text(user_query)
    
    # If the user enters something that gets completely removed by preprocessing (e.g., only stopwords)
    if not processed_query.strip():
        return "Please ask a more specific question."
        
    query_vector = vectorizer.transform([processed_query])
    
    # Calculate cosine similarity
    similarities = cosine_similarity(query_vector, tfidf_matrix)
    
    # Get the index of the most similar question
    best_match_idx = similarities.argmax()
    best_score = similarities[0, best_match_idx]
    
    if best_score > threshold:
        return faq_answers[best_match_idx]
    else:
        return "I'm sorry, I couldn't find an answer to that question in my FAQs. Could you try rephrasing?"

# --- Streamlit UI ---
st.set_page_config(page_title="FAQ Chatbot", page_icon="💬", layout="centered")

st.title("FAQ Chatbot 💬")
st.markdown("Ask me anything about our services, shipping, returns, and more!")

# Initialize chat history
if "messages" not in st.session_state:
    # Add a greeting message
    st.session_state.messages = [{"role": "assistant", "content": "Hello! How can I help you today?"}]

# Display chat messages from history on app rerun
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# React to user input
if prompt := st.chat_input("What is your question?"):
    # Display user message in chat message container
    st.chat_message("user").markdown(prompt)
    # Add user message to chat history
    st.session_state.messages.append({"role": "user", "content": prompt})

    # Get bot response
    response = get_best_match(prompt)
    
    # Display assistant response in chat message container
    with st.chat_message("assistant"):
        st.markdown(response)
    # Add assistant response to chat history
    st.session_state.messages.append({"role": "assistant", "content": response})
