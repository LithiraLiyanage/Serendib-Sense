import json
import logging

from pathlib import Path
from functools import lru_cache
from threading import Lock
from typing import Annotated, Literal

import joblib

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from pydantic import BaseModel, Field, StringConstraints

from src.preprocess import clean_text

def predict_batch(reviews):
    from src.transformer_predict import predict_batch as transformer_predict
    return transformer_predict(reviews)

from src.explain import explain_review, load_model


# ==========================================
# CONFIGURATION
# ==========================================

ROOT = Path(__file__).resolve().parents[1]

MODEL_DIR = ROOT / "models"

REPORT_PATH = ROOT / "reports" / "final_research_results.json"

logger = logging.getLogger(__name__)

inference_lock = Lock()

LABELS = ["negative", "neutral", "positive"]

MODEL_NAMES = {
    "distilbert": "DistilBERT",
    "logistic_regression": "Logistic Regression",
    "optimized_hybrid": "Optimized Hybrid"
}


# ==========================================
# API APPLICATION
# ==========================================

app = FastAPI(
    title="Serendib Sense AI API",
    description=(
        "AI-powered Sri Lankan tourism "
        "sentiment intelligence platform."
    ),
    version="1.0.0"
)


# ==========================================
# CORS CONFIGURATION
# ==========================================

app.add_middleware(

    CORSMiddleware,

    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173"
    ],

    allow_credentials=False,

    allow_methods=["GET", "POST"],

    allow_headers=["Content-Type"]

)


# ==========================================
# REQUEST AND RESPONSE SCHEMAS
# ==========================================

ModelName = Literal[
    "distilbert",
    "logistic_regression",
    "optimized_hybrid"
]

Sentiment = Literal[
    "negative",
    "neutral",
    "positive"
]

ReviewText = Annotated[
    str,
    StringConstraints(
        strip_whitespace=True,
        min_length=1,
        max_length=8000
    )
]


class PredictionRequest(BaseModel):

    review: ReviewText

    model: ModelName = "distilbert"


class BatchRequest(BaseModel):

    reviews: list[ReviewText] = Field(
        min_length=1,
        max_length=32
    )

    model: ModelName = "distilbert"


class ExplanationRequest(BaseModel):

    review: ReviewText

    top_k: int = Field(
        default=8,
        ge=1,
        le=20
    )


class PredictionResult(BaseModel):

    model_id: ModelName

    model: str

    sentiment: Sentiment

    model_score: float

    probabilities: dict[str, float]


# ==========================================
# MODEL MANAGEMENT
# ==========================================

@lru_cache(maxsize=1)
def load_hybrid_model():

    return joblib.load(
        MODEL_DIR / "optimized_model.joblib"
    )


def available_models():

    return {

        "distilbert": (
            MODEL_DIR / "transformer" / "config.json"
        ).is_file(),

        "logistic_regression": (
            MODEL_DIR / "best_model.joblib"
        ).is_file(),

        "optimized_hybrid": (
            MODEL_DIR / "optimized_model.joblib"
        ).is_file()

    }


# ==========================================
# UNIFIED PREDICTION ENGINE
# ==========================================

def run_predictions(reviews, model_id):

    cleaned = [
        clean_text(review)
        for review in reviews
    ]

    if any(not review for review in cleaned):

        raise HTTPException(
            status_code=422,
            detail="Reviews cannot be empty."
        )

    try:

        with inference_lock:

            if model_id == "distilbert":

                results = []

                for index in range(0, len(cleaned), 8):

                    results.extend(
                        predict_batch(
                            cleaned[index:index + 8]
                        )
                    )

                return [

                    {
                        **result,
                        "model_id": model_id
                    }

                    for result in results

                ]

            if model_id == "logistic_regression":

                model = load_model()

            else:

                model = load_hybrid_model()

            predictions = model.predict(cleaned)

            probabilities = model.predict_proba(
                cleaned
            )

            results = []

            for sentiment, scores in zip(
                predictions,
                probabilities
            ):

                distribution = {

                    str(label): float(score)

                    for label, score in zip(
                        model.classes_,
                        scores
                    )

                }

                results.append({

                    "model_id": model_id,

                    "model": MODEL_NAMES[model_id],

                    "sentiment": str(sentiment),

                    "model_score": distribution[
                        str(sentiment)
                    ],

                    "probabilities": distribution

                })

            return results

    except FileNotFoundError:

        raise HTTPException(
            status_code=503,
            detail="Requested model files are unavailable."
        )

    except Exception:

        logger.exception("Model inference failed")

        raise HTTPException(
            status_code=500,
            detail="Model inference failed."
        )


# ==========================================
# ROOT ENDPOINT
# ==========================================

@app.get("/")
def home():

    return {

        "name": "Serendib Sense AI",

        "description":
            "Sri Lankan Tourism Intelligence",

        "version": "1.0.0",

        "documentation": "/docs"

    }


# ==========================================
# HEALTH CHECK
# ==========================================

@app.get("/api/health")
def health():

    return {

        "status": "ok",

        "device": "cpu",

        "model_artifacts_present": available_models()

    }


# ==========================================
# AVAILABLE MODELS
# ==========================================

@app.get("/api/models")
def models():

    availability = available_models()

    return {

        "default_model": "distilbert",

        "models": [

            {
                "id": model_id,
                "name": model_name,
                "artifacts_present": availability[model_id]
            }

            for model_id, model_name in MODEL_NAMES.items()

        ]

    }


# ==========================================
# SINGLE REVIEW PREDICTION
# ==========================================

@app.post(
    "/api/predict",
    response_model=PredictionResult
)
def predict(request: PredictionRequest):

    return run_predictions(
        [request.review],
        request.model
    )[0]


# ==========================================
# BATCH REVIEW PREDICTION
# ==========================================

@app.post("/api/batch-predict")
def batch_predict(request: BatchRequest):

    results = run_predictions(
        request.reviews,
        request.model
    )

    summary = {
        label: 0
        for label in LABELS
    }

    for result in results:

        summary[result["sentiment"]] += 1

    return {

        "model_id": request.model,

        "total_reviews": len(results),

        "summary": summary,

        "predictions": results

    }


# ==========================================
# EXPLAINABLE AI
# ==========================================

@app.post("/api/explain")
def explain(request: ExplanationRequest):

    try:

        with inference_lock:

            explanation = explain_review(
                request.review,
                top_k=request.top_k
            )

        return {

            "model": "Logistic Regression",

            "method": "TF-IDF feature contributions",

            **explanation

        }

    except FileNotFoundError:

        raise HTTPException(
            status_code=503,
            detail="Explanation model is unavailable."
        )

    except Exception:

        logger.exception("Explanation failed")

        raise HTTPException(
            status_code=500,
            detail="Explanation failed."
        )


# ==========================================
# RESEARCH RESULTS
# ==========================================

@app.get("/api/research")
def research_results():

    if not REPORT_PATH.is_file():

        raise HTTPException(
            status_code=404,
            detail="Research report not found."
        )

    return json.loads(
        REPORT_PATH.read_text(
            encoding="utf-8"
        )
    )