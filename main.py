from fastapi import FastAPI, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

app = FastAPI(
    title="AI Medical Prescription Verification API",
    description="API for verifying medical prescriptions using AI",
    version="1.0.0"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
async def root():
    return {"message": "Welcome to the AI Medical Prescription Verification API"}

@app.get("/health")
async def health_check():
    return {"status": "healthy"}

# Import and include routers
from app.api import drug_interaction, dosage_recommendation, medication_suggestion
from app.api import nlp as nlp_api

app.include_router(drug_interaction.router, prefix="/api/drug-interaction", tags=["Drug Interaction"])
app.include_router(dosage_recommendation.router, prefix="/api/dosage", tags=["Dosage Recommendation"])
app.include_router(medication_suggestion.router, prefix="/api/medication", tags=["Medication Suggestion"])
app.include_router(nlp_api.router, prefix="/api/nlp", tags=["NLP"])

# Diagnostics: report external service availability
@app.get("/health/deps")
async def health_deps():
    # Import locally to avoid import-order issues
    from app.services.ibm_service import IBMWatsonService
    from app.services.nlp_service import NLPService

    ibm = IBMWatsonService()
    nlp = NLPService()

    return {
        "ibm_watson": {
            "enabled": getattr(ibm, "enabled", False),
            "has_api_key": bool(os.getenv("IBM_WATSON_API_KEY")),
            "service_url_set": bool(os.getenv("IBM_WATSON_SERVICE_URL")),
        },
        "huggingface": {
            "enabled": bool(os.getenv("HUGGINGFACE_API_KEY")),
            "model_candidates": getattr(nlp, "model_candidates", []),
        },
        "version": os.getenv("APP_VERSION", "1.0.0"),
        "status": "ok",
    }
