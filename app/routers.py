from fastapi import APIRouter
from app.schemas import (
    CustomerCreate,
    MenuItemCreate,
    OrderCreate,
    DeliveryUpdate,
    OrderStatusCreate,
)
from app.services import (
    create_customer,
    get_customers,
    create_menu_item,
    get_menu_items,
    create_order,
    get_orders,
    set_delivery_status,
    get_delivery_status,
    create_order_status,
    get_order_status,
)
from app.core.response import success

router = APIRouter()


# -------- Customers --------
@router.post("/customers")
def create_customer_route(data: CustomerCreate):
    return success(create_customer(data))


@router.get("/customers")
def get_customers_route():
    return success(get_customers())


# -------- Menu --------
@router.post("/menu")
def create_menu_route(data: MenuItemCreate):
    return success(create_menu_item(data))


@router.get("/menu")
def get_menu_route():
    return success(get_menu_items())


# -------- Orders --------
@router.post("/orders")
def create_order_route(data: OrderCreate):
    return success(create_order(data))


@router.get("/orders")
def get_orders_route():
    return success(get_orders())


# -------- Delivery Status (Redis) --------
@router.post("/orders/{order_id}/delivery")
def set_delivery(order_id: str, data: DeliveryUpdate):
    return success(set_delivery_status(order_id, data.status))


@router.get("/orders/{order_id}/delivery")
def get_delivery(order_id: str):
    return success(get_delivery_status(order_id))


# -------- Order Status (Neo4j) --------
@router.post("/order-status")
def create_status(data: OrderStatusCreate):
    return success(create_order_status(data))


@router.get("/orders/{order_id}/status")
def get_status(order_id: str):
    return success(get_order_status(order_id))