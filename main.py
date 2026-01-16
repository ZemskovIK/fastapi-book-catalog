from fastapi import FastAPI

app = FastAPI(
    title="Book Catalog API",
    description="API для управления мини-библиотекой",
    version="1.0.0"
)

@app.get("/")
async def root():
    return {
        "message": "Добро пожаловать в Book Catalog API!",
        "docs": "/docs",
        "books_endpoint": "/books/"
    }