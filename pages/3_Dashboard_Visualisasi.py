import re

import matplotlib.pyplot as plt
import pandas as pd
import streamlit as st
from wordcloud import STOPWORDS, WordCloud

from utils.ui_theme import apply_academic_theme, render_page_header


st.set_page_config(page_title="Dashboard Visualisasi", page_icon="📊", layout="wide")
apply_academic_theme()

if st.button("← Back to Batch Prediction"):
    st.switch_page("pages/2_Batch_Prediction.py")

render_page_header(
    "Academic Sentiment Analysis",
    "Visualization Dashboard",
    "Explore sentiment distribution and frequently occurring terms.",
)

STOPWORDS_ID = set("""
yang dan di ke dari ini itu untuk dengan pada ada adalah atau juga saya aku
kami kita dia mereka nya sih deh dong nih kok ya yg dgn utk aja saja sudah udah
sdh akan bisa karena karna jadi tapi tetapi kalau kalo pas lagi buat sama
""".split())
ALIAS = {
    "Positive": {"positif", "positive", "pos"},
    "Negative": {"negatif", "negative", "neg"},
    "Neutral": {"netral", "neutral", "neu"},
}
WARNA = {"Positive": "#3B7A57", "Negative": "#A8453A", "Neutral": "#8C8C8C"}


def rapikan_label(nilai):
    teks = str(nilai).strip()
    for nama, variasi in ALIAS.items():
        if teks.lower() in variasi:
            return nama
    return teks


def bersihkan(seri):
    teks = " ".join(seri.dropna().astype(str)).lower()
    teks = re.sub(r"http\S+|@\w+", " ", teks)
    return re.sub(r"[^a-z\s]", " ", teks)


df = st.session_state.get("hasil_batch")
if df is None:
    df = st.session_state.get("df_hasil_batch")
if df is None:
    st.markdown(
        '<div class="dashboard-empty-state">No results yet. Run an analysis on the Batch Prediction page first.</div>',
        unsafe_allow_html=True,
    )
    st.stop()
if df.empty:
    st.warning("Prediction results contain no data.")
    st.stop()

kolom = list(df.columns)
kolom_teks_batch = st.session_state.get("kolom_teks_batch")
kol_teks = kolom_teks_batch if kolom_teks_batch in kolom else kolom[0]
kol_label = "Predicted_Sentiment" if "Predicted_Sentiment" in kolom else "Prediksi_Sentimen" if "Prediksi_Sentimen" in kolom else kolom[-1]

data = df.dropna(subset=[kol_label])
label = data[kol_label].map(rapikan_label)
jumlah = label.value_counts()
if jumlah.empty:
    st.warning("The sentiment column may be incorrect.")
    st.stop()

st.subheader("Review count by sentiment")
st.write(f"Total: {len(data)} reviews.")
fig, ax = plt.subplots(figsize=(8, 0.6 * len(jumlah) + 0.4))
batang = ax.barh(jumlah.index, jumlah.values, height=0.6,
                 color=[WARNA.get(x, "#5B6C7D") for x in jumlah.index])
persen = jumlah / jumlah.sum() * 100
ax.bar_label(batang, padding=6, labels=[f"{n}  ({p:.1f}%)" for n, p in zip(jumlah, persen)])
ax.invert_yaxis()
ax.set_xlim(0, jumlah.max() * 1.25)
ax.set_xticks([])
ax.tick_params(length=0)
for sisi in ("top", "right", "bottom"):
    ax.spines[sisi].set_visible(False)
fig.tight_layout()
st.pyplot(fig)
plt.close(fig)

st.subheader("MOST FREQUENT WORDS")
pilihan = list(jumlah.index)
st.columns(2)
for nama, tempat in zip(["Positive", "Negative"], st.columns(2)):
    with tempat:
        target = nama if nama in pilihan else st.selectbox(
            f"Label for {nama.lower()} reviews",
            pilihan,
            key=f"dashboard_{nama}",
        )
        st.markdown(f"**{nama} reviews**")
        teks = bersihkan(data.loc[label == target, kol_teks])
        buang = STOPWORDS | STOPWORDS_ID
        if not any(len(k) > 2 and k not in buang for k in teks.split()):
            st.info("No words available to display.")
        else:
            awan = WordCloud(
                width=800,
                height=500,
                background_color="white",
                stopwords=buang,
                max_words=60,
                min_word_length=3,
                collocations=False,
                prefer_horizontal=1.0,
                random_state=42,
                color_func=lambda *args, **kwargs: WARNA[nama],
            ).generate(teks)
            st.image(awan.to_array())
