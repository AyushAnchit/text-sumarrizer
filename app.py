import streamlit as st
import requests
import time

st.set_page_config(page_title="Text Summarizer", page_icon="📝")

st.title("Text Summarizer App")
st.caption("Powered by BART + FastAPI + Streamlit")

# Backend URL
API_URL = "http://127.0.0.1:8001/summarize"

# Check if backend is running
@st.cache_data(ttl=10)
def check_backend():
    try:
        response = requests.get("http://127.0.0.1:8001", timeout=2)
        return response.status_code == 200
    except:
        return False

if not check_backend():
    st.error("Backend server is not running! Start it with: `python backend.py`")
    st.stop()

user_text = st.text_area(
    "Enter text to summarize:",
    placeholder="Paste a long article or paragraph here...",
    height=200
)

col1, col2 = st.columns([1, 3])
with col1:
    summarize_btn = st.button("Summarize", type="primary")
with col2:
    st.caption("Max 1024 chars • Summary: 50–150 words")

if summarize_btn:
    if not user_text.strip():
        st.warning("Please enter some text!")
    else:
        with st.spinner("Sending to AI backend..."):
            try:
                start_time = time.time()
                response = requests.post(API_URL, json={"text": user_text})
                elapsed = time.time() - start_time

                if response.status_code == 200:
                    summary = response.json()["summary"]
                    st.success(f"Summary (in {elapsed:.2f}s):")
                    st.write(summary)

                    with st.expander("Show original text"):
                        st.caption(user_text[:500] + "..." if len(user_text) > 500 else user_text)
                else:
                    st.error(f"API Error: {response.status_code}")
            except requests.exceptions.ConnectionError:
                st.error("Cannot connect to backend. Is `backend.py` running on port 8001?")
            except Exception as e:
                st.error(f"Unexpected error: {e}")