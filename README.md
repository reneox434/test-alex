# CFDI to Excel Extractor

A Streamlit app that extracts data from Mexican electronic invoices (CFDI) in XML format and exports it to an Excel file.

Upload one or more XML files, and the app reads the key fields from the comprobante and the fiscal stamp of each one, shows them in a table, and lets you download everything as an `.xlsx`.

## Features

- Upload **multiple XML files** at once.
- Extracts per invoice: `Fecha`, `FechaTimbrado`, `Folio`, `Total`, and `Moneda`.
- **Per-file error handling**: if an XML isn't a valid CFDI (missing `Comprobante` or `TimbreFiscalDigital`), it's reported and skipped without stopping the rest of the batch.
- Sum of the total across processed invoices.
- Download the result as Excel.

## Requirements

- Python 3.11 or higher
- [uv](https://docs.astral.sh/uv/) as the dependency manager

Main dependencies: `streamlit`, `pandas`, `beautifulsoup4`, `lxml`, `openpyxl`.

## Local setup and usage

```bash
# clone the repo
git clone https://github.com/<your-username>/<your-repo>.git
cd <your-repo>

# create the environment and install dependencies from the lock file
uv sync

# run the app
uv run streamlit run app.py
```

The app will be available at `http://localhost:8501`.

## Deploying to Streamlit Community Cloud

1. Push the repo to GitHub with `app.py` and a `requirements.txt` at the root.
   To generate `requirements.txt` from uv:
   ```bash
   uv export --no-hashes --no-dev -o requirements.txt
   ```
2. Go to [share.streamlit.io](https://share.streamlit.io), sign in with GitHub, and choose **New app**.
3. Select the repo, the branch, and `app.py`, then click **Deploy**.

> Note: Community Cloud doesn't read `uv.lock` directly; it installs dependencies from `requirements.txt`. Every push to the connected branch redeploys the app automatically.

## Project structure

```
.
├── app.py              # Streamlit application
├── pyproject.toml      # configuration and dependencies (uv)
├── uv.lock             # locked versions
├── requirements.txt    # generated for the Streamlit Cloud deploy
└── README.md
```

## Notes

- The app uses BeautifulSoup's `"xml"` parser (requires `lxml`) and `openpyxl` as the engine to export to Excel.
- XML data may contain sensitive information (RFC, amounts). Don't push test files to a public repository.
