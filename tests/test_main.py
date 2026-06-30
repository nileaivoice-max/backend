from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_root_endpoint_returns_api_information():
    response = client.get("/")

    assert response.status_code == 200
    assert response.json()["message"] == "Welcome to the NileVoice API"


def test_openapi_schema_includes_models_for_redoc():
    response = client.get("/api/v1/openapi.json")

    assert response.status_code == 200
    schema = response.json()
    assert "components" in schema
    assert "schemas" in schema["components"]
    assert "UserResponse" in schema["components"]["schemas"]
    assert "RegisterRequest" in schema["components"]["schemas"]
