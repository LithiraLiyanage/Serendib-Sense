"""Smoke test for the Docker stack; no trained artifacts required."""
import json
import time
from html.parser import HTMLParser
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen
from urllib.parse import urljoin

BASE = "http://127.0.0.1:8080"


def get(path):
    with urlopen(BASE + path, timeout=10) as response:
        return response.read()


class Assets(HTMLParser):
    def __init__(self):
        super().__init__()
        self.scripts = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "script" and attrs.get("src"):
            self.scripts.append(attrs["src"])


def main():
    for attempt in range(30):
        try:
            html = get("/").decode("utf-8")
            health = json.loads(get("/api/health"))
            break
        except (URLError, TimeoutError):
            if attempt == 29:
                raise
            time.sleep(2)
    assert 'id="root"' in html, "React root missing"
    assets = Assets()
    assets.feed(html)
    assert assets.scripts, "Frontend JavaScript asset missing"
    for script in assets.scripts:
        url = urljoin(BASE + "/", script)
        assert url.startswith(BASE + "/"), url
        with urlopen(url, timeout=10) as response:
            assert response.read(), "Empty JavaScript asset"
    assert health["status"] == "ok"
    assert set(health["model_artifacts_present"]) == {
        "distilbert", "logistic_regression", "optimized_hybrid"
    }
    catalog = json.loads(get("/api/models"))
    assert len(catalog["models"]) == 3
    report = json.loads(get("/api/research"))
    assert report["test_records"] > 0 and len(report["models"]) == 3
    request = Request(BASE + "/api/predict", data=b'{"review":""}',
                      headers={"Content-Type": "application/json"}, method="POST")
    try:
        with urlopen(request, timeout=10):
            raise AssertionError("Invalid review was accepted")
    except HTTPError as exc:
        assert exc.code == 422, exc.code
    print("Docker smoke tests passed: frontend assets, health, models, research, validation.")


if __name__ == "__main__":
    main()
