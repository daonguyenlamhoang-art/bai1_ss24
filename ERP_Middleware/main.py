from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

permissions = {
    "/api/v1/salary/modify": ["ADMIN", "HR"],
    "/api/v1/system/settings": ["ADMIN"],
    "/api/v1/profile": ["ADMIN", "HR", "STAFF"]
}

@app.middleware("http")
async def check_permission(request: Request, call_next):
    path = request.url.path

    if path in permissions:
        role = request.headers.get("X-User-Role")
        if role is None:
            return JSONResponse(
                status_code=403,
                content={"error": "Permission Denied"}
            )
        role = role.upper()
        if role not in permissions[path]:
            return JSONResponse(
                status_code=403,
                content={"error": "Permission Denied"}
            )
    response = await call_next(request)
    return response
app.add_middleware(
    CORSMiddleware,
    allow_origins=["https://internal.megamart.com"],
    allow_methods=["GET","POST"],
    allow_headers=["Content-Type","X-User-Role"]
)
@app.get("/api/v1/salary/modify")
def modify_salary():
    return {
        "message": "Salary modification page",
        "status": "success"
    }

@app.get("/api/v1/system/settings")
def system_settings():
    return {
        "message": "System settings",
        "status": "success"
    }


@app.get("/api/v1/profile")
def profile():
    return {
        "message": "User profile",
        "status": "success"
    }
@app.get("/")
def home():
    return {
        "message": "MegaMart ERP API is running"
    }