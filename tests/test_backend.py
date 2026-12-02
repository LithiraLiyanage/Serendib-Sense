import json

import pytest
import numpy as np

from fastapi.testclient import TestClient

import backend.main as backend


@pytest.fixture
def client():

    with TestClient(backend.app) as test_client:

        yield test_client


# Simulated inference for API contract testing.
# This does not measure trained model accuracy.

def fake_transformer(reviews):

    results = []

    for review in reviews:

        if "dirty" in review.lower():

            label = "negative"

        elif "museum" in review.lower():

            label = "neutral"

        else:

            label = "positive"

        scores = {
            "negative": 0.1,
            "neutral": 0.1,
            "positive": 0.1
        }

        scores[label] = 0.8

        results.append({
            "model": "DistilBERT",
            "sentiment": label,
            "model_score": scores[label],
            "probabilities": scores
        })

    return results


def test_root_endpoint(client):

    response = client.get("/")

    assert response.status_code == 200

    assert response.json()["name"] == (
        "Serendib Sense AI"
    )


def test_health_endpoint(
    client,
    monkeypatch,
    tmp_path
):

    monkeypatch.setattr(
        backend,
        "MODEL_DIR",
        tmp_path
    )

    response = client.get("/api/health")

    assert response.status_code == 200

    data = response.json()

    assert data["status"] == "ok"

    assert data["device"] == "cpu"

    assert data["model_artifacts_present"] == {
        "distilbert": False,
        "logistic_regression": False,
        "optimized_hybrid": False
    }


def test_model_catalog(client):

    response = client.get("/api/models")

    assert response.status_code == 200

    data = response.json()

    assert data["default_model"] == "distilbert"

    assert len(data["models"]) == 3


def test_distilbert_prediction(
    client,
    monkeypatch
):

    monkeypatch.setattr(
        backend,
        "predict_batch",
        fake_transformer
    )

    response = client.post(
        "/api/predict",
        json={
            "review": "Sri Lanka is beautiful.",
            "model": "distilbert"
        }
    )

    assert response.status_code == 200

    data = response.json()

    assert data["sentiment"] == "positive"

    assert data["model_id"] == "distilbert"

    assert sum(
        data["probabilities"].values()
    ) == pytest.approx(1.0)


@pytest.mark.parametrize(
    "body",
    [
        {"review": ""},
        {"review": "   "},
        {"review": "x" * 8001},
        {
            "review": "Beautiful country.",
            "model": "unknown"
        }
    ]
)
def test_invalid_prediction(client, body):

    response = client.post(
        "/api/predict",
        json=body
    )

    assert response.status_code == 422


def test_batch_prediction(client, monkeypatch):

    monkeypatch.setattr(
        backend,
        "predict_batch",
        fake_transformer
    )

    response = client.post(
        "/api/batch-predict",
        json={
            "reviews": [
                "Beautiful beaches.",
                "The hotel was dirty.",
                "The museum opens at nine."
            ],
            "model": "distilbert"
        }
    )

    assert response.status_code == 200

    data = response.json()

    assert data["total_reviews"] == 3

    assert data["summary"] == {
        "negative": 1,
        "neutral": 1,
        "positive": 1
    }

    assert len(data["predictions"]) == 3


@pytest.mark.parametrize(
    "reviews",
    [
        [],
        ["Valid review"] * 33
    ]
)
def test_invalid_batch_size(client, reviews):

    response = client.post(
        "/api/batch-predict",
        json={"reviews": reviews}
    )

    assert response.status_code == 422


class FakeClassicalModel:

    classes_ = np.array([
        "negative",
        "neutral",
        "positive"
    ])

    def predict(self, reviews):

        return np.array(
            ["positive"] * len(reviews)
        )

    def predict_proba(self, reviews):

        return np.array(
            [[0.1, 0.2, 0.7]] * len(reviews)
        )


@pytest.mark.parametrize(
    "model_id, loader",
    [
        (
            "logistic_regression",
            "load_model"
        ),
        (
            "optimized_hybrid",
            "load_hybrid_model"
        )
    ]
)
def test_classical_model_selection(
    client,
    monkeypatch,
    model_id,
    loader
):

    monkeypatch.setattr(
        backend,
        loader,
        lambda: FakeClassicalModel()
    )

    response = client.post(
        "/api/predict",
        json={
            "review": "Wonderful tourist attraction.",
            "model": model_id
        }
    )

    assert response.status_code == 200

    assert response.json()["model_id"] == model_id

    assert response.json()["sentiment"] == "positive"


def test_missing_model(client, monkeypatch):

    def missing_model(reviews):

        raise FileNotFoundError("Model unavailable")

    monkeypatch.setattr(
        backend,
        "predict_batch",
        missing_model
    )

    response = client.post(
        "/api/predict",
        json={"review": "Beautiful country."}
    )

    assert response.status_code == 503


def test_explain_endpoint(
    client,
    monkeypatch
):

    def fake_explanation(review, top_k):

        return {
            "sentiment": "negative",
            "runner_up": "neutral",
            "model_score": 0.8,
            "matched_features": 2,
            "decision_margin": 1.2,
            "supporting_features": [
                {
                    "feature": "dirty",
                    "contribution": 0.9
                }
            ],
            "opposing_features": []
        }

    monkeypatch.setattr(
        backend,
        "explain_review",
        fake_explanation
    )

    response = client.post(
        "/api/explain",
        json={
            "review": "The hotel was dirty.",
            "top_k": 8
        }
    )

    assert response.status_code == 200

    data = response.json()

    assert data["model"] == "Logistic Regression"

    assert data["supporting_features"][0][
        "feature"
    ] == "dirty"


def test_research_endpoint(
    client,
    monkeypatch,
    tmp_path
):

    report_path = tmp_path / "results.json"

    report = {
        "test_records": 2423,
        "models": {}
    }

    report_path.write_text(
        json.dumps(report),
        encoding="utf-8"
    )

    monkeypatch.setattr(
        backend,
        "REPORT_PATH",
        report_path
    )

    response = client.get("/api/research")

    assert response.status_code == 200

    assert response.json() == report


def test_missing_research_report(
    client,
    monkeypatch,
    tmp_path
):

    monkeypatch.setattr(
        backend,
        "REPORT_PATH",
        tmp_path / "missing.json"
    )

    response = client.get("/api/research")

    assert response.status_code == 404