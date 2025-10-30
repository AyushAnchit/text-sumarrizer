from fastapi import FastAPI
from pydantic import BaseModel
from transformers import pipeline
import uvicorn

app = FastAPI(title="Text Summarizer API", description="Summarize text using BART")

# Load model once at startup
@app.on_event("startup")
def load_model():
    global summarizer
    summarizer = pipeline("summarization", model="facebook/bart-large-cnn")

class TextInput(BaseModel):
    text: str

@app.post("/summarize")
def summarize(input: TextInput):
    # Truncate if too long
    text = input.text[:1024]
    result = summarizer(text, max_length=150, min_length=50, do_sample=False)
    return {"summary": result[0]["summary_text"]}

@app.get("/")
def home():
    return {"message": "Text Summarizer API is running! Go to /docs"}

if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8001)