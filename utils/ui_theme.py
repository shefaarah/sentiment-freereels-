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

.stButton > button {
    min-height: 3.1rem;
    border: 1px solid var(--burgundy);
    border-radius: 4px;
    background: var(--paper);
    color: var(--burgundy-dark);
    font-family: Georgia, "Times New Roman", serif;
    font-size: 1.02rem;
    font-weight: 700;
    letter-spacing: 0.01em;
    box-shadow: 0 3px 10px rgba(77,17,29,0.08);
}
.stButton > button:hover {
    border-color: var(--burgundy-dark);
    background: var(--burgundy);
    color: white;
}

[data-testid="stExpander"] {
    background: var(--paper);
    border: 1px solid #d8cecb;
    border-radius: 5px;
    box-shadow: 0 5px 18px rgba(77,17,29,0.05);
}
[data-testid="stExpander"] summary {
    color: var(--burgundy-dark);
    font-family: Georgia, "Times New Roman", serif;
    font-weight: 700;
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

/* Streamlit status/spinner: retain the rotating icon, hide status text. */
[data-testid="stStatusWidget"] [data-testid="stMarkdownContainer"] {
    display: none !important;
}
[data-testid="stStatusWidget"] {
    font-size: 0 !important;
}
[data-testid="stStatusWidget"] svg {
    width: 1.35rem;
    height: 1.35rem;
}
[data-testid="stSpinner"] > div:last-child {
    display: none !important;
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
