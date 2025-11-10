from motor.motor_asyncio import AsyncIOMotorClient
from typing import Optional

class Database:
    client: Optional[AsyncIOMotorClient] = None

database = Database()

async def connect_to_mongo():
    """Conecta a la base de datos MongoDB"""
    database.client = AsyncIOMotorClient("mongodb://localhost:27017")
    db = database.client["ecommerce_db"]
    return db

async def close_mongo_connection():
    """Cierra la conexión a MongoDB"""
    if database.client:
        database.client.close()

# Instancia global de la base de datos
async def get_database():
    """Obtiene la instancia de la base de datos"""
    if database.client is None:
        await connect_to_mongo()
    return database.client["ecommerce_db"]

