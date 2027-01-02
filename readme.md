# Reliance Research Assistant

Ask questions about Reliance Industries. The assistant chooses between share price data, its annual report (with page citations) and an experimental LSTM forecast.

**This is a learning project, not investment advice.**

## How it works

- **Prices:** yfinance → Pandas → PostgreSQL
- **Report search (RAG):** PDF → text chunks (1000 characters, 200 overlap) → ChromaDB → Gemini
- **Forecast:** LSTM on the previous 60 closing prices
- **Tool calling:** Gemini picks the price, report or forecast function
- **Caching and history:** Redis (answers kept for 1 hour) and MongoDB
- **Interface:** Streamlit

## Setup (macOS)

Start PostgreSQL, Redis and MongoDB, and create a database named `stocks`.

```
python -m pip install pandas numpy yfinance scikit-learn tensorflow matplotlib sqlalchemy psycopg2-binary pypdf chromadb google-genai redis pymongo streamlit
export GEMINI_API_KEY="your-key"
```

Save the annual report as `reliance_report.pdf`, then run:

```
python step1.py            # download and clean prices
python step2.py            # load into PostgreSQL
python step3.py            # train and save the LSTM (close the chart)
python step5.py            # extract and chunk the report
python step6.py            # build the search index
streamlit run app.py
```

## Results

- A repeated question took 0.03 s from cache. A first-time forecast question took 4.8 to 9.7 s.
- Retrieval found an expected page for 2 of 2 test questions. This sample is too small to show overall accuracy.

## Limitations

- Covers one company and one annual report.
- Prices update only when the data scripts are run again.
- The forecast has not been shown to beat "tomorrow = today".
- Cached answers can be up to 1 hour old.

## Next steps

- A larger test set, then reranking
- Support for more companies
- A daily price update job