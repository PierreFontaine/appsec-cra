import uuid
from typing import Any

from sqlmodel import Session, select

from app.core.security import get_password_hash, verify_password

from app.apps.cra.models.cra import Business, Product

def create_business(*, session: Session) -> Business:
    pass

def create_product(*, session: Session) -> Product:
    pass