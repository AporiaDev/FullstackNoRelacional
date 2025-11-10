from fastapi import APIRouter, HTTPException, status, Depends, Query
from models.product import ProductCreate, ProductUpdate
from services.product_service import (
    get_all_products,
    get_product_by_id,
    create_product,
    update_product,
    delete_product
)
from utils.auth import get_current_active_user

router = APIRouter(prefix="/products", tags=["products"])

@router.get("/")
async def get_products(limit: int = Query(100, ge=1, le=1000)):
    """Obtiene todos los productos"""
    products = await get_all_products(limit)
    return products

@router.get("/{product_id}")
async def get_product(product_id: str):
    """Obtiene un producto por su ID"""
    product = await get_product_by_id(product_id)
    if not product:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Producto no encontrado"
        )
    return product

@router.post("/")
async def create_new_product(
    product_data: ProductCreate,
    current_user: dict = Depends(get_current_active_user)
):
    """Crea un nuevo producto (requiere autenticación)"""
    try:
        product = await create_product(product_data)
        return product
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )

@router.put("/{product_id}")
async def update_existing_product(
    product_id: str,
    product_data: ProductUpdate,
    current_user: dict = Depends(get_current_active_user)
):
    """Actualiza un producto (requiere autenticación)"""
    try:
        product = await update_product(product_id, product_data)
        return product
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(e)
        )

@router.delete("/{product_id}")
async def delete_existing_product(
    product_id: str,
    current_user: dict = Depends(get_current_active_user)
):
    """Elimina un producto (requiere autenticación)"""
    deleted = await delete_product(product_id)
    if not deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Producto no encontrado"
        )
    return {"message": "Producto eliminado exitosamente"}

