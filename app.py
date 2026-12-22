import streamlit as st
import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB

@st.cache_resource  # train once, then reuse
def train():
    data = pd.read_csv("spam.csv", encoding="latin-1")
    vectorizer = CountVectorizer()
    model = MultinomialNB()
    model.fit(vectorizer.fit_transform(data["v2"]), data["v1"])
    return vectorizer, model

vectorizer, model = train()

st.title("Spam Message Detector")
msg = st.text_area("Type or paste a message")

if st.button("Check"):
    words = vectorizer.transform([msg])
    if not msg.strip():
        st.warning("Please type a message first.")
    elif words.nnz == 0:  # no known words or numbers
        st.info("I don't recognise this, so I can't judge it.")
    elif model.predict(words)[0] == "spam":
        st.error("This looks like SPAM")
    else:
        st.success("This looks NOT SPAM")
