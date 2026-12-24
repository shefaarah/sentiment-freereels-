import pandas as pd
import streamlit as st

from utils.model_utils import load_model, predict_texts
from utils.ui_theme import apply_academic_theme, render_page_header


st.set_page_config(page_title="Upload File - Batch Prediction", page_icon="📂", layout="wide")
apply_academic_theme()

if st.button("← Back to Home"):
    st.switch_page("app.py")

render_page_header(
    "Academic Sentiment Analysis",
    "Batch Prediction",
    "Upload a CSV or Excel file to analyze multiple application reviews.",
)


def prediksi_sentimen_batch(list_teks):
    probabilities = predict_texts(list_teks)
    _, model = load_model()
    labels = [str(model.config.id2label[index]) for index in range(len(model.config.id2label))]
    hasil_label = []
    hasil_score = []
    for row in probabilities:
        best_index = int(row.argmax())
        raw_label = labels[best_index].lower()
        hasil_label.append("Negative" if raw_label in {"negatif", "negative"} else "Positive" if raw_label in {"positif", "positive"} else labels[best_index])
        hasil_score.append(float(row[best_index]))
    return hasil_label, hasil_score


uploaded_file = st.file_uploader(
    "Choose the review dataset file",
    type=["csv", "xlsx", "xls"],
)

if uploaded_file is not None:
    try:
        df = pd.read_csv(uploaded_file) if uploaded_file.name.lower().endswith(".csv") else pd.read_excel(uploaded_file)
        st.success(f"File **{uploaded_file.name}** uploaded successfully ({len(df)} rows).")
        with st.expander("View Data Preview"):
            st.dataframe(df.head(10), use_container_width=True)

        kolom_teks = st.selectbox("Choose the review text column", options=df.columns)
        if st.button("🚀 Start Sentiment Analysis", type="primary"):
            loading_placeholder = st.empty()
            loading_placeholder.markdown(
                '<div class="analysis-loading">Loading... The system is processing the sentiment analysis.</div>',
                unsafe_allow_html=True,
            )
            with st.spinner("Sit still and just wait..."):
                list_ulasan = df[kolom_teks].fillna("").tolist()
                labels, scores = prediksi_sentimen_batch(list_ulasan)
                df_hasil = df.copy()
                df_hasil["Predicted_Sentiment"] = labels
                df_hasil["Confidence_Score"] = scores
                st.session_state["df_hasil_batch"] = df_hasil
                st.session_state["hasil_batch"] = df_hasil
                st.session_state["kolom_teks_batch"] = kolom_teks
            loading_placeholder.empty()
            st.success("Sentiment analysis completed!")
    except Exception as exc:
        st.error(f"An error occurred: {exc}")

if "df_hasil_batch" in st.session_state:
    df_hasil = st.session_state["df_hasil_batch"]
    st.divider()
    st.subheader("📊 Prediction Results Preview")
    hitung_sentimen = df_hasil["Predicted_Sentiment"].value_counts()
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Total", len(df_hasil))
    c2.metric("Positive", hitung_sentimen.get("Positive", hitung_sentimen.get("Positif", 0)))
    c3.metric("Neutral", hitung_sentimen.get("Neutral", hitung_sentimen.get("Netral", 0)))
    c4.metric("Negative", hitung_sentimen.get("Negative", hitung_sentimen.get("Negatif", 0)))
    st.dataframe(df_hasil.head(50), use_container_width=True)

    csv_data = df_hasil.to_csv(index=False).encode("utf-8")
    st.download_button(
        "📥 Download Results (CSV)", type="primary", use_container_width=True,
        data=csv_data,
        file_name="hasil_prediksi_sentimen_freereels.csv",
        mime="text/csv",
    )
    st.divider()
    if st.button("📈 View Visualization", type="primary", use_container_width=True):
        st.switch_page("pages/3_Dashboard_Visualisasi.py")
