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

komentar = st.text_area("Comment", placeholder="Example: The app is great and streaming is smooth!", height=140)

if st.button("🔍 Analyze Sentiment", type="primary"):
    if not komentar.strip():
        st.warning("Please enter a comment first.")
    else:
        try:
            loading_placeholder = st.empty()
            loading_placeholder.markdown(
                '<div class="analysis-loading">Loading... The system is processing the sentiment analysis.</div>',
                unsafe_allow_html=True,
            )
            with st.spinner("Sit still and just wait..."):
                probabilities = predict_texts([komentar])[0]
                _, model = load_model()

            loading_placeholder.empty()

            best_index = int(probabilities.argmax())
            labels = [str(model.config.id2label[index]) for index in range(len(probabilities))]
            predicted_label = labels[best_index]
            confidence = float(probabilities[best_index])

            normalized_label = predicted_label.lower()
            if normalized_label in {"negatif", "negative"}:
                result_symbol = "−"
                result_class = "negative"
                display_label = "Negative"
            elif normalized_label in {"positif", "positive"}:
                result_symbol = "+"
                result_class = "positive"
                display_label = "Positive"
            else:
                result_symbol = predicted_label
                result_class = "neutral"
                display_label = predicted_label

            st.markdown(
                f'<div class="sentiment-result {result_class}">'
                f'<span class="sentiment-result-label">Result:</span>'
                f'<span class="sentiment-result-symbol">{result_symbol}</span>'
                f'</div>',
                unsafe_allow_html=True,
            )

            st.subheader("Probability Distribution")
            for label, probability in zip(labels, probabilities):
                probability = float(probability)
                normalized_probability_label = label.lower()
                if normalized_probability_label in {"negatif", "negative"}:
                    probability_class = "negative"
                    display_probability_label = "Negative"
                elif normalized_probability_label in {"positif", "positive"}:
                    probability_class = "positive"
                    display_probability_label = "Positive"
                else:
                    probability_class = "neutral"
                    display_probability_label = label

                percentage = min(max(probability, 0.0), 1.0) * 100
                st.markdown(
                    f'<div class="probability-row">'
                    f'<div class="probability-label">{display_probability_label}: {probability:.2%}</div>'
                    f'<div class="probability-track">'
                    f'<div class="probability-fill {probability_class}" style="width: {percentage:.2f}%"></div>'
                    f'</div></div>',
                    unsafe_allow_html=True,
                )

            st.markdown(
                f'<div class="confidence-score">'
                f'<span>Confidence Score</span>'
                f'<strong>{confidence:.2%}</strong>'
                f'</div>',
                unsafe_allow_html=True,
            )
        except Exception as exc:
            st.error(f"Prediction failed: {exc}")