from fastapi import APIRouter

router = APIRouter()

@router.post("/login")
async def login():
    return {"message": "Login endpoint - coming soon"}

@router.post("/register")
async def register():
    return {"message": "Register endpoint - coming soon"}

@router.post("/refresh")
async def refresh_token():
    return {"message": "Refresh token endpoint - coming soon"}

@router.post("/logout")
async def logout():
    return {"message": "Logout endpoint - coming soon"}
