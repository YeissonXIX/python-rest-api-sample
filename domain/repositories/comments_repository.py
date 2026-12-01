from abc import ABC, abstractmethod
from shared.result import Result
from domain.entities.comment_entity import CommentEntity, NewCommentEntity


class CommentsRepository(ABC):

    @abstractmethod
    async def get_all(self) -> Result[list[CommentEntity]]:
        pass

    @abstractmethod
    async def create(self, comment: NewCommentEntity) -> Result[CommentEntity]:
        pass
