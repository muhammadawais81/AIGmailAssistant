from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from datetime import datetime, timezone, timedelta
import traceback
from ..auth.schemas import GoogleAuthRequest, AuthResponse, UserResponse, HealthResponse
from ..database.base import get_db
from ..models.user import User
from ..services.google_oauth import exchange_code_for_tokens, get_user_info
from ..utils.security import create_access_token, encrypt_data, decrypt_data
from ..auth.dependencies import get_current_user


router = APIRouter(prefix="/api/auth", tags=["auth"])


@router.get("/health", response_model=HealthResponse)
async def health_check():
    return HealthResponse(status="ok")


@router.post("/google", response_model=AuthResponse)
async def google_auth(request: GoogleAuthRequest, db: Session = Depends(get_db)):
    try:
        print("1. Exchanging code for tokens...")
        tokens = exchange_code_for_tokens(request.code)
        print("Tokens received:", tokens.keys())
        
        print("2. Getting user info...")
        user_info = get_user_info(tokens["access_token"])
        print("User info received:", user_info)
        
        existing_user = db.query(User).filter(User.google_id == user_info["id"]).first()
        
        token_expiry = datetime.now(timezone.utc) + timedelta(seconds=tokens["expires_in"])
        
        print("3. Encrypting tokens...")
        encrypted_access_token = encrypt_data(tokens["access_token"])
        encrypted_refresh_token = encrypt_data(tokens.get("refresh_token", ""))
        
        if existing_user:
            existing_user.access_token = encrypted_access_token
            existing_user.refresh_token = encrypted_refresh_token
            existing_user.token_expiry = token_expiry
            existing_user.full_name = user_info.get("name", existing_user.full_name)
            existing_user.avatar_url = user_info.get("picture", existing_user.avatar_url)
            db.commit()
            db.refresh(existing_user)
            user = existing_user
        else:
            new_user = User(
                google_id=user_info["id"],
                email=user_info["email"],
                full_name=user_info["name"],
                avatar_url=user_info.get("picture"),
                access_token=encrypted_access_token,
                refresh_token=encrypted_refresh_token,
                token_expiry=token_expiry
            )
            db.add(new_user)
            db.commit()
            db.refresh(new_user)
            user = new_user
        
        print("4. Creating JWT token...")
        jwt_token = create_access_token(data={"sub": str(user.id)})
        
        print("5. Authentication successful!")
        return AuthResponse(
            success=True,
            token=jwt_token,
            user=UserResponse(
                id=user.id,
                email=user.email,
                name=user.full_name
            )
        )
    except Exception as e:
        print("Error occurred:")
        print(traceback.format_exc())
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Authentication failed: {str(e)}"
        )


@router.get("/me", response_model=UserResponse)
async def get_me(current_user: User = Depends(get_current_user)):
    return UserResponse(
        id=current_user.id,
        email=current_user.email,
        name=current_user.full_name
    )


@router.post("/logout")
async def logout():
    return {"success": True, "message": "Logged out successfully"}
