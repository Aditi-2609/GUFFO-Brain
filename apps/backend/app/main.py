
from fastapi import FastAPI

from app.api.v1.routes.conversations import router as conversations_router
from app.api.v1.routes.customers import router as customers_router
from app.api.v1.routes.health import router as health_router
from app.api.v1.routes.messages import router as messages_router
from app.core.config import settings

app = FastAPI(
    title=settings.APP_NAME,
    description="Enterprise AI Operations Platform",
    version="0.1.0",
    debug=settings.DEBUG,
)

app.include_router(health_router, prefix=settings.API_V1_PREFIX, tags=["Health"])
app.include_router(customers_router, prefix=settings.API_V1_PREFIX, tags=["Customers"])
app.include_router(conversations_router, prefix=settings.API_V1_PREFIX, tags=["Conversations"])
app.include_router(
    messages_router,
    prefix=settings.API_V1_PREFIX,
    tags=["Messages"],
)
