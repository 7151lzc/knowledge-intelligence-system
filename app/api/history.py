from fastapi import APIRouter

from app.history import (
    get_all_sessions,
    get_history
)

router = APIRouter()


@router.get("/sessions")
def sessions():

    return get_all_sessions()


@router.get("/history")
def history(session_id: str):

    return get_history(session_id)