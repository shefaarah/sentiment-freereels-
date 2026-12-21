import streamlit as st
import torch
from transformers import AutoModelForSequenceClassification, AutoTokenizer


MODEL_PATH = "model"


NAMA_LABEL = {"LABEL_0": "Negatif", "LABEL_1": "Positif"}


@st.cache_resource
def muat_model():
    tokenizer = AutoTokenizer.from_pretrained(MODEL_PATH)
    model = AutoModelForSequenceClassification.from_pretrained(MODEL_PATH)
    model.eval()
    return tokenizer, model


def prediksi(teks):
    tokenizer, model = muat_model()
    inputs = tokenizer(teks, return_tensors="pt", truncation=True, max_length=128)
    with torch.no_grad():
        outputs = model(**inputs)
    probs = torch.softmax(outputs.logits, dim=-1)[0].tolist()
    labels = [model.config.id2label[i] for i in range(len(probs))]
    return {NAMA_LABEL.get(l, l): p for l, p in zip(labels, probs)}


st.title("Prediksi Tunggal")

teks = st.text_area("Tulis satu ulasan")

if st.button("Analisis"):
    if not teks.strip():
        st.warning("Isi ulasan terlebih dahulu.")
        st.stop()
    try:
        with st.spinner("Memproses..."):
            hasil = prediksi(teks)
    except OSError as e:
        st.error(f"Model tidak bisa dimuat. Periksa MODEL_PATH. Detail: {e}")
        st.stop()

    terbaik = max(hasil, key=hasil.get)
    st.subheader(f"Sentimen: {terbaik}")
    for label, p in hasil.items():
        st.write(f"{label}: {p:.1%}")
        st.progress(p)