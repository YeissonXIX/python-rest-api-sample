from application.fast_api.controllers.fastapi_comments_controller import (
    FastapiCommentsController,
)
from domain.entities.comment_entity import NewCommentEntity
from fastapi import APIRouter

router = APIRouter()


def create_comments_router(comments_controller: FastapiCommentsController):

    @router.get("/")
    async def get_all_comments():  # pyright: ignore[reportUnusedFunction]
        return await comments_controller.get_all()

    @router.post("/", status_code=201)
    async def create_comment(  # pyright: ignore[reportUnusedFunction]
        comment: NewCommentEntity,
    ):
        return await comments_controller.create(comment)

    return router
