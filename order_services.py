from fastapi import HTTPException, status, Depends
from typing import Any
from schemas import APIResponse, OrderRequest
from sqlalchemy.orm import Session
from database import get_db
from models import OrdersItem
from sqlalchemy.exc import SQLAlchemyError

def success_response(status_code: int, message: str, data: Any):
    return APIResponse(
        statusCode=status_code,
        error=None,
        message=message,
        data=data
    ).model_dump()

def get_all_order(db: Session = Depends(get_db)):
    db_order = db.query(OrdersItem).all()
    if not db_order:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Not found"
        )
    return success_response(status.HTTP_200_OK, "Lấy thông tin thành công!", db_order)

def get_order_by_status(search_status: str, db: Session = Depends(get_db)):
    db_order = db.query(OrdersItem).filter(OrdersItem.status.ilike(f"%{search_status}%")).all()
    if not db_order:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Not found"
        )
    return success_response(status.HTTP_200_OK, "Tìm thấy thông tin!", db_order)

def get_order_by_id(order_id: int, db: Session = Depends(get_db)):
    db_order = db.query(OrdersItem).filter(OrdersItem.id == order_id).first()
    if not db_order:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Not found"
        )
    return success_response(status.HTTP_200_OK, "Tìm thấy thông tin!", db_order)

def add_order(order: OrderRequest, db: Session = Depends(get_db)):
    new_order = OrdersItem(**order.model_dump())
    try:
        db.add(new_order)
        db.commit()
        db.refresh(new_order)
        return success_response(status.HTTP_201_CREATED, "Thêm mới thành công!", new_order)
    except SQLAlchemyError as e:
        db.rollback()
        raise e
    except Exception as err:
        db.rollback()
        raise err
    
def update_custom_id(order_id: int, order: OrderRequest, db: Session = Depends(get_db)):
    db_order = db.query(OrdersItem).filter(OrdersItem.id == order_id).first()
    if not db_order:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, 
            detail="Not found!"
        )
    db_order.customer_name = order.customer_name
    db_order.product_code = order.product_code
    db_order.total_amount = order.total_amount
    db_order.status = order.status
    try:
        db.commit()
        db.refresh(db_order)
        return success_response(status.HTTP_200_OK, "Cập nhật thành công!", db_order)
    except SQLAlchemyError as e:
        db.rollback()
        raise e
    except Exception as err:
        db.rollback()
        raise err
    
def del_order(order_id: int, db: Session = Depends(get_db)):
    db_order = db.query(OrdersItem).filter(OrdersItem.id == order_id).first()
    if not db_order:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, 
            detail="Not found!"
        )
    try:
        db.delete(db_order)
        db.commit()
        return success_response(status.HTTP_200_OK, "Xóa thành công!", None)
    except Exception as err:
        db.rollback()
        raise err