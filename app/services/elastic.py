from elasticsearch import AsyncElasticsearch, helpers
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.post import Post
from app.services.crud import get_all_posts
from app.config import ES_CONN

client = AsyncElasticsearch(ES_CONN)

async def init_index(session: AsyncSession):
    mappings = {
        "properties": {
            "text": {
                "type": "text"
            }
        }
    }

    index_exists = await client.indices.exists(index="posts")
    if not index_exists:
        await client.indices.create(index="posts", mappings=mappings)

    posts = await get_all_posts(session)

    await helpers.async_bulk(client, fill_index(posts))

async def fill_index(posts: list[Post]):
    for post in posts:
        yield {
            "_index": "posts",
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
