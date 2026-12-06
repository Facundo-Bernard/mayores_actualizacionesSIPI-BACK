"""Consulta administrativa del catálogo de Shooter Turn."""

from fastapi import APIRouter, Depends

from app.core.database import get_database
from app.core.dependencies import get_current_admin
from app.features.shooter_turn.actions import COLLECTION

router = APIRouter(prefix="/api/shooter-turn/admin", tags=["Shooter Turn - Administración"])


@router.get("/acciones", dependencies=[Depends(get_current_admin)])
async def listar_acciones():
    return await get_database()[COLLECTION].find().sort("_id", 1).to_list(length=None)
