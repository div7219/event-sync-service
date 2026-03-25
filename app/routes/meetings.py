from fastapi import APIRouter
from app.services.reconcile import reconcile_events

router = APIRouter()

# getting function of actual implementation
@router.get("/")
def get_meetings():
    return reconcile_events()
