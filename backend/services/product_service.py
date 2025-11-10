from datetime import datetime
from bson import ObjectId
from database import get_database
from models.product import Product, ProductCreate, ProductUpdate

async def get_all_products(limit: int = 100) -> list:
    """Obtiene todos los productos"""
    db = await get_database()
    products = await db["products"].find().to_list(limit)
    for product in products:
        product["id"] = str(product["_id"])
    return products

async def get_product_by_id(product_id: str) -> dict:
    """Obtiene un producto por su ID"""
    db = await get_database()
    product = await db["products"].find_one({"_id": ObjectId(product_id)})
    if product:
        product["id"] = str(product["_id"])
    return product

async def create_product(product_data: ProductCreate) -> dict:
    """Crea un nuevo producto"""
    db = await get_database()
    product_dict = {
        "name": product_data.name,
        "price": product_data.price,
        "quantity": product_data.quantity,
        "description": product_data.description,
        "image": product_data.image,
        "created_at": datetime.utcnow()
    }
    result = await db["products"].insert_one(product_dict)
    product_dict["_id"] = result.inserted_id
    product_dict["id"] = str(product_dict["_id"])
    return product_dict

async def update_product(product_id: str, product_data: ProductUpdate) -> dict:
    """Actualiza un producto"""
    db = await get_database()
    update_dict = {k: v for k, v in product_data.dict().items() if v is not None}
    
    if not update_dict:
        raise ValueError("No hay campos para actualizar")
    
    result = await db["products"].update_one(
        {"_id": ObjectId(product_id)},
        {"$set": update_dict}
    )
    
    if result.matched_count == 0:
        raise ValueError("Producto no encontrado")
    
    return await get_product_by_id(product_id)

async def delete_product(product_id: str) -> bool:
    """Elimina un producto"""
    db = await get_database()
    result = await db["products"].delete_one({"_id": ObjectId(product_id)})
    return result.deleted_count > 0

