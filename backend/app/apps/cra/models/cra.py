import uuid
from sqlmodel import Field, Relationship, SQLModel

class Business(SQLModel):
    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    name: str = Field(default=None, max_length=255)


class Product(SQLModel):
    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    classe: str = Field(default=None, max_length=255)
    life_of_assistance: int

