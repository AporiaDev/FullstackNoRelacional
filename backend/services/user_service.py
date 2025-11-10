from datetime import datetime
from bson import ObjectId
from database import get_database
from models.user import User, UserCreate
from utils.auth import get_password_hash, verify_password

async def create_user(user_data: UserCreate) -> dict:
    """Crea un nuevo usuario"""
    db = await get_database()
    
    # Verificar si el usuario ya existe
    existing_user = await db["users"].find_one({"email": user_data.email})
    if existing_user:
        raise ValueError("El correo electrónico ya está registrado")
    
    # Crear el usuario
    user_dict = {
        "name": user_data.name,
        "email": user_data.email,
        "password": get_password_hash(user_data.password),
        "role": "user",
        "created_at": datetime.utcnow()
    }
    
    result = await db["users"].insert_one(user_dict)
    user_dict["_id"] = result.inserted_id
    user_dict["id"] = str(user_dict["_id"])
    del user_dict["password"]
    return user_dict

async def get_user_by_email(email: str) -> dict:
    """Obtiene un usuario por su correo electrónico"""
    db = await get_database()
    user = await db["users"].find_one({"email": email})
    if user:
        user["id"] = str(user["_id"])
    return user

async def get_user_by_id(user_id: str) -> dict:
    """Obtiene un usuario por su ID"""
    db = await get_database()
    user = await db["users"].find_one({"_id": ObjectId(user_id)})
    if user:
        user["id"] = str(user["_id"])
        del user["password"]
    return user

async def authenticate_user(email: str, password: str) -> dict:
    """Autentica un usuario"""
    user = await get_user_by_email(email)
    if not user:
        return None
    if not verify_password(password, user["password"]):
        return None
    user["id"] = str(user["_id"])
    return user

