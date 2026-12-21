import streamlit as st
import pandas as pd
import io

# Konfigurasi halaman
st.set_page_config(page_title="Batch Prediction - FreeReels", page_icon="📂", layout="wide")

st.title("📂 Batch Prediction (Analisis Massal)")
st.write("Unggah file **CSV** atau **Excel (.xlsx / .xls)** berisi kumpulan ulasan untuk dianalisis sentimennya secara otomatis menggunakan model **XLM-RoBERTa**.")

# ---------------------------------------------------------
# 1. FUNGSI MODEL (Ganti bagian ini dengan model asli Anda)
# ---------------------------------------------------------
@st.cache_resource
def load_model():
    # Contoh:
    # from transformers import pipeline
    # return pipeline("sentiment-analysis", model="path/ke/model_xlm_roberta_anda")
    return None

def prediksi_sentimen_batch(list_teks):
    """
    Fungsi dummy untuk simulasi prediksi.
    Ganti logika di dalam fungsi ini dengan inferensi model XLM-RoBERTa Anda.
    """
    hasil_label = []
    hasil_score = []
    
    for teks in list_teks:
        teks_str = str(teks).lower()
        # Simulasi sederhana (Hapus & ganti dengan output model asli)
        if any(kata in teks_str for kata in ["bagus", "seru", "mantap", "keren", "suka", "terbaik"]):
            hasil_label.append("Positif")
            hasil_score.append(0.95)
        elif any(kata in teks_str for kata in ["jelek", "iklan", "error", "lemot", "kecewa", "buruk"]):
            hasil_label.append("Negatif")
            hasil_score.append(0.91)
        else:
            hasil_label.append("Netral")
            hasil_score.append(0.75)
            
    return hasil_label, hasil_score

# ---------------------------------------------------------
# 2. FITUR UNGGAH FILE (CSV / EXCEL)
# ---------------------------------------------------------
uploaded_file = st.file_uploader(
    "Pilih file dataset ulasan (CSV atau Excel)", 
    type=["csv", "xlsx", "xls"],
    help="Pastikan file memiliki minimal satu kolom yang berisi teks ulasan."
)

if uploaded_file is not None:
    try:
        # Membaca file sesuai ekstensi
        if uploaded_file.name.endswith('.csv'):
            df = pd.read_csv(uploaded_file)
        else:
            df = pd.read_excel(uploaded_file)
            
        st.success(f"File **{uploaded_file.name}** berhasil diunggah! (Total: {len(df)} baris)")
        
        # Pratinjau data mentah
        with st.expander("Lihat Pratinjau Data Asli"):
            st.dataframe(df.head(10), use_container_width=True)
            
        # Pilih kolom yang berisi teks ulasan
        kolom_teks = st.selectbox(
            "Pilih kolom yang berisi teks/ulasan:", 
            options=df.columns
        )
        
        # Tombol eksekusi prediksi massal
        if st.button("🚀 Mulai Analisis Sentimen", type="primary"):
            with st.spinner("Sedang menganalisis seluruh ulasan dengan XLM-RoBERTa... Mohon tunggu."):
                # Bersihkan nilai kosong sementara agar tidak error saat masuk model
                list_ulasan = df[kolom_teks].fillna("").tolist()
                
                # Jalankan prediksi
                labels, scores = prediksi_sentimen_batch(list_ulasan)
                
                # Salin dataframe dan tambahkan kolom hasil
                df_hasil = df.copy()
                df_hasil["Prediksi_Sentimen"] = labels
                df_hasil["Confidence_Score"] = scores
                
                # Simpan ke session_state agar bisa dipakai langsung oleh halaman '3. Dashboard Visualisasi'
                st.session_state["df_hasil_batch"] = df_hasil
                st.session_state["kolom_teks_batch"] = kolom_teks
                
            st.success("✅ Analisis sentimen selesai!")
            
    except Exception as e:
        st.error(f"Terjadi kesalahan saat membaca file: {e}")

# ---------------------------------------------------------
# 3. PRATINJAU HASIL & TOMBOL DOWNLOAD (CSV)
# ---------------------------------------------------------
if "df_hasil_batch" in st.session_state:
    df_hasil = st.session_state["df_hasil_batch"]
    
    st.divider()
    st.subheader("📊 Pratinjau Hasil Prediksi")
    
    # Ringkasan singkat metrik hasil
    hitung_sentimen = df_hasil["Prediksi_Sentimen"].value_counts()
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Total Ulasan", len(df_hasil))
    c2.metric("Positif", hitung_sentimen.get("Positif", 0))
    c3.metric("Netral", hitung_sentimen.get("Netral", 0))
    c4.metric("Negatif", hitung_sentimen.get("Negatif", 0))
    
    # Tabel pratinjau hasil
    st.dataframe(df_hasil.head(50), use_container_width=True)
    
    # Konversi DataFrame ke CSV untuk diunduh
    csv_data = df_hasil.to_csv(index=False).encode("utf-8")
    
    st.download_button(
        label="📥 Download Hasil Prediksi (CSV)",
        data=csv_data,
        file_name="hasil_prediksi_sentimen_freereels.csv",
        mime="text/csv",
        type="primary"
    )
    
    st.info("💡 **Info:** Data hasil ini juga otomatis tersimpan dan siap dilihat di menu **3. Dashboard Visualisasi**.")