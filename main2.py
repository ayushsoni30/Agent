import os
import streamlit as st
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
load_dotenv()
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
st.set_page_config(
    page_title="Gemini AI ChatBSot",
    page_icon="🤖",
    layout="centered",
    initial_sidebar_state="collapsed"
)

def load_css(file_path):
    with open(file_path) as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

load_css("style.css")

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    google_api_key=GEMINI_API_KEY,
)

# --- Open card wrapper ---
st.markdown('<div class="main-card">', unsafe_allow_html=True)

st.title("🤖 Gemini AI Chatbot")
st.markdown("<p class='subtitle'>Ask anything, powered by Gemini</p>", unsafe_allow_html=True)

question = st.text_input("", placeholder="Ask me anything...")

if st.button("Generate ✨"):
    if question.strip():
        with st.spinner("Thinking..."):
            response = llm.invoke(question)
        st.markdown(f"""
        <div class="answer-box">
        <b>Answer:</b><br>{response.content}
        </div>
        """, unsafe_allow_html=True)
    else:
        st.warning("Please enter a question.")

# --- Close card wrapper ---
st.markdown('</div>', unsafe_allow_html=True)
