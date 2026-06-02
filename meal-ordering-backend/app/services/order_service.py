from sqlalchemy.orm import Session
from typing import List, Optional
from datetime import datetime
import uuid
from ..models.order import Order, OrderItem
from ..schemas.order import OrderCreate, OrderUpdate

class OrderService:
    """订单服务"""

    @staticmethod
    def generate_order_no() -> str:
        """生成订单号"""
        timestamp = datetime.now().strftime("%Y%m%d%H%M%S")
        random_str = uuid.uuid4().hex[:6].upper()
        return f"ORD{timestamp}{random_str}"

    @staticmethod
    def create_order(db: Session, order_data: OrderCreate) -> Order:
        """创建订单"""
        # 创建订单
        order = Order(
            order_no=OrderService.generate_order_no(),
            total_amount=order_data.total_amount,
            people_count=order_data.people_count,
            dining_time=order_data.dining_time,
            remark=order_data.remark,
            contact_name=order_data.contact_name,
            contact_phone=order_data.contact_phone,
            status="pending"
        )
        db.add(order)
        db.flush()  # 获取订单ID

        # 创建订单详情
        for item_data in order_data.items:
            order_item = OrderItem(
                order_id=order.id,
                menu_id=item_data.menu_id,
                quantity=item_data.quantity,
                price=item_data.price,
                subtotal=item_data.subtotal,
                remark=item_data.remark
            )
            db.add(order_item)

        db.commit()
        db.refresh(order)
        return order

    @staticmethod
    def get_orders(
        db: Session,
        page: int = 1,
        page_size: int = 20,
        status: Optional[str] = None
    ) -> tuple[List[Order], int]:
        """获取订单列表"""
        query = db.query(Order)

        if status:
            query = query.filter(Order.status == status)

        total = query.count()
        orders = query.order_by(Order.created_at.desc()).offset((page - 1) * page_size).limit(page_size).all()

        return orders, total

    @staticmethod
    def get_order_by_id(db: Session, order_id: int) -> Optional[Order]:
        """根据ID获取订单"""
        return db.query(Order).filter(Order.id == order_id).first()

    @staticmethod
    def get_order_by_no(db: Session, order_no: str) -> Optional[Order]:
        """根据订单号获取订单"""
        return db.query(Order).filter(Order.order_no == order_no).first()

    @staticmethod
    def update_order(db: Session, order_id: int, order_data: OrderUpdate) -> Optional[Order]:
        """更新订单"""
        order = db.query(Order).filter(Order.id == order_id).first()
        if not order:
            return None

        update_data = order_data.model_dump(exclude_unset=True)
        for field, value in update_data.items():
            setattr(order, field, value)

        db.commit()
        db.refresh(order)
        return order

    @staticmethod
    def update_order_status(db: Session, order_id: int, status: str) -> Optional[Order]:
        """更新订单状态"""
        order = db.query(Order).filter(Order.id == order_id).first()
        if not order:
            return None

        order.status = status
        db.commit()
        db.refresh(order)
        return order

    @staticmethod
    def delete_order(db: Session, order_id: int) -> bool:
        """删除订单"""
        order = db.query(Order).filter(Order.id == order_id).first()
        if not order:
            return False

        db.delete(order)
        db.commit()
        return True

    @staticmethod
    def get_order_statistics(db: Session) -> dict:
        """获取订单统计"""
        total_orders = db.query(Order).count()
        pending_orders = db.query(Order).filter(Order.status == "pending").count()
        confirmed_orders = db.query(Order).filter(Order.status == "confirmed").count()
        preparing_orders = db.query(Order).filter(Order.status == "preparing").count()
        completed_orders = db.query(Order).filter(Order.status == "completed").count()

        total_amount = db.query(Order).with_entities(
            db.func.sum(Order.total_amount)
        ).scalar() or 0

        return {
            "total_orders": total_orders,
            "pending_orders": pending_orders,
            "confirmed_orders": confirmed_orders,
            "preparing_orders": preparing_orders,
            "completed_orders": completed_orders,
            "total_amount": float(total_amount)
        }
