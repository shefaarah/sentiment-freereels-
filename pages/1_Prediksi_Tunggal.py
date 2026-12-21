import streamlit as st

from utils.model_utils import load_model, predict_texts


st.set_page_config(
    page_title="Prediksi Sentimen Tunggal - FreeReels",
    page_icon="💬",
    layout="wide",
)

st.title("💬 Prediksi Sentimen Tunggal")
st.write(
    "Masukkan satu komentar untuk mendapatkan prediksi sentimen dan "
    "confidence score dari model XLM-RoBERTa."
)

komentar = st.text_area(
    "Komentar",
    placeholder="Contoh: Aplikasinya bagus, streaming-nya lancar!",
    height=140,
)

prediksi_button = st.button("🔍 Analisis Sentimen", type="primary")

if prediksi_button:
    if not komentar.strip():
        st.warning("Masukkan komentar terlebih dahulu.")
    else:
        try:
            with st.spinner("Memuat model dan menganalisis komentar..."):
                probabilities = predict_texts([komentar])[0]
                _, model = load_model()

            best_index = int(probabilities.argmax())
            labels = [
                str(model.config.id2label[index])
                for index in range(len(probabilities))
            ]
            predicted_label = labels[best_index]
            confidence = float(probabilities[best_index])

            st.divider()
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