from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List, Optional
from ..database import get_db
from ..schemas.order import OrderCreate, OrderUpdate, OrderResponse, OrderListResponse
from ..services.order_service import OrderService

router = APIRouter(prefix="/api/orders", tags=["订单"])

@router.get("/", response_model=OrderListResponse)
async def get_orders(
    page: int = Query(1, ge=1, description="页码"),
    page_size: int = Query(20, ge=1, le=100, description="每页数量"),
    status: Optional[str] = Query(None, description="订单状态"),
    db: Session = Depends(get_db)
):
    """获取订单列表"""
    orders, total = OrderService.get_orders(
        db, page=page, page_size=page_size, status=status
    )
    return OrderListResponse(
        items=[OrderResponse.from_orm(order) for order in orders],
        total=total,
        page=page,
        page_size=page_size
    )

@router.get("/statistics")
async def get_order_statistics(db: Session = Depends(get_db)):
    """获取订单统计"""
    return OrderService.get_order_statistics(db)

@router.get("/{order_id}", response_model=OrderResponse)
async def get_order(order_id: int, db: Session = Depends(get_db)):
    """根据ID获取订单"""
    order = OrderService.get_order_by_id(db, order_id)
    if not order:
        raise HTTPException(status_code=404, detail="订单不存在")
    return OrderResponse.from_orm(order)

@router.get("/no/{order_no}", response_model=OrderResponse)
async def get_order_by_no(order_no: str, db: Session = Depends(get_db)):
    """根据订单号获取订单"""
    order = OrderService.get_order_by_no(db, order_no)
    if not order:
        raise HTTPException(status_code=404, detail="订单不存在")
    return OrderResponse.from_orm(order)

@router.post("/", response_model=OrderResponse)
async def create_order(order_data: OrderCreate, db: Session = Depends(get_db)):
    """创建订单"""
    if not order_data.items:
        raise HTTPException(status_code=400, detail="订单详情不能为空")
    order = OrderService.create_order(db, order_data)
    return OrderResponse.from_orm(order)

@router.put("/{order_id}", response_model=OrderResponse)
async def update_order(
    order_id: int,
    order_data: OrderUpdate,
    db: Session = Depends(get_db)
):
    """更新订单"""
    order = OrderService.update_order(db, order_id, order_data)
    if not order:
        raise HTTPException(status_code=404, detail="订单不存在")
    return OrderResponse.from_orm(order)

@router.put("/{order_id}/status", response_model=OrderResponse)
async def update_order_status(
    order_id: int,
    status: str = Query(..., description="新状态"),
    db: Session = Depends(get_db)
):
    """更新订单状态"""
    valid_statuses = ["pending", "confirmed", "preparing", "completed"]
    if status not in valid_statuses:
        raise HTTPException(status_code=400, detail=f"无效的状态，有效状态：{valid_statuses}")

    order = OrderService.update_order_status(db, order_id, status)
    if not order:
        raise HTTPException(status_code=404, detail="订单不存在")
    return OrderResponse.from_orm(order)

@router.delete("/{order_id}")
async def delete_order(order_id: int, db: Session = Depends(get_db)):
    """删除订单"""
    success = OrderService.delete_order(db, order_id)
    if not success:
        raise HTTPException(status_code=404, detail="订单不存在")
    return {"message": "删除成功"}
