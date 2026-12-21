import pandas as pd
import streamlit as st

from utils.model_utils import load_model, predict_texts


st.set_page_config(page_title="Upload File - Batch Prediction", page_icon="📂", layout="wide")
st.markdown("""
<style>
[data-testid="stSidebar"] {display: none;}
[data-testid="collapsedControl"] {display: none;}
</style>
""", unsafe_allow_html=True)

if st.button("← Back to Home"):
    st.switch_page("app.py")

st.title("📂 Batch Prediction")
st.write("Unggah file CSV atau Excel untuk menganalisis sentimen beberapa ulasan.")


def prediksi_sentimen_batch(list_teks):
    probabilities = predict_texts(list_teks)
    _, model = load_model()
    labels = [str(model.config.id2label[index]) for index in range(len(model.config.id2label))]
    hasil_label = []
    hasil_score = []
    for row in probabilities:
        best_index = int(row.argmax())
        hasil_label.append(labels[best_index])
        hasil_score.append(float(row[best_index]))
    return hasil_label, hasil_score


uploaded_file = st.file_uploader(
    "Pilih file dataset ulasan",
    type=["csv", "xlsx", "xls"],
)

if uploaded_file is not None:
    try:
        df = pd.read_csv(uploaded_file) if uploaded_file.name.lower().endswith(".csv") else pd.read_excel(uploaded_file)
        st.success(f"File **{uploaded_file.name}** berhasil diunggah ({len(df)} baris).")
        with st.expander("Lihat Pratinjau Data"):
            st.dataframe(df.head(10), use_container_width=True)

        kolom_teks = st.selectbox("Pilih kolom teks/ulasan", options=df.columns)
        if st.button("🚀 Mulai Analisis Sentimen", type="primary"):
            with st.spinner("Sedang menganalisis dengan XLM-RoBERTa..."):
                list_ulasan = df[kolom_teks].fillna("").tolist()
                labels, scores = prediksi_sentimen_batch(list_ulasan)
                df_hasil = df.copy()
                df_hasil["Prediksi_Sentimen"] = labels
                df_hasil["Confidence_Score"] = scores
                st.session_state["df_hasil_batch"] = df_hasil
                st.session_state["hasil_batch"] = df_hasil
                st.session_state["kolom_teks_batch"] = kolom_teks
            st.success("✅ Analisis sentimen selesai!")
    except Exception as exc:
        st.error(f"Terjadi kesalahan: {exc}")

if "df_hasil_batch" in st.session_state:
    df_hasil = st.session_state["df_hasil_batch"]
    st.divider()
    st.subheader("📊 Pratinjau Hasil Prediksi")
    hitung_sentimen = df_hasil["Prediksi_Sentimen"].value_counts()
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Total", len(df_hasil))
    c2.metric("Positif", hitung_sentimen.get("Positif", 0))
    c3.metric("Netral", hitung_sentimen.get("Netral", 0))
    c4.metric("Negatif", hitung_sentimen.get("Negatif", 0))
    st.dataframe(df_hasil.head(50), use_container_width=True)

    csv_data = df_hasil.to_csv(index=False).encode("utf-8")
    st.download_button(
        "📥 Download Hasil (CSV)",
        data=csv_data,
        file_name="hasil_prediksi_sentimen_freereels.csv",
        mime="text/csv",
    )
    st.divider()
    if st.button("📈 View Visualization", type="primary", use_container_width=True):
        st.switch_page("pages/3_Dashboard_Visualisasi.py")
