import uuid

from fastapi import (
    APIRouter,
    UploadFile,
    File,
    Form,
    Depends,
    HTTPException,
    status
)

from sqlalchemy.ext.asyncio import AsyncSession

from app.db.session import get_db

from app.schemas.document import DocumentResponse

from app.services.document_service import (
    DocumentService,
    DuplicateDocumentError
)

from app.services.file_validation import (
    FileValidationError
)


router = APIRouter(
    prefix="/documents",
    tags=["Documents"]
)


document_service = DocumentService()


@router.post(
    "/upload",
    response_model=DocumentResponse,
    status_code=status.HTTP_201_CREATED
)
async def upload_document(

    file: UploadFile = File(...),

    tenant_id: uuid.UUID = Form(...),

    uploaded_by: uuid.UUID = Form(...),

    db: AsyncSession = Depends(get_db)

):

    try:

        # Read at most 50 MB + 1 byte

        content = await file.read(
            50 * 1024 * 1024 + 1
        )

        document = await document_service.upload_document(

            db=db,

            tenant_id=tenant_id,

            uploaded_by=uploaded_by,

            filename=file.filename or "",

            content=content

        )

        return document

    except FileValidationError as error:

        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

    except DuplicateDocumentError as error:

        raise HTTPException(
            status_code=409,
            detail=str(error)
        )

    except ValueError as error:

        raise HTTPException(
            status_code=404,
            detail=str(error)
        )

    finally:

        await file.close()