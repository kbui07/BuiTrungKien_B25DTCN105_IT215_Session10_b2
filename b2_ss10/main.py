# STT | Phương thức truy vấn hiện tại | Tình huống gây lỗi (Edge Case)	        | Phương thức thay thế an toàn hơn
# 1	  | .one()	                      | order_id = 999 không tồn tại → lỗi 500	| .first() + HTTPException(status_code=404)

from fastapi import FastAPI
from database import SessionLocal, engine
from models import Base
from UserService import get_order

Base.metadata.create_all(bind=engine)

app = FastAPI()

@app.get("/orders/{order_id}")
def order_detail(order_id: int):
    db = SessionLocal()
    return get_order(db, order_id)