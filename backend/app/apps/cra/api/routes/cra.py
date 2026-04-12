import uuid
from typing import Any

from fastapi import APIRouter, HTTPException
from sqlmodel import col, func, select

from app.api.deps import CurrentUser, SessionDep
from app.apps.cra.models.cra import Business, Product

router = APIRouter(prefix="/cra", tags=["cra"])


@router.get("/business", response_model=Business)
def read_businesses(
    session: SessionDep, current_user: CurrentUser, skip: int = 0, limit: int = 100
) -> Any:
        return "hello world"

@router.get("/business/{id}/products", response_model=Product)
def read_business_products(
    session: SessionDep, current_user: CurrentUser, skip: int = 0, limit: int = 100
) -> Any:
        return "hello world"