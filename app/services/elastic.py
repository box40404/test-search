from elasticsearch import AsyncElasticsearch, helpers
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.post import Post
from app.services.crud import get_all_posts
from app.config import ES_CONN, ES_INDEX

client = AsyncElasticsearch(ES_CONN)

async def init_index(session: AsyncSession):
    index = ES_INDEX
    mappings = {
        "properties": {
            "text": {
                "type": "text"
            }
        }
    }

    index_exists = await client.indices.exists(index=index)
    if not index_exists:
        await client.indices.create(index=index, mappings=mappings)

    posts = await get_all_posts(session)

    await helpers.async_bulk(client, fill_index(index, posts))

async def fill_index(index: str, posts: list[Post]):
    for post in posts:
        yield {
            "_index": index,
            "_id": post.id,
            "_source": {
                "text": post.text
            }         
        }

async def es_get_docs_id(index: str, query: str) -> list[int]:
    ids = []

    res = await client.search(index=index, size=20, query={
        "match": {
            "text": query
        }
    })

    for hit in res['hits']['hits']:
        ids.append(int(hit['_id']))

    return ids

async def es_delete_doc(index:str, id: int):
    await client.delete(index=index, id=id)
