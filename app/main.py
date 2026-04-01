from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .routers import products
from . import models, database

models.Base.metadata.create_all(bind=database.engine)

app = FastAPI()

# Configuración de CORS para permitir que React se conecte
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"], # La URL de tu React
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(products.router)

# Ruta de prueba para saber si el servidor está vivo
@app.get("/")
def home():
    return {"mensaje": "¡Servidor de Inventario corriendo al 100%!"}