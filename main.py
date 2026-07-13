from fastapi import FastAPI, Request, Depends, HTTPException, status
from fastapi.responses import JSONResponse
from database import engine, Base
from database import get_db
from sqlalchemy.orm import Session
import order_services
from schemas import OrderRequest
from fastapi.exceptions import RequestValidationError

app = FastAPI()

Base.metadata.create_all(bind=engine)

@app.exception_handler(HTTPException)
def http_exception_handler(req: Request, exc: HTTPException):
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "statusCode": exc.status_code,
            "error": exc.detail,
            "message": "Không tìm thấy đơn hàng!",
            "data": None
        }
    )

@app.exception_handler(Exception)
def exception_handler(req: Request, exc: Exception):
    return JSONResponse(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        content={
            "statusCode": status.HTTP_500_INTERNAL_SERVER_ERROR,
            "error": "Unknown Server Error",
            "message": "Lỗi server chưa xác định!",
            "data": None
        }
    )

@app.exception_handler(RequestValidationError)
def exception_handler(req: Request, exc: RequestValidationError):
    return JSONResponse(
        status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
        content={
            "statusCode": status.HTTP_422_UNPROCESSABLE_CONTENT,
            "error": "Request Error",
            "message": "Lỗi dữ liệu do người dùng gửi lên!",
            "data": None
        }
    )

@app.get("/", tags=['Order Management'])
def test_db():
    return {"message": "API đang chạy!", "data": None}

@app.get("/orders", tags=['Order Management'])
def get_all(db: Session = Depends(get_db)):
    return order_services.get_all_order(db)

@app.get("/orders/{order_id}", tags=['Order Management'])
def get_order_id(order_id: int, db: Session = Depends(get_db)):
    return order_services.get_order_by_id(order_id, db)

@app.post("/orders", tags=['Order Management'], status_code=status.HTTP_201_CREATED)
def create_order(order: OrderRequest, db: Session = Depends(get_db)):
    return order_services.add_order(order, db)

@app.put("/orders/{order_id}", tags=['Order Management'])
def update_order(order_id: int, order: OrderRequest, db: Session = Depends(get_db)):
    return order_services.update_custom_id(order_id, order, db)

@app.delete("/orders/{order_id}", tags=['Order Management'])
def delete_order(order_id: int, db: Session = Depends(get_db)):
    return order_services.del_order(order_id, db)

@app.get("/orders/{search_status}", tags=['Order Management'])
def get_order_status(search_status: str, db: Session = Depends(get_db)):
    return order_services.get_order_by_status(search_status, db)