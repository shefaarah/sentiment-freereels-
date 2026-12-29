# Sentiment FreeReels

A Streamlit application for sentiment analysis of FreeReels app reviews using an XLM-RoBERTa model. The model is configured for binary classification with the labels **Negative** and **Positive**.

## Link to Web 
https://shefaarah-sentiment-freereels--app-ui-mcdqdi.streamlit.app/

## Features

- Main page with model, dataset, and test-set accuracy summaries.
- **Single Prediction** page.
- **Batch Prediction** page.
- **Visualization Dashboard** page.

> The feature pages in the `pages/` directory are currently placeholders and need to be implemented to provide the full prediction and visualization workflows.

## Project Structure

```text
.
|-- app.py
|-- pages/
|   |-- 1_Prediksi_Tunggal.py
|   |-- 2_Batch_Prediction.py
|   `-- 3_Dashboard_Visualisasi.py
|-- utils/
|   `-- model_utils.py
|-- saved_xlmr_sentiment/
|   |-- config.json
|   |-- model.safetensors
|   `-- tokenizer files
|-- data/
|-- notebooks/
|-- requirements.txt
`-- README.MD
```

## Requirements

- Python 3.9 or newer is recommended.
- The dependencies listed in `requirements.txt`.

## Installation

1. Change to the project directory.

   ```bash
   cd sentiment_freereels
   ```

2. Create and activate a virtual environment (optional but recommended).

   ```bash
   python -m venv .venv
   ```

   Activate on Windows:

   ```bash
   .venv\Scripts\activate
   ```

   Activate on Linux/macOS:

   ```bash
   source .venv/bin/activate
   ```

3. Install the dependencies.

   ```bash
   pip install -r requirements.txt
   ```

## Running the Application

Run the application from the project root:

```bash
streamlit run app.py
```

Streamlit will provide a local application address in the terminal (usually `http://localhost:8501`).

## Model

The model is stored in `saved_xlmr_sentiment/` and loaded through `utils/model_utils.py` using Hugging Face Transformers' `AutoTokenizer` and `AutoModelForSequenceClassification`.

Model configuration:

- Architecture: `XLMRobertaForSequenceClassification`
- Labels: `Negative` (0) and `Positive` (1)
- Maximum prediction input length: 128 tokens
- Default prediction batch size: 16

The `predict_texts(texts, batch_size=16)` function in `utils/model_utils.py` cleans empty values, runs inference in batches, and returns softmax probabilities for each text.

## Main Dependencies

- Streamlit
- PyTorch
- Transformers
- pandas
- openpyxl
- Matplotlib
- wordcloud
