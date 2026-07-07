import pytest


async def test_search_returns_doc(client):
    response = await client.get("/api/search", params={"query": "булл"})
    assert response.status_code == 200

    data = response.json()
    expected_id = data[0]["id"]
    assert expected_id == 1

async def test_search_returns_all_fields(client):
    response = await client.get("/api/search", params={"query": "булл"})
    doc = response.json()[0]
 
    assert "id" in doc
    assert "text" in doc
    assert "created_date" in doc
    assert "rubrics" in doc

async def test_search_max_20_results(client):
    response = await client.get("/api/search", params={"query": "много"})
    data = response.json()
    assert len(data) <= 20

async def test_search_sorted_by_date(client):
    response = await client.get("/api/search", params={"query": "много"})
    data = response.json()
 
    if len(data) < 2:
        pytest.skip("Недостаточно результатов для проверки сортировки")
 
    dates = [d["created_date"] for d in data]
    assert dates == sorted(dates, reverse=True)

async def test_search_returns_empty_res(client):
    response = await client.get("/api/search", params={"query": "404"})
    assert response.status_code == 200

    data = response.json()
    assert data == []

async def test_search_no_query_returns_422(client):
    response = await client.get("/api/search", params={})
    assert response.status_code == 422
