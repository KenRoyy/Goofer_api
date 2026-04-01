from pydantic import BaseModel
from typing import Optional

# Lo que recibimos de React para crear/editar
class ProductBase(BaseModel):
    nombre: str
    categoria: str
    precio: float
    stock: int

class ProductCreate(ProductBase):
    pass

# Lo que enviamos de vuelta a React (incluye el ID)
class Product(ProductBase):
    id: int

    class Config:
        from_attributes = True