# AI Medical Prescription Verification System

This system provides AI-powered medical prescription verification, including drug interaction detection, age-appropriate dosage recommendations, and alternative medication suggestions.

## Features

- Drug Interaction Detection
- Age-Specific Dosage Recommendations
- Alternative Medication Suggestions
- NLP-Based Drug Information Extraction
- User-Friendly Streamlit Interface

## Setup

1. Clone the repository
2. Install dependencies: `pip install -r requirements.txt`
3. Create a `.env` file with your API keys (use `.env.example` as a template)
4. Run the backend: `uvicorn app.main:app --reload`
5. Run the frontend: `streamlit run app/frontend/app.py`

## Project Structure

```
.
├── app/
│   ├── __init__.py
│   ├── main.py              # FastAPI application
│   ├── api/                # API endpoints
│   ├── core/               # Core functionality
│   ├── models/             # Data models
│   ├── services/           # Business logic
│   └── frontend/           # Streamlit frontend
├── tests/                  # Test files
├── requirements.txt        # Python dependencies
└── README.md              # This file
```

## One-click Start (Windows)

- Open PowerShell in the project root and run:
  - `./start.ps1 -FreshInstall` (first time or after dependency changes)
  - `./start.ps1` (subsequent runs)

This launches:
- Backend: http://127.0.0.1:8000 (OpenAPI docs at `/docs`)
- Frontend: http://127.0.0.1:8501

## Environment Variables

Create a `.env` file in the project root with any of the following keys (optional but recommended):

- `HUGGINGFACE_API_KEY` — Used by the NLP extraction to call the Hugging Face Inference API
- `IBM_WATSON_API_KEY` — Used by IBM Watson NLU enrichment
- `IBM_WATSON_SERVICE_URL` — IBM Watson NLU service URL

The app works without these keys (with safe mock fallbacks), but you’ll get better results with valid keys.

## API Endpoints

- `POST /api/drug-interaction/check` — Check interactions for a list of drugs
- `GET /api/drug-interaction/drugs/{drug_name}` — Get basic drug info (enriched with IBM Watson if configured)
- `POST /api/dosage/recommend` — Get age-/weight-aware dosage recommendation (mock knowledge base)
- `GET /api/dosage/common-drugs` — Sample list of common drugs
- `POST /api/nlp/extract` — Extract drug entities (name, dosage, frequency) from free text using Hugging Face
