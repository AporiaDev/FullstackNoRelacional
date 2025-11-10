# E-commerce Fullstack - MongoDB, FastAPI y React

Aplicación web fullstack moderna para comercio electrónico desarrollada con MongoDB, FastAPI (Python) y React.js con Vite.

## 🚀 Características

- **Autenticación de usuarios**: Registro e inicio de sesión con JWT
- **Gestión de productos**: Visualización, creación, actualización y eliminación
- **Carrito de compras**: Agregar, modificar y eliminar productos
- **Sistema de pedidos**: Realización y seguimiento de pedidos
- **Interfaz moderna**: Diseño responsive y fácil de usar

## 📋 Requisitos Previos

- Python 3.8+
- Node.js 16+
- MongoDB (local o remoto)

## 🛠️ Instalación

### Backend

1. Navega a la carpeta del backend:
```bash
cd backend
```

2. Crea un entorno virtual (recomendado):
```bash
python -m venv venv
```

3. Activa el entorno virtual:
- Windows:
```bash
venv\Scripts\activate
```
- Linux/Mac:
```bash
source venv/bin/activate
```

4. Instala las dependencias:
```bash
pip install -r requirements.txt
```

5. Asegúrate de que MongoDB esté corriendo en `localhost:27017`

6. Inicia el servidor:
```bash
python run.py
```
O alternativamente:
```bash
python main.py
```

El backend estará disponible en `http://localhost:8000`
- Documentación interactiva: `http://localhost:8000/docs`
- Documentación alternativa: `http://localhost:8000/redoc`

### Frontend

1. Navega a la carpeta del frontend:
```bash
cd frontend
```

2. Instala las dependencias:
```bash
npm install
```

3. Inicia el servidor de desarrollo:
```bash
npm run dev
```

El frontend estará disponible en `http://localhost:5173`

## 📁 Estructura del Proyecto

```
FullstackNoRelacional/
├── backend/
│   ├── models/          # Modelos de datos (User, Product, Order)
│   ├── routes/          # Endpoints de la API
│   ├── services/        # Lógica de negocio
│   ├── utils/           # Utilidades (autenticación, etc.)
│   ├── database.py      # Configuración de MongoDB
│   ├── main.py          # Aplicación principal FastAPI
│   └── requirements.txt # Dependencias de Python
│
└── frontend/
    ├── src/
    │   ├── api/         # Cliente API y funciones de conexión
    │   ├── components/   # Componentes reutilizables
    │   ├── context/     # Contextos de React (Auth, Cart)
    │   ├── pages/       # Páginas principales
    │   ├── styles/      # Estilos CSS
    │   ├── App.jsx      # Componente principal
    │   └── main.jsx     # Punto de entrada
    ├── package.json     # Dependencias de Node.js
    └── vite.config.js   # Configuración de Vite
```

## 🔌 Endpoints de la API

### Autenticación
- `POST /auth/register` - Registro de usuario
- `POST /auth/login` - Inicio de sesión
- `GET /auth/me` - Información del usuario actual

### Productos
- `GET /products` - Listar todos los productos
- `GET /products/{id}` - Obtener un producto
- `POST /products` - Crear producto (requiere autenticación)
- `PUT /products/{id}` - Actualizar producto (requiere autenticación)
- `DELETE /products/{id}` - Eliminar producto (requiere autenticación)

### Pedidos
- `POST /orders` - Crear un pedido (requiere autenticación)
- `GET /orders` - Obtener pedidos del usuario (requiere autenticación)
- `GET /orders/{id}` - Obtener un pedido (requiere autenticación)
- `PATCH /orders/{id}/status` - Actualizar estado del pedido

## 🗄️ Base de Datos

La aplicación utiliza MongoDB con las siguientes colecciones:

- **users**: Información de usuarios (nombre, email, contraseña encriptada, rol)
- **products**: Catálogo de productos (nombre, precio, cantidad, descripción, imagen)
- **orders**: Pedidos realizados (usuario, items, total, estado, fecha)

## 🔐 Seguridad

- Contraseñas encriptadas con bcrypt
- Autenticación mediante JWT (JSON Web Tokens)
- Rutas protegidas que requieren autenticación
- Validación de datos con Pydantic

## 📝 Notas

- Asegúrate de cambiar la `SECRET_KEY` en producción (`backend/utils/auth.py`)
- El backend incluye CORS configurado para permitir conexiones desde el frontend
- Los tokens JWT expiran después de 30 minutos

## 🎯 Próximos Pasos

- Implementar roles de administrador
- Agregar imágenes de productos
- Sistema de búsqueda y filtros
- Historial de pedidos en el frontend
- Panel de administración

