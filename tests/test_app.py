"""Tests for the Atelier Vera Flask clothing brand application."""

import pytest
from app import create_app


@pytest.fixture
def client():
    app = create_app()
    app.config["TESTING"] = True
    with app.test_client() as test_client:
        yield test_client


def test_home_page(client):
    response = client.get("/")
    assert response.status_code == 200
    assert b"Atelier Vera" in response.data
    assert b"Structured Wool Coat" in response.data


def test_shop_page_and_category_filter(client):
    response = client.get("/shop")
    assert response.status_code == 200
    assert b"Cashmere Wrap Scarf" in response.data

    filtered = client.get("/shop?category=outerwear")
    assert filtered.status_code == 200
    assert b"Structured Wool Coat" in filtered.data
    assert b"Cashmere Wrap Scarf" not in filtered.data


def test_product_detail_and_404(client):
    ok = client.get("/product/structured-wool-coat")
    assert ok.status_code == 200
    assert b"100% Virgin Wool" in ok.data

    missing = client.get("/product/non-existent-item")
    assert missing.status_code == 404


def test_bag_add_and_remove(client):
    add_resp = client.post(
        "/bag/add",
        data={"slug": "organic-poplin-shirt", "size": "M"},
        follow_redirects=True,
    )
    assert add_resp.status_code == 200
    assert b"Bag (1)" in add_resp.data

    bag_resp = client.get("/bag")
    assert bag_resp.status_code == 200
    assert b"Organic Poplin Shirt" in bag_resp.data

    remove_resp = client.post(
        "/bag/remove",
        data={"slug": "organic-poplin-shirt", "size": "M"},
        follow_redirects=True,
    )
    assert remove_resp.status_code == 200
    assert b"Your bag is currently empty." in remove_resp.data


def test_about_and_health(client):
    about_resp = client.get("/about")
    assert about_resp.status_code == 200

    health_resp = client.get("/health")
    assert health_resp.status_code == 200
    assert health_resp.get_json() == {"status": "ok", "brand": "Atelier Vera"}
