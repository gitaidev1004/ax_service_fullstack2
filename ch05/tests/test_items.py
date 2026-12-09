"""품목 API 테스트."""


def test_create_item(client):
    res = client.post("/items", json={"name": "생수 2L", "price": 1250})
    assert res.status_code == 201
    body = res.json()
    assert body["name"] == "생수 2L"
    assert body["price"] == 1250
    assert body["id"] > 0


def test_list_items(client):
    client.post("/items", json={"name": "생수 2L", "price": 1250})
    client.post("/items", json={"name": "컵라면", "price": 1050})

    res = client.get("/items")
    assert res.status_code == 200
    body = res.json()
    assert body["total"] == 2
    assert len(body["items"]) == 2


def test_get_item_404(client):
    res = client.get("/items/9999")
    assert res.status_code == 404
    assert res.json()["detail"] == "품목을 찾을 수 없습니다"


def test_create_item_invalid_price(client):
    res = client.post("/items", json={"name": "생수 2L", "price": -100})
    assert res.status_code == 422
