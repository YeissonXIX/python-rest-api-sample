from datetime import datetime, timezone
from typing import override, cast
from bson.errors import InvalidId
from bson.objectid import ObjectId
from domain.repositories.comments_repository import CommentsRepository
from infraestructure.motor.motor_client import MotorClient
from shared.result import (
    Result,
    UnknownErrorResult,
    SuccessResult,
    CreatedResult,
    InvalidDataResult,
)
from domain.entities.comment_entity import CommentEntity, NewCommentEntity
from motor.motor_asyncio import AsyncIOMotorCollection, AsyncIOMotorCursor
from shared.encoder import serialize_mongo_documents
from shared.types import Document, MongoDocuments


class MongoCommentsRepository(CommentsRepository):

    collection: AsyncIOMotorCollection[Document]

    def __init__(self, client: MotorClient) -> None:
        self.collection = client.get_database()["comments"]

    @override
    async def get_all(self) -> Result[list[CommentEntity]]:
        try:
            cursor: AsyncIOMotorCursor[Document] = self.collection.find({})
            doc_comments: list[Document] = await cursor.to_list(length=10)
            raw_comments: MongoDocuments = serialize_mongo_documents(doc_comments)

            return SuccessResult(
                message="Comments retrieved successfully",
                data=[
                    CommentEntity(**comment)
                    for comment in cast(list[Document], raw_comments)
                ],
            )
        except Exception as e:
            return UnknownErrorResult(message=str(e))

    @override
    async def create(self, comment: NewCommentEntity) -> Result[CommentEntity]:
        try:
            document: Document = {
                **comment.model_dump(),
                "movie_id": ObjectId(comment.movie_id),
                "date": datetime.now(timezone.utc),
            }
            inserted = await self.collection.insert_one(document)
            raw_comment = cast(
                Document, serialize_mongo_documents({**document, "_id": inserted.inserted_id})
            )
            return CreatedResult(
                message="Comment created successfully",
                data=CommentEntity(**raw_comment),
            )
        except InvalidId:
            return InvalidDataResult(message="movie_id is not a valid id")
        except Exception as e:
            return UnknownErrorResult(message=str(e))
