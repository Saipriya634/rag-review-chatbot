import streamlit as st
import pandas as pd
import requests
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

st.title("🤖 AI Review RAG Chatbot")

reviews = pd.read_csv("reviews.csv")

@st.cache_resource
def load_embedding_model():
    return SentenceTransformer("all-MiniLM-L6-v2")

embedding_model = load_embedding_model()

review_embeddings = embedding_model.encode(
    reviews["review"].tolist(),
    convert_to_numpy=True
)

question = st.text_input("Ask about customer reviews:")

if question:
    question_embedding = embedding_model.encode(
        [question],
        convert_to_numpy=True
    )

    similarities = cosine_similarity(
        question_embedding,
        review_embeddings
    )[0]

    top_indexes = similarities.argsort()[::-1][:5]

    retrieved_reviews = [
        reviews.iloc[i]["review"]
        for i in top_indexes
    ]

    context = "\n".join(retrieved_reviews)

    prompt = f"""
You are a customer review assistant.

Answer the question ONLY from the provided reviews.

If the answer is present in the reviews, answer confidently.
Do NOT say "I couldn't find" if the information exists.
Summarize the reviews in 1-2 sentences.

Customer Reviews:
{context}

Question:
{question}

Answer:
"""

    try:
        response = requests.post(
            "http://localhost:11434/api/generate",
            json={
                "model": "llama3.2",
                "prompt": prompt,
                "stream": False
            }
        )

        answer = response.json()["response"]

        st.subheader("🤖 AI Answer")
        st.write(answer)

    except Exception as e:
        st.error(f"Ollama Error: {e}")

    st.subheader("📄 Reviews Used")

    for review in retrieved_reviews:
        st.write(f"• {review}")
