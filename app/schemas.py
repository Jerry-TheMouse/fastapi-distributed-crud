from pydantic import BaseModel
from typing import List, Optional


# -------- Customers (Postgres) --------
class CustomerCreate(BaseModel):
    name: str
    email: str


class Customer(BaseModel):
    id: str
    name: str
    email: str


# -------- Menu (TiDB) --------
class MenuItemCreate(BaseModel):
    name: str
    price: float
    available: bool = True


class MenuItem(BaseModel):
    id: str
    name: str
    price: float
    available: bool


# -------- Orders (MongoDB) --------
class OrderCreate(BaseModel):
    customer_id: str
    items: List[str]
    total_price: float


class OrderCreate(BaseModel):
    customer_id: str
    items: List[str]
    total_price: float


# -------- Delivery Status (Redis) --------
class DeliveryUpdate(BaseModel):
    status: str  # preparing / on_the_way / delivered


# -------- Order Status Graph (Neo4j) --------
class OrderStatusCreate(BaseModel):
    order_id: str
    status: str  # pending, preparing, delivered