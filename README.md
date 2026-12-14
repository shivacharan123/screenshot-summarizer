# Screenshot Summarizer

[![Unit tests](https://github.com/shivacharan123/screenshot-summarizer/actions/workflows/tests.yml/badge.svg?branch=main)](https://github.com/shivacharan123/screenshot-summarizer/actions/workflows/tests.yml)

Turn a screenshot into searchable text and a short summary. Upload a PNG or JPEG, compare the OCR result with the image and ask a follow-up question in Streamlit.

**[Explore a sample screenshot](https://shivacharan123.github.io/shiva_charan_gaddala.github.io/demos/screenshot.html)** · See how a short version number can disappear during OCR cleanup. The walkthrough uses fixed examples.

```mermaid
flowchart LR
    A[Image] --> B[OpenCV threshold]
    B --> C[Tesseract OCR]
    C --> D[Text cleanup]
    D --> E[Groq summary]
    D --> F[Streamlit review]
    E --> F
```

## Run locally

Use Python 3.11 and install the Tesseract executable with English language data. Put it on your PATH or set `TESSERACT_CMD` to its full path. The app also checks the standard Windows installation folder.

```sh
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

In PowerShell, activate with `.\.venv\Scripts\Activate.ps1`. Set `GROQ_API_KEY` in your environment or in an untracked `.env` in the project root. Run `python -m streamlit run app.py` and open the local URL it prints.

Start with **Manual Upload** and a non-sensitive image. **Auto-Scan Local** looks in `~/Pictures/Screenshots` by default. Set `SCREENSHOT_DIR` to change the folder, then click **Sync Latest Capture**.

## What happens to the data?

[OpenCV and Tesseract](ocr_utils.py) run locally. The [summary client](llm_utils.py) sends extracted text to Groq using `llama-3.1-8b-instant`. Follow-ups also send the summary and the question. Use sample content and keep credentials out of screenshots.

## Tests and trade-offs

Run `python -m unittest discover -s tests -v`. Tests exercise the threshold, line filtering and unreadable input with a mocked OCR engine. They need no API key.

A fixed threshold is easy to inspect, but dark backgrounds can hurt recognition. Dropping lines of five characters or fewer reduces noise and can also lose prices, dates and version numbers. The next step is to compare adaptive thresholding and short-line retention against a small set of labeled screenshots.
