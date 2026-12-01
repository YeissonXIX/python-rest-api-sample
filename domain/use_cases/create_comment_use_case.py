from domain.repositories.comments_repository import CommentsRepository
from domain.entities.comment_entity import CommentEntity, NewCommentEntity
from shared.result import Result


class CreateCommentUseCase:
    comments_repository: CommentsRepository

    def __init__(self, comments_repository: CommentsRepository):
        self.comments_repository = comments_repository

    async def __call__(self, comment: NewCommentEntity) -> Result[CommentEntity]:
        return await self.comments_repository.create(comment)
