from pathlib import Path

import streamlit as st

from utils.ui_theme import apply_academic_theme, render_page_header


st.set_page_config(page_title="FreeReels Sentiment Analysis", page_icon="🎬", layout="wide")
apply_academic_theme()

render_page_header(
    "Academic Sentiment Analysis System",
    "FreeReels Sentiment Analysis",
    "Model-based analysis of FreeReels application reviews using XLM-RoBERTa.",
)

c1, c2, c3 = st.columns(3)
c1.metric("Model", "XLM-RoBERTa Base")
c2.metric("Test Set", "100 reviews")
c3.metric("Test Set Accuracy", "91%")

st.subheader("Analysis Workspace")
menu1, menu2 = st.columns(2)
with menu1:
    if st.button("Single Comment Analysis", use_container_width=True):
        st.switch_page("pages/1_Prediksi_Tunggal.py")
with menu2:
    if st.button("Upload File / Batch Analysis", use_container_width=True):
        st.switch_page("pages/2_Batch_Prediction.py")

st.divider()
st.subheader("XLM-RoBERTa Modeling Summary")

with st.expander("Training Method and Configuration", expanded=True):
    left, right = st.columns(2)
    with left:
        st.markdown("""
        **Model**
        - Base: `xlm-roberta-base`
        - Task: two-class sentiment classification
        - Labels: `Negative` and `Positive`

        **Preprocessing**
        - Tokenization with the XLM-RoBERTa tokenizer
        - Padding and truncation
        - Maximum 128 tokens
        """)
    with right:
        st.markdown("""
        **Training Configuration**
        - Learning rate: `2e-5`
        - Train/evaluation batch: 16
        - Epoch: 4
        - Weight decay: 0.01
        - Best model selected using weighted F1

        **Notebook data split**
        - Train: 800
        - Validation: 100
        - Test: 100
        """)

st.subheader("Test Set Evaluation Results")
metric1, metric2, metric3, metric4 = st.columns(4)
metric1.metric("Accuracy", "91%")
metric2.metric("Macro F1", "91%")
metric3.metric("Weighted F1", "91%")
metric4.metric("Test Data Count", "100")

st.markdown("""
| Sentiment | Precision | Recall | F1-score | Support |
|---|---:|---:|---:|---:|
| Negative | 0.86 | 0.98 | 0.92 | 50 |
| Positive | 0.98 | 0.84 | 0.90 | 50 |
""")

matrix_col, explanation_col = st.columns([1.15, 1])
with matrix_col:
    st.markdown("### Confusion Matrix")
    confusion_matrix_path = Path(__file__).resolve().parent / "notebooks" / "confusion_matrix_notebook.png"
    if confusion_matrix_path.exists():
        st.image(str(confusion_matrix_path), caption="Confusion Matrix XLM-RoBERTa pada Test Set")
    else:
        st.warning("The notebook confusion matrix image was not found.")

with explanation_col:
    st.markdown("### How to Read the Matrix")
    st.markdown("""
    - **49** actual Negative reviews were predicted as Negative (True Negative).
    - **1** actual Negative review was predicted as Positive (False Positive).
    - **42** actual Positive reviews were predicted as Positive (True Positive).
    - **8** actual Positive reviews were predicted as Negative (False Negative).

    The model performs very well at recognizing Negative reviews (**98% recall**) and
    has high precision for Positive reviews (**98%**). However, 8 of
    50 Positive reviews are misclassified as Negative. With
    91% test-set accuracy, the model is quite good for initial classification,
    but performance can be improved, especially for Positive sentiment recall.
    """)
