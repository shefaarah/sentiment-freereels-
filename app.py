import streamlit as st
from pathlib import Path

st.set_page_config(page_title="Analisis Sentimen FreeReels", page_icon="🎬", layout="wide")

st.markdown("""
<style>
[data-testid="stSidebar"] {display: none;}
[data-testid="collapsedControl"] {display: none;}
</style>
""", unsafe_allow_html=True)

st.title("🎬 Sistem Analisis Sentimen Ulasan FreeReels")
st.write("Aplikasi analisis sentimen ulasan aplikasi FreeReels menggunakan model **XLM-RoBERTa**.")

c1, c2, c3 = st.columns(3)
c1.metric("Model", "XLM-RoBERTa Base")
c2.metric("Test Set", "100 ulasan")
c3.metric("Akurasi Test Set", "91%")

st.subheader("Menu")
menu1, menu2 = st.columns(2)
with menu1:
    if st.button("💬 Single Comment Analysis", use_container_width=True):
        st.switch_page("pages/1_Prediksi_Tunggal.py")
with menu2:
    if st.button("📂 Upload File", use_container_width=True):
        st.switch_page("pages/2_Batch_Prediction.py")

st.divider()
st.subheader("Ringkasan Pemodelan XLM-RoBERTa")

with st.expander("Metode dan konfigurasi pelatihan", expanded=True):
    left, right = st.columns(2)
    with left:
        st.markdown("""
        **Model**
        - Base: `xlm-roberta-base`
        - Tugas: klasifikasi sentimen dua kelas
        - Label: `Negatif` dan `Positif`

        **Pra-pemrosesan**
        - Tokenisasi dengan tokenizer XLM-RoBERTa
        - Padding dan truncation
        - Maksimum 128 token
        """)
    with right:
        st.markdown("""
        **Konfigurasi pelatihan**
        - Learning rate: `2e-5`
        - Batch train/evaluasi: 16
        - Epoch: 4
        - Weight decay: 0.01
        - Model terbaik dipilih berdasarkan weighted F1

        **Pembagian data pada notebook**
        - Train: 800
        - Validation: 100
        - Test: 100
        """)

st.subheader("Hasil Evaluasi pada Test Set")
metric1, metric2, metric3, metric4 = st.columns(4)
metric1.metric("Akurasi", "91%")
metric2.metric("Macro F1", "91%")
metric3.metric("Weighted F1", "91%")
metric4.metric("Jumlah Data Uji", "100")

st.markdown("""
| Sentimen | Precision | Recall | F1-score | Support |
|---|---:|---:|---:|---:|
| Negatif | 0.86 | 0.98 | 0.92 | 50 |
| Positif | 0.98 | 0.84 | 0.90 | 50 |
""")

matrix_col, explanation_col = st.columns([1.15, 1])
with matrix_col:
    st.markdown("### Confusion Matrix")
    confusion_matrix_path = Path(__file__).resolve().parent / "notebooks" / "confusion_matrix_notebook.png"
    if confusion_matrix_path.exists():
        st.image(str(confusion_matrix_path), caption="Confusion Matrix XLM-RoBERTa pada Test Set")
    else:
        st.warning("Gambar confusion matrix notebook tidak ditemukan.")

with explanation_col:
    st.markdown("### Cara Membaca Matrix")
    st.markdown("""
    - **49** ulasan aktual Negatif diprediksi Negatif (True Negative).
    - **1** ulasan aktual Negatif diprediksi Positif (False Positive).
    - **42** ulasan aktual Positif diprediksi Positif (True Positive).
    - **8** ulasan aktual Positif diprediksi Negatif (False Negative).

    Model sangat baik dalam mengenali ulasan Negatif (**recall 98%**) dan
    memiliki precision tinggi untuk ulasan Positif (**98%**). Namun, 8 dari
    50 ulasan Positif masih salah diklasifikasikan sebagai Negatif. Dengan
    akurasi test set sebesar **91%**, model cukup baik untuk klasifikasi awal,
    tetapi performa dapat ditingkatkan, khususnya pada recall untuk sentimen Positif.
    """)
