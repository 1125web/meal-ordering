from datetime import datetime
import uuid

def generate_unique_id() -> str:
    """生成唯一ID"""
    return uuid.uuid4().hex

def format_datetime(dt: datetime, format_str: str = "%Y-%m-%d %H:%M:%S") -> str:
    """格式化日期时间"""
    if dt is None:
        return ""
    return dt.strftime(format_str)

def calculate_subtotal(price: float, quantity: int) -> float:
    """计算小计"""
    return round(price * quantity, 2)

def calculate_total_amount(items: list) -> float:
    """计算总金额"""
    total = sum(item.get("subtotal", 0) for item in items)
    return round(total, 2)

def validate_phone(phone: str) -> bool:
    """验证手机号格式"""
    if not phone:
        return True  # 允许为空
    import re
    pattern = r"^1[3-9]\d{9}$"
    return bool(re.match(pattern, phone))

def truncate_string(s: str, max_length: int = 50) -> str:
    """截断字符串"""
    if not s:
        return ""
    if len(s) <= max_length:
        return s
    return s[:max_length - 3] + "..."
