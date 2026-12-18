import streamlit as st

st.set_page_config(page_title="Analisis Sentimen FreeReels", page_icon="🎬", layout="wide")

st.title("🎬 Sistem Analisis Sentimen Ulasan FreeReels")
st.write("Aplikasi analisis sentimen ulasan aplikasi FreeReels menggunakan model **XLM-RoBERTa**.")

c1, c2, c3 = st.columns(3)
c1.metric("Model", "XLM-RoBERTa Base")
c2.metric("Dataset", "1.000 Ulasan")
c3.metric("Akurasi Test Set", "94%")

st.divider()
st.subheader("Menu Fitur")
st.markdown("""
Silakan pilih menu di **sidebar sebelah kiri**:
1. **Prediksi Tunggal** — Cek sentimen satu ulasan beserta *Confidence Score* dan progress bar.
2. **Batch Prediction** — Unggah file CSV/Excel, lihat pratinjau hasil, lalu unduh hasilnya dalam CSV.
3. **Dashboard Visualisasi** — Lihat *Pie Chart*, *Bar Chart*, dan *WordCloud* otomatis dari hasil batch.
""")