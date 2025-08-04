import streamlit as st
import pickle

# Load model and vectorizer

model = pickle.load(open('/Users/hoda/Desktop/DataScience/imdb_data_set/sentiment_rf_model.pkl', 'rb'))
vectorizer = pickle.load(open('/Users/hoda/Desktop/DataScience/IMDB/tfidf_vectorizer.pkl', 'rb'))



st.title("IMDb Sentiment Analysis Dashboard")
st.write("Enter a movie review text below and click Predict to see the sentiment analysis.")

user_input = st.text_area("Enter a movie review:")

if st.button("Predict"):
    if user_input.strip() == "":
        st.warning("Please enter some text.")
    else:
        transformed_input = vectorizer.transform([user_input])
        
        prediction = model.predict(transformed_input)[0]
        probabilities = model.predict_proba(transformed_input)[0]
        confidence = round(probabilities[prediction] * 100, 2)

        sentiment = "Positive 😊" if prediction == 1 else "Negative 😞"
        st.success(f"Prediction: {sentiment} (Confidence: {confidence}%)")
