from abc import ABC, abstractmethod
from typing import Optional
from app.models.prompts_model import Prompts, PromptsInsert, PromptsUpdate


class PromptsRepository(ABC):
    @abstractmethod
    async def get_by_id(self, id: int) -> Optional[Prompts]:
        pass

    @abstractmethod
    async def insert(self, prompts: PromptsInsert) -> Optional[Prompts]:
        pass

    @abstractmethod
    async def update(self, id: int, prompts: PromptsUpdate) -> Optional[Prompts]:
        pass

    @abstractmethod
    async def delete(self, id: int) -> bool:
        pass
