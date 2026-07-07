from app.services.elastic import client as es_client
from app.models.post import Post
from app.db.session import async_session_maker
from tests.conftest import test_index


async def test_delete_returns_ok(client):
    response = await client.delete("/api/delete/1")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"

async def test_delete_removes_from_db(client):
    post_id = 1
    await client.delete(f"/api/delete/{post_id}")

    async with async_session_maker() as session:
        post = await session.get(Post, post_id)
        assert post is None

async def test_delete_removes_from_es(client):
    post_id = 1
    await client.delete(f"/api/delete/{post_id}")

    await es_client.indices.refresh(index=test_index)

    response = await es_client.search(
        index=test_index,
        query={"ids": {"values": [str(post_id)]}}
    )
    hits = response["hits"]["hits"]
    assert len(hits) == 0

async def test_delete_not_found_in_search(client):
    post_id = 1
    await client.delete(f"/api/delete/{post_id}")
    await es_client.indices.refresh(index=test_index)

    search_response = await client.get(
        "/api/search",
        params={"query": "булл"}
    )
    data = search_response.json()
    ids = [doc["id"] for doc in data]
    assert post_id not in ids

async def test_delete_nonexistent_returns_500(client):
    response = await client.delete("/api/delete/999999999")
    assert response.status_code == 500

    data = response.json()
    assert data["status"] == "error"
    assert "message" in data
