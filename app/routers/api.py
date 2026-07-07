from fastapi import APIRouter, Response
from fastapi.responses import JSONResponse
from sqlalchemy.exc import SQLAlchemyError
from elasticsearch import ApiError as ESError

from app.db.session import SessionDep
from app.schemas.response import PostPublic, Message
from app.services.elastic import es_get_docs_id, es_delete_doc
from app.services.crud import get_posts, delete_post
from app.config import ES_INDEX

router = APIRouter()

@router.get('/api/search', response_model=list[PostPublic])
async def search(session: SessionDep, query: str):
    docs_id = await es_get_docs_id(ES_INDEX, query)

    posts = await get_posts(session, docs_id)

    return posts

@router.delete('/api/delete/{id}',
               response_model=Message,
               responses={500: {"model": Message}})
async def delete(session: SessionDep, id: int):
    try:
        await delete_post(session, id)
        await es_delete_doc(ES_INDEX, id)
    except SQLAlchemyError as e:
        return JSONResponse(
            status_code=500,
            content={"status": "error", "message": str(e)})
    except ESError as e:
        print(e.error)

    return {"status": "ok"}
