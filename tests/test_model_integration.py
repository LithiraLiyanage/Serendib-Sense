import pytest

from fastapi.testclient import TestClient

from backend.main import app


pytestmark = pytest.mark.integration


@pytest.fixture(scope="module")
def client():

    with TestClient(app) as test_client:

        yield test_client


@pytest.mark.parametrize(
    "model",
    [
        "distilbert",
        "logistic_regression",
        "optimized_hybrid"
    ]
)
def test_real_model_prediction(client, model):

    response = client.post(
        "/api/predict",
        json={
            "review": "Sri Lanka has amazing beaches and friendly people.",
            "model": model
        }
    )

    assert response.status_code == 200

    data = response.json()

    assert data["model_id"] == model

    assert data["sentiment"] in [
        "positive",
        "negative",
        "neutral"
    ]

    scores = data["probabilities"]

    assert set(scores) == {
        "positive",
        "negative",
        "neutral"
    }

    assert all(
        0 <= score <= 1
        for score in scores.values()
    )

    assert sum(scores.values()) == pytest.approx(
        1.0,
        abs=1e-5
    )

    assert data["model_score"] == pytest.approx(
        scores[data["sentiment"]]
    )


@pytest.mark.parametrize(
    "review, expected",
    [
        (
            "Sri Lanka is a beautiful country with amazing beaches and friendly people.",
            "positive"
        ),
        (
            "The hotel was not clean and the staff were not helpful.",
            "negative"
        )
    ]
)
def test_distilbert_sentiment_examples(
    client,
    review,
    expected
):

    response = client.post(
        "/api/predict",
        json={
            "review": review,
            "model": "distilbert"
        }
    )

    assert response.status_code == 200

    assert response.json()["sentiment"] == expected


def test_real_batch_prediction(client):

    reviews = [
        "The beach was beautiful.",
        "The hotel was dirty and disappointing."
    ]

    response = client.post(
        "/api/batch-predict",
        json={
            "reviews": reviews,
            "model": "distilbert"
        }
    )

    assert response.status_code == 200

    data = response.json()

    assert data["total_reviews"] == len(reviews)

    assert len(data["predictions"]) == len(reviews)

    assert sum(data["summary"].values()) == len(reviews)


def test_real_explainable_ai(client):

    review = "The hotel was dirty and disappointing."

    prediction = client.post(
        "/api/predict",
        json={
            "review": review,
            "model": "logistic_regression"
        }
    )

    explanation = client.post(
        "/api/explain",
        json={
            "review": review,
            "top_k": 8
        }
    )

    assert prediction.status_code == 200

    assert explanation.status_code == 200

    predicted = prediction.json()

    explained = explanation.json()

    assert explained["model"] == "Logistic Regression"

    assert explained["sentiment"] == predicted["sentiment"]

    assert explained["model_score"] == pytest.approx(
        predicted["model_score"],
        abs=1e-6
    )

    assert explained["matched_features"] > 0

    assert all(
        feature["contribution"] > 0
        for feature in explained["supporting_features"]
    )

    assert all(
        feature["contribution"] < 0
        for feature in explained["opposing_features"]
    )