import argparse
import json
import re

from urllib.request import Request, urlopen


BASE_URL = "http://127.0.0.1:8080"

MODELS = [
    "logistic_regression",
    "optimized_hybrid",
    "distilbert",
]

LABELS = {
    "positive",
    "neutral",
    "negative",
}


def request(path, payload=None):

    data = None

    if payload is not None:

        data = json.dumps(payload).encode("utf-8")

    req = Request(
        BASE_URL + path,
        data=data,
        headers={
            "Content-Type": "application/json"
        },
        method="POST" if data is not None else "GET",
    )

    with urlopen(req, timeout=240) as response:

        assert response.status == 200

        return response.read()


def get_json(path, payload=None):

    return json.loads(request(path, payload))


def verify_frontend():

    html = request("/").decode("utf-8")

    assert 'id="root"' in html

    scripts = re.findall(
        r'src="(/assets/[^"]+\.js)"',
        html,
    )

    assert scripts, "Frontend JavaScript missing"

    for script in scripts:

        assert request(script)

    print("[PASS] React production frontend")


def verify_api():

    health = get_json("/api/health")

    assert health["status"] == "ok"

    print("[PASS] FastAPI health endpoint")

    catalog = get_json("/api/models")

    assert len(catalog["models"]) == 3

    print("[PASS] AI model catalog")

    research = get_json("/api/research")

    assert research["test_records"] == 2423

    assert len(research["models"]) == 3

    print("[PASS] Research evaluation endpoint")


def verify_real_models():

    health = get_json("/api/health")

    artifacts = health["model_artifacts_present"]

    for model in MODELS:

        assert artifacts[model], (
            f"Model artifact missing: {model}"
        )

        result = get_json(
            "/api/predict",
            {
                "review": (
                    "Sri Lanka is a beautiful country "
                    "with amazing beaches and friendly people."
                ),
                "model": model,
            },
        )

        assert result["model_id"] == model

        assert result["sentiment"] in LABELS

        scores = result["probabilities"]

        assert set(scores) == LABELS

        assert all(
            0 <= value <= 1
            for value in scores.values()
        )

        assert abs(sum(scores.values()) - 1) < 1e-5

        print(
            f"[PASS] {model}: "
            f"{result['sentiment'].upper()} "
            f"({result['model_score'] * 100:.2f}%)"
        )

    negative = get_json(
        "/api/predict",
        {
            "review": (
                "The hotel was not clean "
                "and the staff were not helpful."
            ),
            "model": "distilbert",
        },
    )

    assert negative["sentiment"] == "negative"

    print("[PASS] DistilBERT negative review")


def main():

    parser = argparse.ArgumentParser()

    parser.add_argument(
        "--real-models",
        action="store_true",
    )

    args = parser.parse_args()

    print("=" * 65)
    print("SERENDIB SENSE - CLOUD VERIFICATION")
    print("=" * 65)

    verify_frontend()
    verify_api()

    if args.real_models:

        verify_real_models()

    print("=" * 65)
    print("ALL CLOUD CHECKS PASSED!")
    print("=" * 65)


if __name__ == "__main__":

    main()