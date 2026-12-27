from tests.asgi_client import ASGITestClient


def test_health_returns_ok(client: ASGITestClient) -> None:
    response = client.get("/api/v1/health")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "ok"
    assert "version" in data


def test_version_endpoint(client: ASGITestClient) -> None:
    response = client.get("/api/v1/version")
    assert response.status_code == 200
    data = response.json()
    assert data["app_name"] == "Integration Simulator"
    assert data["version"] == "0.9.2"
    assert data["environment"] == "development"


def test_list_products_includes_upguard_placeholder(client: ASGITestClient) -> None:
    response = client.get("/api/v1/products")
    assert response.status_code == 200
    products = response.json()
    ids = [p["id"] for p in products]
    assert "upguard" in ids
    assert "demo-http" in ids


def test_api_responses_are_private(client: ASGITestClient) -> None:
    for path in ["/api/v1/version", "/api/v1/products/example-unknown"]:
        response = client.get(path)
        assert response.headers["cache-control"] == "no-store"
        assert response.headers["x-content-type-options"] == "nosniff"
        assert response.headers["referrer-policy"] == "no-referrer"
        assert response.headers["x-frame-options"] == "DENY"


def test_console_policy_on_deep_links(tmp_path) -> None:
    from app.core.response_headers import ResponseHeaders
    from app.core.spa_static import SPAStaticFiles
    from fastapi import FastAPI

    (tmp_path / "index.html").write_text("<html></html>")
    console = FastAPI()
    console.add_middleware(ResponseHeaders)
    console.mount("/", SPAStaticFiles(directory=tmp_path, html=True))
    with ASGITestClient(console) as client:
        response = client.get("/raw-logs")
    assert response.status_code == 200
    policy = response.headers["content-security-policy"]
    assert "frame-ancestors 'none'" in policy
    assert "script-src 'self'" in policy
    assert "object-src 'none'" in policy
    assert response.headers["cache-control"] == "no-cache"
