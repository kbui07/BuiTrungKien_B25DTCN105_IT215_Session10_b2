from fastapi import HTTPException, status
from models import OrderModel

def get_order(db, order_id):
    order = db.query(OrderModel).filter(OrderModel.id == order_id).first()

    if order is None:
        db.close()
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Order not found"
        )

    result = {
        "id": order.id,
        "customer": order.customer_name
    }

    db.close()
    return result