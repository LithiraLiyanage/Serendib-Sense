"""Measure cold-start and warm API latency on locally available model artifacts."""
import json
import math
import platform
import statistics
import time
from pathlib import Path

from fastapi.testclient import TestClient
from backend.main import app

ROOT = Path(__file__).resolve().parents[1]
MODELS = ("logistic_regression", "optimized_hybrid", "distilbert")
REVIEWS = [
    "Sri Lanka has beautiful beaches and friendly people.",
    "The hotel was dirty and the service was disappointing.",
    "The museum opens at nine in the morning.",
    "The scenery was beautiful but the tickets were expensive.",
    "The staff were not helpful and the room was not clean.",
]
REPEATS = 2

def timed_prediction(client, model, review):
    start = time.perf_counter()
    response = client.post("/api/predict", json={"review": review, "model": model})
    elapsed_ms = (time.perf_counter() - start) * 1000
    if response.status_code != 200:
        raise RuntimeError(f"{model}: HTTP {response.status_code}: {response.text}")
    return elapsed_ms

def main():
    results = {}
    with TestClient(app) as client:
        for model in MODELS:
            print(f"Benchmarking {model}...", flush=True)
            first = timed_prediction(client, model, REVIEWS[0])
            samples = [
                timed_prediction(client, model, review)
                for _ in range(REPEATS)
                for review in REVIEWS
            ]
            p95 = sorted(samples)[math.ceil(0.95 * len(samples)) - 1]
            result = {
                "first_request_ms": round(first, 3),
                "warm_mean_ms": round(statistics.mean(samples), 3),
                "warm_median_ms": round(statistics.median(samples), 3),
                "warm_p95_ms": round(p95, 3),
                "warm_requests": len(samples),
            }
            results[model] = result
            print(json.dumps(result, indent=2), flush=True)
    report = {
        "measurement": "in-process FastAPI TestClient; no network latency",
        "device": "cpu",
        "platform": platform.system(),
        "python_version": platform.python_version(),
        "models": results,
    }
    path = ROOT / "reports" / "inference_benchmark.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(f"Report saved: {path}")

if __name__ == "__main__":
    main()
