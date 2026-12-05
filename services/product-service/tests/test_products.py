from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health_returns_ok():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_list_products_returns_all_products():
    response = client.get("/products")

    assert response.status_code == 200
    products = response.json()
    assert len(products) == 3
    assert products[0]["name"] == "Wireless Mouse"


def test_get_product_by_id():
    response = client.get("/products/2")

    assert response.status_code == 200
    assert response.json() == {
        "id": 2,
        "name": "Mechanical Keyboard",
        "price": 2499.0,
        "stock": 20,
    }


def test_get_missing_product_returns_404():
    response = client.get("/products/99")

    assert response.status_code == 404
    assert response.json() == {"detail": "Product not found"}