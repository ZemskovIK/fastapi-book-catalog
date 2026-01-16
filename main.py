from fastapi import FastAPI, HTTPException, status, Query
from models import Book, BookCreate

app = FastAPI(
    title="Book Catalog API",
    description="API для управления мини-библиотекой",
    version="1.0.0"
)

# In-memory database
books_db = []
current_id = 1

@app.get("/")
async def root():
    return {
        "message": "Добро пожаловать в Book Catalog API!",
        "docs": "/docs",
        "books_endpoint": "/books/"
    }

@app.post("/books/", response_model=Book, status_code=status.HTTP_201_CREATED)
async def create_book(book: BookCreate):
    global current_id
    new_book = Book(id=current_id, **book.model_dump())
    books_db.append(new_book)
    current_id += 1
    
    return new_book

@app.get("/books/", response_model=list[Book])
async def get_books(
    genre: str | None = Query(
        None, 
        description="Фильтр по жанру"
    ),
    read_status: bool | None = Query(
        None, 
        description="Фильтр по статусу прочтения"
    )
):
    filtered_books = books_db
    
    # Фильтрация по жанру
    if genre:
        filtered_books = [
            book for book in filtered_books 
            if genre.lower() in book.genre.lower()
        ]
    
    # Фильтрация по статусу прочтения
    if read_status is not None:
        filtered_books = [
            book for book in filtered_books 
            if book.is_read == read_status
        ]
    
    return filtered_books

@app.get("/books/{book_id}", response_model=Book)
async def get_book(book_id: int):
    for book in books_db:
        if book.id == book_id:
            return book
    
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail=f"Книга с ID {book_id} не найдена"
    )

@app.put("/books/{book_id}", response_model=Book)
async def update_book(book_id: int, book_update: BookCreate):
    for book in books_db:
        if book.id == book_id:
            # Обновляем все поля кроме ID
            update_data = book_update.model_dump(exclude_unset=True)
            for key, value in update_data.items():
                setattr(book, key, value)
            return book
    
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail=f"Книга с ID {book_id} не найдена для обновления"
    )

@app.delete("/books/{book_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_book(book_id: int):
    for i, book in enumerate(books_db):
        if book.id == book_id:
            books_db.pop(i)
            return
    
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail=f"Книга с ID {book_id} не найдена для удаления"
    )