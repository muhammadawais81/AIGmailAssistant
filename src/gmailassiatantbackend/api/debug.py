from fastapi import APIRouter, Depends
from ..auth.dependencies import get_current_user
from ..config import get_settings

router = APIRouter(
    prefix="/api/debug",
    tags=["debug"],
    dependencies=[Depends(get_current_user)],
)

@router.get("/settings")
async def get_debug_settings():
    settings = get_settings()
    return {
        "GOOGLE_CLIENT_ID": settings.GOOGLE_CLIENT_ID,
        "GOOGLE_REDIRECT_URI": settings.GOOGLE_REDIRECT_URI,
        "FRONTEND_URL": settings.FRONTEND_URL
    }
