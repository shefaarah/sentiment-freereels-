import re

import matplotlib.pyplot as plt
import pandas as pd
import streamlit as st
from wordcloud import STOPWORDS, WordCloud

# Kata umum yang tidak perlu muncul di WordCloud.
# "tidak", "kurang", dll. sengaja tidak dibuang karena memengaruhi makna.
STOPWORDS_ID = set("""
yang dan di ke dari ini itu untuk dengan pada ada adalah atau juga saya aku
kami kita dia mereka nya sih deh dong nih kok ya yg dgn utk aja saja sudah udah
sdh akan bisa karena karna jadi tapi tetapi kalau kalo pas lagi buat sama
""".split())

ALIAS = {
    "Positif": {"positif", "positive", "pos"},
    "Negatif": {"negatif", "negative", "neg"},
    "Netral": {"netral", "neutral", "neu"},
}
WARNA = {"Positif": "#3B7A57", "Negatif": "#A8453A", "Netral": "#8C8C8C"}


def rapikan_label(nilai):
    teks = str(nilai).strip()
    for nama, variasi in ALIAS.items():
        if teks.lower() in variasi:
            return nama
    return teks


def tebak_kolom(kolom, kandidat, cadangan):
    for kata in kandidat:
        for i, nama in enumerate(kolom):
            if kata in str(nama).lower():
                return i
    return cadangan


def bersihkan(seri):
    teks = " ".join(seri.dropna().astype(str)).lower()
    teks = re.sub(r"http\S+|@\w+", " ", teks)
    return re.sub(r"[^a-z\s]", " ", teks)


def grafik_batang(jumlah):
    persen = jumlah / jumlah.sum() * 100
    fig, ax = plt.subplots(figsize=(8, 0.6 * len(jumlah) + 0.4))
    batang = ax.barh(jumlah.index, jumlah.values, height=0.6,
                     color=[WARNA.get(x, "#5B6C7D") for x in jumlah.index])
    ax.bar_label(batang, padding=6,
                 labels=[f"{n}  ({p:.1f}%)" for n, p in zip(jumlah, persen)])
    ax.invert_yaxis()
    ax.set_xlim(0, jumlah.max() * 1.25)
    ax.set_xticks([])
    ax.tick_params(length=0)
    for sisi in ("top", "right", "bottom"):
        ax.spines[sisi].set_visible(False)
    fig.tight_layout()
    return fig


def tampilkan_wordcloud(seri, warna):
    teks = bersihkan(seri)
    buang = STOPWORDS | STOPWORDS_ID
    if not any(len(k) > 2 and k not in buang for k in teks.split()):
        st.info("Tidak ada kata yang bisa ditampilkan.")
        return
    awan = WordCloud(
        width=800, height=500, background_color="white", stopwords=buang,
        max_words=60, min_word_length=3, collocations=False,
        prefer_horizontal=1.0, random_state=42,
        color_func=lambda *args, **kwargs: warna,
    ).generate(teks)
    st.image(awan.to_array())


st.title("Dashboard Visualisasi")


df = st.session_state.get("hasil_batch")
if df is None:
    df = st.session_state.get("df_hasil_batch")

if df is None:
    st.info("Belum ada hasil, jalankan prediksi di halaman Batch Prediction terlebih dahulu.")
    st.stop()
if df.empty:
    st.warning("Hasil prediksi tidak berisi data.")
    st.stop()

kolom = list(df.columns)
kiri, kanan = st.columns(2)
kolom_teks_batch = st.session_state.get("kolom_teks_batch")
if kolom_teks_batch in kolom:
    default_teks = kolom.index(kolom_teks_batch)
else:
    default_teks = tebak_kolom(kolom, ["ulasan", "review", "komentar", "text", "teks"], 0)
kol_teks = kiri.selectbox(
    "Kolom ulasan", kolom,
    index=default_teks)
default_label = kolom.index("Prediksi_Sentimen") if "Prediksi_Sentimen" in kolom else tebak_kolom(
    kolom,
    ["sentimen", "sentiment", "prediksi", "predict", "label"],
    len(kolom) - 1,
)
kol_label = kanan.selectbox(
    "Kolom sentimen", kolom,
    index=default_label)

data = df.dropna(subset=[kol_label])
label = data[kol_label].map(rapikan_label)
jumlah = label.value_counts()

if jumlah.empty:
    st.warning("Kolom sentimen sepertinya belum tepat. Pilih kolom yang berisi label.")
    st.stop()

st.subheader("Jumlah ulasan per sentimen")
st.write(f"Total {len(data)} ulasan.")
fig = grafik_batang(jumlah)
st.pyplot(fig)
plt.close(fig)

st.subheader("Kata yang paling sering muncul")
pilihan = list(jumlah.index)
for i, (tempat, nama) in enumerate(zip(st.columns(2), ["Positif", "Negatif"])):
    with tempat:
        if nama in pilihan:
            target = nama
        else:
            # Untuk label berupa angka (0/1), pengguna memilih sendiri
            target = st.selectbox(f"Label untuk ulasan {nama.lower()}", pilihan,
                                  index=min(i, len(pilihan) - 1))
        st.markdown(f"**Ulasan {nama.lower()}**")
        tampilkan_wordcloud(data.loc[label == target, kol_teks], WARNA[nama])