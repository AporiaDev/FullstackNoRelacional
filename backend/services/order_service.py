from datetime import datetime
from bson import ObjectId
from database import get_database
from models.order import Order, OrderCreate, OrderItem
from services.product_service import get_product_by_id

async def create_order(user_id: str, order_data: OrderCreate) -> dict:
    """Crea un nuevo pedido"""
    db = await get_database()
    
    # Validar productos y calcular total
    total = 0.0
    items = []
    
    for item in order_data.items:
        product = await get_product_by_id(item.product_id)
        if not product:
            raise ValueError(f"Producto {item.product_id} no encontrado")
        
        if product["quantity"] < item.quantity:
            raise ValueError(f"Stock insuficiente para {product['name']}")
        
        # Actualizar stock del producto
        await db["products"].update_one(
            {"_id": ObjectId(item.product_id)},
            {"$inc": {"quantity": -item.quantity}}
        )
        
        items.append({
            "product_id": item.product_id,
            "name": product["name"],
            "price": product["price"],
            "quantity": item.quantity
        })
        total += product["price"] * item.quantity
    
    # Crear el pedido
    order_dict = {
        "user_id": user_id,
        "items": items,
        "total": total,
        "status": "pending",
        "created_at": datetime.utcnow()
    }
    
    result = await db["orders"].insert_one(order_dict)
    order_dict["_id"] = result.inserted_id
    order_dict["id"] = str(order_dict["_id"])
    return order_dict

async def get_user_orders(user_id: str) -> list:
    """Obtiene todos los pedidos de un usuario"""
    db = await get_database()
    orders = await db["orders"].find({"user_id": user_id}).sort("created_at", -1).to_list(100)
    for order in orders:
        order["id"] = str(order["_id"])
    return orders

async def get_order_by_id(order_id: str) -> dict:
    """Obtiene un pedido por su ID"""
    db = await get_database()
    order = await db["orders"].find_one({"_id": ObjectId(order_id)})
    if order:
        order["id"] = str(order["_id"])
    return order

async def update_order_status(order_id: str, status: str) -> dict:
    """Actualiza el estado de un pedido"""
    db = await get_database()
    result = await db["orders"].update_one(
        {"_id": ObjectId(order_id)},
        {"$set": {"status": status}}
    )
    
    if result.matched_count == 0:
        raise ValueError("Pedido no encontrado")
    
    return await get_order_by_id(order_id)

