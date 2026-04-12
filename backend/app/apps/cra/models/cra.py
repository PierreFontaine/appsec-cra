import uuid
from sqlmodel import Field, Relationship, SQLModel

class BusinessBase(SQLModel):
    name: str = Field(default=None, max_length=255)

class Business(BusinessBase, table=True):
    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)

    
class ProductBase(SQLModel):
    classe: str = Field(default=None, max_length=255)
    life_of_assistance: int

class Product(ProductBase, table=True):
    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    

