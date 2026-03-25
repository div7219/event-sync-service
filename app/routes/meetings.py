from fastapi import APIRouter
from app.services.reconcile import reconcile_events

router = APIRouter()

# routing to function implementation
@router.get("/")
def get_meetings():
    return reconcile_events()
