from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from .api.auth import router as auth_router
from .api.debug import router as debug_router
from .api.gmail import router as gmail_router
from .api.ai import router as ai_router
from .config import get_settings
from .services.gmail_service import GmailPermissionError


settings = get_settings()

app = FastAPI(title="AI Gmail Assistant Backend")


app.add_middleware(
    CORSMiddleware,
    allow_origins=[settings.FRONTEND_URL, settings.GOOGLE_REDIRECT_URI],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


app.include_router(auth_router)
app.include_router(debug_router)
app.include_router(gmail_router)
app.include_router(ai_router)


@app.exception_handler(GmailPermissionError)
async def gmail_permission_exception_handler(request: Request, exc: GmailPermissionError):
    return JSONResponse(
        status_code=403,
        content={"detail": str(exc)},
    )


@app.get("/")
async def root():
    return {"message": "Welcome to AI Gmail Assistant Backend!"}
