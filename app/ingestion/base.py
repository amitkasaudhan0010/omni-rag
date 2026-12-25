from abc import ABC, abstractmethod
from pathlib import Path
from uuid import UUID

from app.ingestion.types import ParsedDocument


class BaseParser(ABC):

    @abstractmethod
    def parse(
        self,
        file_path: Path,
        document_id: UUID,
        tenant_id: UUID
    ) -> ParsedDocument:

        raise NotImplementedError