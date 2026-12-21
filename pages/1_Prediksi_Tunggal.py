import streamlit as st

from utils.model_utils import load_model, predict_texts
from utils.ui_theme import apply_academic_theme, render_page_header


st.set_page_config(page_title="Single Comment Analysis", page_icon="💬", layout="wide")
apply_academic_theme()

if st.button("← Back to Home"):
    st.switch_page("app.py")

render_page_header(
    "Academic Sentiment Analysis",
    "Single Comment Analysis",
    "Enter a comment to obtain a sentiment prediction and confidence score.",
)

komentar = st.text_area("Komentar", placeholder="Contoh: Aplikasinya bagus, streaming-nya lancar!", height=140)

if st.button("🔍 Analyze Sentiment", type="primary"):
    if not komentar.strip():
        st.warning("Masukkan komentar terlebih dahulu.")
    else:
        try:
            with st.spinner(""):
                probabilities = predict_texts([komentar])[0]
                _, model = load_model()

            best_index = int(probabilities.argmax())
            labels = [str(model.config.id2label[index]) for index in range(len(probabilities))]
            predicted_label = labels[best_index]
            confidence = float(probabilities[best_index])

            if predicted_label.lower() == "positif":
                st.success(f"Hasil: **{predicted_label}**")
            elif predicted_label.lower() == "negatif":
                st.error(f"Hasil: **{predicted_label}**")
            else:
                st.info(f"Hasil: **{predicted_label}**")

            st.metric("Confidence Score", f"{confidence:.2%}")
            st.subheader("Distribusi Probabilitas")
            for label, probability in zip(labels, probabilities):
                probability = float(probability)
                st.write(f"{label}: {probability:.2%}")
                st.progress(min(max(probability, 0.0), 1.0))
        except Exception as exc:
            st.error(f"Prediksi gagal dijalankan: {exc}")