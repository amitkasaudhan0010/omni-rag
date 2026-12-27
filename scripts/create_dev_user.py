import asyncio
import uuid

from sqlalchemy import select

from app.db.session import AsyncSessionLocal
from app.models.tenant import Tenant
from app.models.user import User


async def main():

    async with AsyncSessionLocal() as db:

        tenant_id = uuid.uuid4()

        user_id = uuid.uuid4()

        tenant = Tenant(

            id=tenant_id,

            name="Development Organization",

            slug=f"dev-{tenant_id.hex[:12]}"

        )

        user = User(

            id=user_id,

            tenant_id=tenant_id,

            email="developer@omnirag.local",

            hashed_password="DEVELOPMENT_ONLY_NOT_A_PASSWORD_HASH",

            full_name="Development User",

            role="admin",

            is_active=True

        )

        db.add(tenant)

        db.add(user)

        await db.commit()

        print("\nDevelopment records created!")

        print("TENANT ID:", tenant_id)

        print("USER ID:", user_id)


if __name__ == "__main__":

    asyncio.run(main())