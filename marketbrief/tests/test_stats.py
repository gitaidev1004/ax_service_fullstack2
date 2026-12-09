"""통계 API 테스트."""


def test_summary_empty(client):
    """자료가 없어도 오류 없이 0을 돌려준다."""
    res = client.get("/stats/summary")
    assert res.status_code == 200
    body = res.json()
    assert body["item_count"] == 0
    assert body["avg_price"] == 0


def test_summary_with_data(client):
    client.post("/items", json={"name": "생수 2L", "price": 1000})
    client.post("/items", json={"name": "컵라면", "price": 2000})

    body = client.get("/stats/summary").json()
    assert body["item_count"] == 2
    assert body["avg_price"] == 1500.0
    assert body["max_price"] == 2000
    assert body["min_price"] == 1000


def test_top_items_order(client):
    client.post("/items", json={"name": "생수 2L", "price": 1000})
    client.post("/items", json={"name": "컵라면", "price": 2000})
    client.post("/members", json={"email": "a@b.com", "name": "가나"})
    client.post("/members", json={"email": "c@d.com", "name": "다라"})
    client.post("/watchlists", json={"member_id": 1, "item_id": 1})
    client.post("/watchlists", json={"member_id": 2, "item_id": 1})
    client.post("/watchlists", json={"member_id": 1, "item_id": 2})

    rows = client.get("/stats/top-items").json()
    assert rows[0]["name"] == "생수 2L"
    assert rows[0]["fans"] == 2
    assert rows[1]["fans"] == 1
