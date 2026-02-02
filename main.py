# ---------------- Libraries ----------------
import numpy as np
import tensorflow as tf
from tensorflow.keras.datasets import imdb
from tensorflow.keras.preprocessing import sequence
from tensorflow.keras.models import load_model
import streamlit as st

# ---------------- Load Model ----------------
word_index = imdb.get_word_index()
reverse_word_index = {value: key for key, value in word_index.items()}
model = load_model('simple_rnn_imdb.h5')

# ---------------- Helper Functions ----------------
def preprocess_text(text):
    words = text.lower().split()
    encoded_review = [word_index.get(word, 2) + 3 for word in words]
    padded_review = sequence.pad_sequences([encoded_review], maxlen=500)
    return padded_review

# ---------------- Page Config ----------------
st.set_page_config(
    page_title="IMDB Sentiment Analyzer",
    page_icon="🎬",
    layout="wide"
)

# ---------------- Sidebar ----------------
st.sidebar.title("🎬 IMDB Sentiment Analyzer")
st.sidebar.markdown("""
### Created By
**Ujjwal Kumar Ray**  

### Technologies Used
- Python 🐍  
- TensorFlow & Keras 🤖  
- IMDB Dataset 🎥  
- Streamlit 🌐  

### About
This project predicts whether a movie review is **Positive** or **Negative** using a **Recurrent Neural Network (RNN)** trained on IMDB dataset.

### How to Use
1. Type or paste your movie review in the main input box.  
2. Click **Classify 🎯**.  
3. See the result with a colorful card and sentiment meter.
""")

# ---------------- Gradient Background & Styles ----------------
st.markdown("""
<style>
body {
    background: linear-gradient(135deg, #f6d365 0%, #fda085 100%);
}
textarea {
    background-color: #fff8dc;
    border-radius: 12px;
    padding: 12px;
    font-size:16px;
}
button {
    background-color: #ff6f61;
    color: white;
    font-weight: bold;
    border-radius: 12px;
    padding: 10px 25px;
    font-size:16px;
}
.card {
    border-radius: 20px;
    padding: 25px;
    box-shadow: 0 12px 30px rgba(0,0,0,0.35);
    text-align: center;
    font-family: 'Segoe UI', sans-serif;
    margin-top: 25px;
    transition: transform 0.3s;
}
.card:hover {
    transform: scale(1.03);
}
.bar-container {
    width: 100%;
    background-color: #eee;
    border-radius: 25px;
    margin-top: 15px;
}
.bar {
    height: 35px;
    border-radius: 25px;
    text-align: right;
    padding-right: 15px;
    color: white;
    font-weight: bold;
    font-size:16px;
}
</style>
""", unsafe_allow_html=True)

# ---------------- Main Page ----------------
st.markdown("<h1 style='text-align:center; color:#ff3f3f;'>🎬 IMDB Sentiment Analyzer</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align:center; color:#333;'>Type your movie review below and watch the magic happen!</p>", unsafe_allow_html=True)

# Columns: left (small, for spacing), right (main interactive area)
col1, col2 = st.columns([1,3])

with col2:
    user_input = st.text_area("Your Movie Review:", height=180)

    if st.button('Classify 🎯'):
        if user_input.strip() != "":
            preprocessed_input = preprocess_text(user_input)
            prediction = model.predict(preprocessed_input)[0][0]

            # Determine sentiment
            if prediction > 0.5:
                sentiment = 'Positive 😊'
                color = '#4CAF50'
            else:
                sentiment = 'Negative 😞'
                color = '#F44336'

            # Sentiment meter width (percentage)
            bar_width = int(prediction * 100)

            # Creative card display
            st.markdown(f"""
            <div class="card" style="background: linear-gradient(135deg, #fdfbfb 0%, {color} 100%);">
                <h2>{sentiment}</h2>
                <div class="bar-container">
                    <div class="bar" style="width:{bar_width}%; background-color:{color};">{prediction:.2%}</div>
                </div>
                <p style="margin-top:15px; font-style: italic;">"{user_input}"</p>
            </div>
            """, unsafe_allow_html=True)

        else:
            st.warning('⚠️ Please type a review to classify!')
