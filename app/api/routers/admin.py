from fastapi import APIRouter

router = APIRouter(
    prefix="/internal/admin",
    tags=["internal"],
)


@router.get("/health")
async def get_admin_health() -> dict[str, str]:
    return {"status": "ok"}
