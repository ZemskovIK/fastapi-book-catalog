from pydantic import BaseModel, Field
from typing import Optional

class BookBase(BaseModel):
    title: str = Field(
        ..., 
        min_length=3,
        max_length=100,
        description="Название книги (минимум 3 символа)"
    )
    author: str = Field(
        ..., 
        min_length=2,
        max_length=50,
        description="Автор книги"
    )
    genre: str = Field(
        ..., 
        min_length=3,
        max_length=30,
        description="Жанр книги"
    )
    is_read: bool = Field(
        default=False,
        description="Прочитана ли книга"
    )
    rating: Optional[int] = Field(
        None,
        ge=1, 
        le=5,
        description="Рейтинг от 1 до 5 (опционально)"
    )

class BookCreate(BookBase):
    pass

class Book(BookBase):
    id: int = Field(
        ..., 
        gt=0,
        description="Уникальный ID книги"
    )