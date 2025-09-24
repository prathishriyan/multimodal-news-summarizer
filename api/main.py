from fastapi import FastAPI,UploadFile, File, Form
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
from typing import Optional
import sys
import os

# Add parent directory to sys.path so Python can find 'models'
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from models.summarizer import summarize_text
from models.image_processor import extract_image_features
app = FastAPI()

origins = [
    "http://localhost:3000",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,  # or ["*"] for testing
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class Article(BaseModel):
    text: str

@app.post("/summarize")
async def summarize(
    text: str = Form(...),
    image: Optional[UploadFile] = File(None)
):
    image_features = None
    if image:
        # Read and process image file bytes
        image_bytes = await image.read()
        image_features = extract_image_features(image_bytes)
    # Combine text and image features for summary (simplified here)
    summary = summarize_text(text)
    # You can expand summary generation to use image_features too
    return {"summary": summary}