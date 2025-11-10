from fastapi import APIRouter, HTTPException, status, Depends
from pydantic import BaseModel
from models.order import OrderCreate
from services.order_service import (
    create_order,
    get_user_orders,
    get_order_by_id,
    update_order_status
)
from utils.auth import get_current_active_user

class OrderStatusUpdate(BaseModel):
    status: str

router = APIRouter(prefix="/orders", tags=["orders"])

@router.post("/")
async def create_new_order(
    order_data: OrderCreate,
    current_user: dict = Depends(get_current_active_user)
):
    """Crea un nuevo pedido"""
    try:
        order = await create_order(current_user["id"], order_data)
        return order
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )

@router.get("/")
async def get_my_orders(current_user: dict = Depends(get_current_active_user)):
    """Obtiene todos los pedidos del usuario actual"""
    orders = await get_user_orders(current_user["id"])
    return orders

@router.get("/{order_id}")
async def get_order(order_id: str, current_user: dict = Depends(get_current_active_user)):
    """Obtiene un pedido por su ID"""
    order = await get_order_by_id(order_id)
    if not order:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Pedido no encontrado"
        )
    
    # Verificar que el pedido pertenece al usuario
    if order["user_id"] != current_user["id"]:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="No tienes permiso para ver este pedido"
        )
    
    return order

@router.patch("/{order_id}/status")
async def update_status(
    order_id: str,
    status_update: OrderStatusUpdate,
    current_user: dict = Depends(get_current_active_user)
):
    """Actualiza el estado de un pedido"""
    valid_statuses = ["pending", "completed", "cancelled"]
    if status_update.status not in valid_statuses:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Estado inválido. Debe ser uno de: {', '.join(valid_statuses)}"
        )
    
    try:
        order = await update_order_status(order_id, status_update.status)
        return order
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(e)
        )

