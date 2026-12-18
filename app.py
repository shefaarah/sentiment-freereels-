import streamlit as st
import torch
import torch.nn.functional as F
from transformers import AutoTokenizer, AutoModelForSequenceClassification

st.set_page_config(page_title="Analisis Sentimen FreeReels", page_icon="🎬", layout="centered")

@st.cache_resource
def load_model():
    model_path = "./saved_xlmr_sentiment"
    tokenizer = AutoTokenizer.from_pretrained(model_path)
    model = AutoModelForSequenceClassification.from_pretrained(model_path)
    model.eval()
    return tokenizer, model

tokenizer, model = load_model()

st.title("🎬 Analisis Sentimen Ulasan FreeReels")
st.write("Masukkan teks ulasan (Bahasa Inggris maupun Bahasa Indonesia) untuk memprediksi sentimen menggunakan **XLM-RoBERTa**.")

user_input = st.text_area(
    "Masukkan Teks Review:",
    placeholder="Contoh: Aplikasinya seru banget dramanya, tapi sayang iklannya terlalu sering muncul...",
    height=130
)

if st.button("Prediksi Sentimen", type="primary"):
    if not user_input.strip():
        st.warning("Silakan ketik ulasan terlebih dahulu.")
    else:
        inputs = tokenizer(user_input, return_tensors="pt", truncation=True, max_length=128)
        with torch.no_grad():
            outputs = model(**inputs)
            probs = F.softmax(outputs.logits, dim=-1)[0]
        
        neg_prob = probs[0].item() * 100
        pos_prob = probs[1].item() * 100
        
        st.divider()
        if pos_prob > neg_prob:
            st.success(f"### Hasil Prediksi: POSITIF 😊 ({pos_prob:.2f}%)")
        else:
            st.error(f"### Hasil Prediksi: NEGATIF 😡 ({neg_prob:.2f}%)")
            
        col1, col2 = st.columns(2)
        col1.metric("Probabilitas Positif", f"{pos_prob:.2f}%")
        col2.metric("Probabilitas Negatif", f"{neg_prob:.2f}%")