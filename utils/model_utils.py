import streamlit as st
import torch
import torch.nn.functional as F
import pandas as pd
from pathlib import Path
from transformers import AutoTokenizer, AutoModelForSequenceClassification

@st.cache_resource(show_spinner=False)
def load_model():
    model_path = Path(__file__).resolve().parent.parent / "binarramerta/freereels-xlmr-sentiment"
    tokenizer = AutoTokenizer.from_pretrained(model_path)
    model = AutoModelForSequenceClassification.from_pretrained(model_path)
    model.eval()
    return tokenizer, model

def predict_texts(texts, batch_size=16):
    tokenizer, model = load_model()
    all_probs = []
    cleaned = [str(t) if pd.notna(t) else "" for t in texts]
    for i in range(0, len(cleaned), batch_size):
        batch = cleaned[i:i + batch_size]
        inputs = tokenizer(batch, return_tensors="pt", padding=True, truncation=True, max_length=128)
        with torch.no_grad():
            outputs = model(**inputs)
            probs = F.softmax(outputs.logits, dim=-1).numpy()
        all_probs.extend(probs)
    return all_probs