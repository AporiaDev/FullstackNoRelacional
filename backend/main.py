from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from database import connect_to_mongo, close_mongo_connection
from routes import auth, products, orders

app = FastAPI(
    title="E-commerce API",
    description="API RESTful para aplicación de comercio electrónico",
    version="1.0.0"
)

# Configurar CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://localhost:3000"],  # Vite y React por defecto
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Incluir rutas
app.include_router(auth.router)
app.include_router(products.router)
app.include_router(orders.router)

@app.on_event("startup")
async def startup_db_client():
    """Conecta a la base de datos al iniciar la aplicación"""
    await connect_to_mongo()
    print("Conectado a MongoDB")

@app.on_event("shutdown")
async def shutdown_db_client():
    """Cierra la conexión a la base de datos al cerrar la aplicación"""
    await close_mongo_connection()
    print("Desconectado de MongoDB")

@app.get("/")
async def root():
    """Endpoint raíz"""
    return {
        "message": "Bienvenido a la API de E-commerce",
        "version": "1.0.0"
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)

