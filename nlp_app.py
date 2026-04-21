import streamlit as st
from nltk.stem.wordnet import WordNetLemmatizer
from textblob import TextBlob
import re
import nltk

st.set_page_config(page_title="Sentiment Analyzer", page_icon="📝")
st.title("NLP Sentiment Analyzer")
st.subheader("Enter text below and click Analyze")

# Make sure required NLTK resources are available
nltk.download("wordnet")
nltk.download("omw-1.4")

text = st.text_area("Input Text", height=200, placeholder="Type or paste text here...")

if st.button("Analyze"):
    if text.strip() == "":
        st.warning("Please enter some text before clicking Analyze.")
    else:
        # Keeping only text and digits
        cleaned_text = re.sub(r"[^A-Za-z0-9]", " ", text)
        # Removes Whitespaces / possessives
        cleaned_text = re.sub(r"\'s", " ", cleaned_text)
        # Removing links if any
        cleaned_text = re.sub(r"http\S+", " link ", cleaned_text)
        # Removes numbers
        cleaned_text = re.sub(r"\b\d+(?:\.\d+)?\s+", "", cleaned_text)
        # Splitting text
        cleaned_text = cleaned_text.split()

        # Lemmatizer
        lemmatizer = WordNetLemmatizer()
        lemmatized_words = [lemmatizer.lemmatize(word) for word in cleaned_text]
        cleaned_text = " ".join(lemmatized_words)

        blob = TextBlob(cleaned_text)
        result = blob.sentiment.polarity

        st.write("Cleaned Text:", cleaned_text)

        if result > 0:
            st.success("Happy : :blush:")
            sentiment_label = "Positive"
        elif result < 0:
            st.warning("Sad : :disappointed:")
            sentiment_label = "Negative"
        else:
            st.info("Confused : :confused:")
            sentiment_label = "Neutral"

        st.success("Predicted Sentiment is: {}".format(sentiment_label))
        st.success("Polarity Score is: {}".format(result))
