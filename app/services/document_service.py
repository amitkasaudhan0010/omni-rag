import uuid
import hashlib
from pathlib import PurePosixPath
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.exc import IntegrityError

from app.models.document import Document
from app.models.user import User
from app.models.tenant import Tenant

from app.storage.local_storage import LocalStorage

from app.services.file_validation import (
    validate_file,
    FileValidationError
)


class DuplicateDocumentError(Exception):
    pass


class DocumentService:

    def __init__(self):

        self.storage = LocalStorage()

    async def upload_document(
        self,
        db: AsyncSession,
        tenant_id: uuid.UUID,
        uploaded_by: uuid.UUID,
        filename: str,
        content: bytes
    ):

        # 1. Validate file

        mime_type = validate_file(
            filename,
            content
        )

        # 2. Verify tenant exists

        tenant = await db.get(
            Tenant,
            tenant_id
        )

        if tenant is None:

            raise ValueError("Tenant not found")

        # 3. Verify user belongs to tenant

        user_result = await db.execute(

            select(User).where(

                User.id == uploaded_by,

                User.tenant_id == tenant_id,

                User.is_active.is_(True)

            )

        )

        user = user_result.scalar_one_or_none()

        if user is None:

            raise ValueError(
                "Active user not found in this tenant"
            )

        # 4. Calculate SHA-256 checksum

        checksum = hashlib.sha256(
            content
        ).hexdigest()

        # 5. Check duplicate within tenant

        duplicate_result = await db.execute(

            select(Document).where(

                Document.tenant_id == tenant_id,

                Document.checksum == checksum

            )

        )

        existing_document = (
            duplicate_result.scalar_one_or_none()
        )

        if existing_document:

            raise DuplicateDocumentError(
                "This document already exists"
            )

        # 6. Generate unique storage key and sanitize filename

        document_id = uuid.uuid4()

        safe_filename = PurePosixPath(
            filename.replace("\\", "/")
        ).name

        if not safe_filename or safe_filename in {".", ".."}:

            raise FileValidationError("Invalid filename")

        storage_key = (
            f"{tenant_id}/{document_id}/{safe_filename}"
        )

        # 7. Save actual file

        await self.storage.save_file(
            storage_key,
            content
        )

        try:

            # 8. Create database record

            document = Document(

                id=document_id,

                tenant_id=tenant_id,

                uploaded_by=uploaded_by,

                filename=safe_filename,

                file_type=safe_filename.rsplit(".", 1)[-1].lower(),

                mime_type=mime_type,

                file_size=len(content),

                storage_key=storage_key,

                checksum=checksum,

                status="uploaded",

                metadata_json={}

            )

            db.add(document)

            await db.commit()

            await db.refresh(document)

            return document

        except Exception as error:

            await db.rollback()

            await self.storage.delete_file(
                storage_key
            )

            if isinstance(error, IntegrityError):

                raise DuplicateDocumentError(
                    "Document already exists or database constraint failed"
                ) from error

            raise
