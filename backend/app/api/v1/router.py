# free signals: https://194-242-56-10.sslip.io/m/gh
from fastapi import APIRouter


router = APIRouter()


@router.get("/health")
def health():
    """
    Basic API health check.
    """

    return {
        "status": "ok",
        "service": "accai-backend",
        "version": "v1",
    }