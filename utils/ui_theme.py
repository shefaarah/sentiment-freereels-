import streamlit as st


ACADEMIC_CSS = """
<style>
:root {
    --burgundy: #6f1d2b;
    --burgundy-dark: #4d111d;
    --burgundy-soft: #efe5e7;
    --ink: #2d2930;
    --muted: #746d73;
    --paper: #fffdfa;
    --cream: #f7f3ef;
    --gold: #b79a67;
}

[data-testid="stSidebar"], [data-testid="collapsedControl"] { display: none; }
[data-testid="stHeader"] { background: transparent; }

.stApp {
    background: linear-gradient(180deg, rgba(111,29,43,0.055) 0, rgba(111,29,43,0) 240px), var(--cream);
    color: var(--ink);
}

.block-container {
    max-width: 1180px;
    padding-top: 2.1rem;
    padding-bottom: 4rem;
}

h1, h2, h3 {
    color: var(--burgundy-dark) !important;
    font-family: Georgia, "Times New Roman", serif !important;
    letter-spacing: -0.02em;
}

h1 { font-size: 2.55rem !important; font-weight: 700 !important; margin-bottom: 0.15rem !important; }
h2 { border-bottom: 1px solid #d8c9c9; padding-bottom: 0.55rem; margin-top: 1.4rem !important; }
h3 { font-size: 1.35rem !important; }
p, li, td, th, label { color: var(--ink); }
[data-testid="stMarkdownContainer"] p { line-height: 1.65; }

[data-testid="stMetric"] {
    background: var(--paper);
    border: 1px solid #ded4d1;
    border-top: 4px solid var(--burgundy);
    border-radius: 6px;
    padding: 1rem 1.15rem 0.85rem;
    box-shadow: 0 7px 22px rgba(77,17,29,0.06);
}

[data-testid="stMetricLabel"] {
    color: var(--muted) !important;
    font-size: 0.78rem !important;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.08em;
}

[data-testid="stMetricValue"] {
    color: var(--burgundy-dark) !important;
    font-family: Georgia, "Times New Roman", serif;
}

[data-testid="stMarkdownContainer"] table {
    background: var(--paper);
    border: 1px solid #d9cdca;
    border-collapse: collapse;
}
[data-testid="stMarkdownContainer"] th {
    background: var(--burgundy);
    color: white !important;
    border: 1px solid #ffffff55;
}
[data-testid="stMarkdownContainer"] td { border: 1px solid #ded6d4; }

/* Inline code labels stay white and do not change appearance on hover/focus. */
[data-testid="stMarkdownContainer"] code,
[data-testid="stMarkdownContainer"] code * {
    color: #ffffff !important;
    -webkit-text-fill-color: #ffffff !important;
    background-color: #111111 !important;
    transition: none !important;
    animation: none !important;
}
[data-testid="stMarkdownContainer"] code:hover,
[data-testid="stMarkdownContainer"] code:active,
[data-testid="stMarkdownContainer"] code:focus,
[data-testid="stMarkdownContainer"] code:focus-visible,
[data-testid="stMarkdownContainer"] code:hover *,
[data-testid="stMarkdownContainer"] code:active *,
[data-testid="stMarkdownContainer"] code:focus *,
[data-testid="stMarkdownContainer"] code:focus-visible * {
    color: #ffffff !important;
    -webkit-text-fill-color: #ffffff !important;
    background-color: #111111 !important;
    transition: none !important;
    animation: none !important;
}

/* Keep text in the dark batch dataframe legible. */
[data-testid="stDataFrame"],
[data-testid="stDataFrame"] * {
    color: #ffffff !important;
    -webkit-text-fill-color: #ffffff !important;
}
[data-testid="stDataFrame"] svg {
    fill: #ffffff !important;
    stroke: #ffffff !important;
}

/* Static review tables: no row hover and a consistent burgundy palette. */
[data-testid="stTable"] table {
    width: 100%;
    background: var(--burgundy) !important;
    color: #ffffff !important;
}
[data-testid="stTable"] th,
[data-testid="stTable"] td,
[data-testid="stTable"] tbody tr,
[data-testid="stTable"] tbody tr:hover,
[data-testid="stTable"] tbody tr:hover td {
    background: var(--burgundy) !important;
    color: #ffffff !important;
    -webkit-text-fill-color: #ffffff !important;
    border-color: #ffffff55 !important;
}

[data-testid="stButton"] button {
    min-height: 3.1rem;
    border: 1px solid var(--burgundy) !important;
    border-radius: 4px;
    background: var(--paper) !important;
    color: var(--ink) !important;
    -webkit-text-fill-color: var(--ink) !important;
    font-family: Georgia, "Times New Roman", serif;
    font-size: 1.02rem;
    font-weight: 700;
    letter-spacing: 0.01em;
    box-shadow: 0 3px 10px rgba(77,17,29,0.08);
}
[data-testid="stButton"] button *,
[data-testid="stButton"] button p,
[data-testid="stButton"] button span {
    color: var(--ink) !important;
    -webkit-text-fill-color: var(--ink) !important;
}
[data-testid="stButton"] button:hover,
[data-testid="stButton"] button:active,
[data-testid="stButton"] button:focus,
[data-testid="stButton"] button:focus-visible {
    border-color: var(--burgundy-dark) !important;
    background: var(--burgundy) !important;
    color: #ffffff !important;
    -webkit-text-fill-color: #ffffff !important;
}
[data-testid="stButton"] button:hover *,
[data-testid="stButton"] button:active *,
[data-testid="stButton"] button:focus *,
[data-testid="stButton"] button:focus-visible * {
    color: #ffffff !important;
    -webkit-text-fill-color: #ffffff !important;
}

[data-testid="stExpander"] {
    background: var(--paper) !important;
    border: 1px solid #d8cecb !important;
    border-radius: 5px;
    box-shadow: none;
}
[data-testid="stExpander"] summary {
    background: transparent !important;
    color: var(--burgundy-dark) !important;
    font-family: Georgia, "Times New Roman", serif;
    font-weight: 400;
}
[data-testid="stExpander"]:hover,
[data-testid="stExpander"]:hover summary,
[data-testid="stExpander"] summary:hover,
[data-testid="stExpander"] summary:focus,
[data-testid="stExpander"] summary:focus-visible,
[data-testid="stExpander"] summary:active {
    background: var(--paper) !important;
    border-color: #d8cecb !important;
    color: var(--burgundy-dark) !important;
    -webkit-text-fill-color: var(--burgundy-dark) !important;
    box-shadow: none !important;
}
[data-testid="stExpander"] summary:hover *,
[data-testid="stExpander"] summary:focus *,
[data-testid="stExpander"] summary:focus-visible *,
[data-testid="stExpander"] summary:active * {
    color: var(--burgundy-dark) !important;
    -webkit-text-fill-color: var(--burgundy-dark) !important;
}
[data-testid="stImage"] {
    background: var(--paper);
    border: 1px solid #d9cfcb;
    padding: 0.8rem;
}
hr {
    border: none;
    height: 1px;
    background: linear-gradient(90deg, transparent, #c9b5b7, transparent);
}

[data-testid="stFileUploader"] section {
    background: var(--paper);
    border: 1px dashed var(--burgundy);
}
[data-testid="stFileUploaderDropzone"] [data-testid="stBaseButton-secondary"],
[data-testid="stFileUploader"] [data-testid="stBaseButton-secondary"] {
    background: #000000 !important;
    border-color: #000000 !important;
    color: #ffffff !important;
    -webkit-text-fill-color: #ffffff !important;
}
[data-testid="stFileUploaderDropzone"] [data-testid="stBaseButton-secondary"] *,
[data-testid="stFileUploader"] [data-testid="stBaseButton-secondary"] * {
    color: #ffffff !important;
    -webkit-text-fill-color: #ffffff !important;
}
[data-testid="stFileUploaderDropzone"] [data-testid="stBaseButton-secondary"]:hover,
[data-testid="stFileUploader"] [data-testid="stBaseButton-secondary"]:hover {
    background: var(--paper) !important;
    border-color: var(--burgundy) !important;
    color: #000000 !important;
    -webkit-text-fill-color: #000000 !important;
}
[data-testid="stFileUploaderDropzone"] [data-testid="stBaseButton-secondary"]:hover *,
[data-testid="stFileUploader"] [data-testid="stBaseButton-secondary"]:hover * {
    color: #000000 !important;
    -webkit-text-fill-color: #000000 !important;
}
[data-testid="stFileUploaderDropzoneInstructions"] small,
[data-testid="stFileUploaderDropzoneInstructions"] span,
[data-testid="stFileUploaderDropzoneInstructions"] p {
    color: #000000 !important;
    -webkit-text-fill-color: #000000 !important;
}

/* Success notifications should use the academic palette, not green alerts. */
[data-testid="stAlert"]:has([data-testid="stAlertContentSuccess"]),
[data-testid="stAlert"]:has([data-testid="stAlertContentSuccess"]) > div {
    background: transparent !important;
    border: none !important;
    box-shadow: none !important;
}
[data-testid="stAlertContentSuccess"],
[data-testid="stAlertContentSuccess"] * {
    color: var(--burgundy) !important;
    -webkit-text-fill-color: var(--burgundy) !important;
}
[data-testid="stAlertContentSuccess"] svg {
    color: var(--burgundy) !important;
}

/* Error and warning messages use white text across the application. */
[data-testid="stAlertContentError"],
[data-testid="stAlertContentError"] *,
[data-testid="stAlertContentWarning"],
[data-testid="stAlertContentWarning"] * {
    color: #ffffff !important;
    -webkit-text-fill-color: #ffffff !important;
}
[data-testid="stAlertContentError"] svg,
[data-testid="stAlertContentWarning"] svg {
    color: #ffffff !important;
}

/* Empty-state notification on the visualization dashboard. */
.dashboard-empty-state {
    width: 100%;
    box-sizing: border-box;
    margin: 0.25rem 0;
    padding: 0.75rem 1rem;
    background: var(--burgundy) !important;
    border: 1px solid var(--burgundy) !important;
    border-radius: 0.5rem;
    color: #ffffff !important;
    -webkit-text-fill-color: #ffffff !important;
    font-size: 1rem;
    line-height: 1.5;
}

/* Primary batch action: burgundy by default, white with black text on hover. */
[data-testid="stButton"] [data-testid="stBaseButton-primary"] {
    background: var(--burgundy) !important;
    border-color: var(--burgundy) !important;
    color: #ffffff !important;
    -webkit-text-fill-color: #ffffff !important;
}
[data-testid="stButton"] [data-testid="stBaseButton-primary"] *,
[data-testid="stButton"] [data-testid="stBaseButton-primary"] p,
[data-testid="stButton"] [data-testid="stBaseButton-primary"] span {
    color: #ffffff !important;
    -webkit-text-fill-color: #ffffff !important;
}
[data-testid="stButton"] [data-testid="stBaseButton-primary"]:hover,
[data-testid="stButton"] [data-testid="stBaseButton-primary"]:active,
[data-testid="stButton"] [data-testid="stBaseButton-primary"]:focus {
    background: var(--paper) !important;
    border-color: var(--burgundy) !important;
    color: #000000 !important;
    -webkit-text-fill-color: #000000 !important;
}
[data-testid="stButton"] [data-testid="stBaseButton-primary"]:hover *,
[data-testid="stButton"] [data-testid="stBaseButton-primary"]:active *,
[data-testid="stButton"] [data-testid="stBaseButton-primary"]:focus * {
    color: #000000 !important;
    -webkit-text-fill-color: #000000 !important;
}

/* Match download actions to the burgundy primary visualization button. */
[data-testid="stDownloadButton"] button {
    background: var(--burgundy) !important;
    border-color: var(--burgundy) !important;
    color: #ffffff !important;
    -webkit-text-fill-color: #ffffff !important;
}
[data-testid="stDownloadButton"] button *,
[data-testid="stDownloadButton"] button p,
[data-testid="stDownloadButton"] button span {
    color: #ffffff !important;
    -webkit-text-fill-color: #ffffff !important;
}
[data-testid="stDownloadButton"] button svg {
    fill: #ffffff !important;
    stroke: #ffffff !important;
}
[data-testid="stDownloadButton"] button:hover,
[data-testid="stDownloadButton"] button:active,
[data-testid="stDownloadButton"] button:focus {
    background: var(--paper) !important;
    border-color: var(--burgundy) !important;
    color: #000000 !important;
    -webkit-text-fill-color: #000000 !important;
}
[data-testid="stDownloadButton"] button:hover *,
[data-testid="stDownloadButton"] button:active *,
[data-testid="stDownloadButton"] button:focus * {
    color: #000000 !important;
    -webkit-text-fill-color: #000000 !important;
}
[data-testid="stDownloadButton"] button:hover svg,
[data-testid="stDownloadButton"] button:active svg,
[data-testid="stDownloadButton"] button:focus svg {
    fill: #000000 !important;
    stroke: #000000 !important;
}

/* Keep text entered in dark form fields legible and remove browser spellcheck
   markings that can obscure the academic burgundy styling. */
[data-testid="stTextArea"] textarea {
    color: #ffffff !important;
    caret-color: #ffffff;
    -webkit-text-fill-color: #ffffff;
    background-color: #4d111d !important;
}
[data-testid="stTextArea"] textarea::placeholder {
    color: rgba(255,255,255,0.72) !important;
    -webkit-text-fill-color: rgba(255,255,255,0.72);
}

/* Keep processing feedback visible while a prediction is running. */
[data-testid="stStatusWidget"] svg {
    width: 1.35rem;
    height: 1.35rem;
}

.sentiment-result {
    display: flex;
    align-items: baseline;
    gap: 0.55rem;
    margin: 1rem 0;
    padding: 0.8rem 1rem;
    border-left: 6px solid #746d73;
    background: var(--paper);
    border-radius: 4px;
    box-shadow: 0 3px 10px rgba(77,17,29,0.08);
}
.sentiment-result.negative { border-left-color: #c62828; }
.sentiment-result.positive { border-left-color: #238b45; }
.sentiment-result-label {
    color: var(--ink);
    font-weight: 700;
}
.sentiment-result-symbol {
    font-family: Georgia, "Times New Roman", serif;
    font-size: 2.2rem;
    font-weight: 700;
    line-height: 1;
}
.sentiment-result.negative .sentiment-result-symbol { color: #c62828; }
.sentiment-result.positive .sentiment-result-symbol { color: #238b45; }

.probability-row {
    margin: 0.65rem 0 1.15rem;
}
.probability-label {
    margin-bottom: 0.35rem;
}
.probability-track {
    width: 100%;
    height: 0.78rem;
    overflow: hidden;
    background: #ded8d5;
    border-radius: 999px;
}
.probability-fill {
    height: 100%;
    min-width: 0.22rem;
    border-radius: 999px;
}
.probability-fill.negative { background: #c62828; }
.probability-fill.positive { background: #238b45; }
.probability-fill.neutral { background: #746d73; }

.confidence-score {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-top: 1.25rem;
    padding: 0.85rem 1rem;
    border: 1px solid #d8cecb;
    border-radius: 4px;
    background: var(--paper);
}
.confidence-score strong {
    color: var(--burgundy-dark);
    font-family: Georgia, "Times New Roman", serif;
    font-size: 1.35rem;
}

.analysis-loading {
    margin-top: 0.35rem;
    color: var(--muted);
    font-size: 0.82rem;
    font-style: italic;
}

.academic-kicker {
    color: var(--burgundy);
    font-size: 0.76rem;
    font-weight: 700;
    letter-spacing: 0.16em;
    text-transform: uppercase;
    margin-bottom: 0.35rem;
}
.academic-rule {
    width: 72px;
    height: 3px;
    background: var(--gold);
    margin: 0.7rem 0 1.2rem;
}
.academic-note {
    color: var(--muted);
    font-family: Georgia, "Times New Roman", serif;
    font-style: italic;
    border-left: 3px solid var(--gold);
    padding-left: 0.85rem;
}
</style>
"""


def apply_academic_theme():
    st.markdown(ACADEMIC_CSS, unsafe_allow_html=True)


def render_page_header(kicker, title, subtitle=None):
    st.markdown(f'<div class="academic-kicker">{kicker}</div>', unsafe_allow_html=True)
    st.title(title)
    st.markdown('<div class="academic-rule"></div>', unsafe_allow_html=True)
    if subtitle:
        st.markdown(f'<div class="academic-note">{subtitle}</div>', unsafe_allow_html=True)
