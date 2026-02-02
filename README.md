🎬 IMDB Sentiment Analyzer
A deep learning-powered web application that predicts whether a movie review is Positive or Negative using a Recurrent Neural Network (RNN) trained on the IMDB dataset.
Show Image
🌟 Features

Real-time Sentiment Analysis: Instantly classify movie reviews as positive or negative
Interactive UI: Beautiful gradient-based interface with hover effects
Visual Feedback: Sentiment meter showing prediction confidence
Deep Learning Powered: Uses SimpleRNN architecture with 128-dimensional embeddings
Pre-trained Model: Trained on 25,000 IMDB movie reviews

🚀 Live Demo
Visit the live application: ujjwal-rnn.streamlit.app
📸 Screenshots
The application features:

Clean, intuitive text input area for movie reviews
Color-coded sentiment cards (Green for Positive, Red for Negative)
Animated sentiment meter displaying prediction confidence
Responsive design with gradient backgrounds

🛠️ Technologies Used

Python 3.11 - Core programming language
TensorFlow 2.15.0 - Deep learning framework
Keras - High-level neural networks API
Streamlit - Web application framework
NumPy - Numerical computing
Pandas - Data manipulation
Scikit-learn - Machine learning utilities

🏗️ Model Architecture
The sentiment analyzer uses a Sequential model with the following layers:

Embedding Layer: 128-dimensional word embeddings
SimpleRNN Layer: 128 units for sequence processing
Dense Layer: Single output unit with sigmoid activation

Model Summary:

Total Parameters: 1,313,025 (5.01 MB)
Input Length: 500 words (padded sequences)
Vocabulary Size: 10,000 most frequent words

📦 Installation
Prerequisites

Python 3.8 or higher
pip package manager

Setup Instructions

Clone the repository

bash   git clone <your-repository-url>
   cd imdb-sentiment-analyzer

Create a virtual environment (recommended)

bash   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate

Install dependencies

bash   pip install -r requirements.txt

Ensure model file is present

The trained model simple_rnn_imdb.h5 should be in the project root directory


Run the application

bash   streamlit run main.py

Access the app

Open your browser and navigate to http://localhost:8501



📁 Project Structure
imdb-sentiment-analyzer/
│
├── main.py                 # Streamlit web application
├── simple_rnn_imdb.h5      # Pre-trained RNN model
├── requirements.txt        # Project dependencies
│
├── embedding.ipynb         # Notebook for embedding analysis
├── simplernn.ipynb         # Notebook for model training
├── prediction.ipynb        # Notebook for testing predictions
│
└── README.md              # Project documentation
🎯 How to Use

Open the application in your web browser
Type or paste your movie review in the text area
Click "Classify 🎯" button
View the results:

Sentiment label (Positive 😊 or Negative 😞)
Confidence score displayed as a percentage
Visual sentiment meter



Example Reviews
Positive Review:
This movie was fantastic! The acting was great and the plot was thrilling.
Negative Review:
Terrible movie. Poor acting and boring storyline. Complete waste of time.
📊 Model Performance
The model was trained on the IMDB dataset containing:

25,000 training reviews
25,000 testing reviews
Binary classification (Positive/Negative)

🔧 Customization
Modify Styling
Edit the CSS in main.py within the st.markdown() block to customize:

Background gradients
Card colors
Button styles
Font sizes and families

Adjust Model Parameters
To retrain the model with different parameters, modify simplernn.ipynb:

Embedding dimensions
RNN units
Sequence length
Vocabulary size

📝 Code Explanation
Preprocessing Pipeline
pythondef preprocess_text(text):
    words = text.lower().split()
    encoded_review = [word_index.get(word, 2) + 3 for word in words]
    padded_review = sequence.pad_sequences([encoded_review], maxlen=500)
    return padded_review

Converts text to lowercase
Splits into individual words
Encodes words using IMDB word index
Pads sequences to fixed length (500)

Prediction Logic
pythonprediction = model.predict(preprocessed_input)[0][0]
sentiment = 'Positive 😊' if prediction > 0.5 else 'Negative 😞'

Threshold of 0.5 for binary classification
Output between 0 (Negative) and 1 (Positive)

🐛 Troubleshooting
Common Issues
Issue: Model file not found
Solution: Ensure simple_rnn_imdb.h5 is in the project root directory
Issue: TensorFlow compatibility errors
Solution: Install the exact version specified in requirements.txt
pip install tensorflow==2.15.0
Issue: Port already in use
Solution: Run Streamlit on a different port
streamlit run main.py --server.port 8502
👨‍💻 Author
Ujjwal Kumar Ray

Created this project as part of a Deep Learning NLP course
Implements modern deep learning techniques for sentiment analysis

📄 License
This project is available for educational and personal use.
🙏 Acknowledgments

IMDB dataset from Stanford AI Lab
TensorFlow and Keras teams for the deep learning framework
Streamlit for the amazing web framework

🔮 Future Enhancements

 Add support for neutral sentiment
 Implement attention mechanisms
 Add batch prediction for multiple reviews
 Export prediction history
 Multi-language support
 Model comparison feature (LSTM vs GRU vs SimpleRNN)
 Real-time training metrics visualization

📞 Contact & Support
For questions, issues, or suggestions:

Open an issue in the repository
Visit the live app: ujjwal-rnn.streamlit.app
