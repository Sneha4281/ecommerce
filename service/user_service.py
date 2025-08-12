# from fastapi import APIRouter
# from models.model import UserBaseModel
# from typing import List, Optional
# from handlers.handel import User_Info
#
#
# import os
#
# router = APIRouter()
#
#
# @router.get("/user")
# def search_users(data:UserBaseModel):
#     try:
#         return User_Info.search_user(data)
#     except Exception as e:
#         print(e)
#
from fastapi import APIRouter, Query, HTTPException
from handlers.handel import User_Info,order_info

router = APIRouter()
user_info = User_Info()

@router.get("/user")
def search_users(id: int = Query(..., description="User ID to search")):
    try:
        user = user_info.search_user(id)
        if not user:
            raise HTTPException(status_code=404, detail="User not found")
        return user
    except Exception as e:
        print(f"Error in search_users endpoint: {e}")
        raise HTTPException(status_code=500, detail="Internal server error")

@router.get("/user_id/orders")
def search_users(user_id: int = Query(..., description="User ID to search")):
    try:
        user = user_info.search_user_order(user_id)
        if not user:
            raise HTTPException(status_code=404, detail="User not found")
        return user
    except Exception as e:
        print(f"Error in search_users endpoint: {e}")
        raise HTTPException(status_code=500, detail="Internal server error")








@router.get("/users/{user_id}/orders")
def get_orders_for_user(user_id: int):
    try:
        orders = order_info.get_orders_for_user(user_id)
        if not orders:
            raise HTTPException(status_code=404, detail="No orders found for this user")
        return orders
    except Exception as e:
        print(f"Error in get_orders_for_user endpoint: {e}")
        raise HTTPException(status_code=500, detail="Internal server error")


@router.get("/orders/{order_id}/items")
def get_items_for_order(order_id: int):
    try:
        items = order_info.get_items_for_order(order_id)
        if not items:
            raise HTTPException(status_code=404, detail="No items found for this order")
        return items
    except Exception as e:
        print(f"Error in get_items_for_order endpoint: {e}")
        raise HTTPException(status_code=500, detail="Internal server error")