# Spam Message Detector

A machine learning web app that predicts whether an English SMS message is spam.

**Live demo:** https://spam-detector-dsntsgvrlw4wigfsns7sfr.streamlit.app

## Features
- Type or paste a message and check it instantly
- Says when it does not recognise any word or number

## How it works
1. Words are converted into counts (CountVectorizer)
2. A Naive Bayes model learns which words are common in spam
3. The app predicts the result for a new message

## Results
98.4% accuracy on a 20% test set from 5,572 messages.

## Tools
Python, pandas, scikit-learn, Streamlit

## Dataset
SMS Spam Collection (UCI Machine Learning), from Kaggle

## Limitations
- Trained on older English messages, so it may miss new scams
- Not trained for Hindi or Gujarati
