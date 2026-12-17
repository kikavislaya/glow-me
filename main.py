from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel, Field

app = FastAPI(title="Glow Me. Отзывы о косметике")


class ReviewCreate(BaseModel):
    product: str = Field(min_length=2, max_length=80)
    author: str = Field(min_length=2, max_length=40)
    text: str = Field(min_length=5, max_length=500)
    rating: int = Field(ge=1, le=5, strict=True)


reviews = [
    {"id": 1, "product": "Тушь Maybelline", "author": "Виктория",
     "text": "Удлиняет ресницы, не осыпается.", "rating": 5, "status": "Опубликован"},
    {"id": 2, "product": "Блеск NYX", "author": "Анна",
     "text": "Красивый оттенок, слегка липнет.", "rating": 4, "status": "Опубликован"},
    {"id": 3, "product": "Тушь Maybelline", "author": "Алина",
     "text": "Удобная щёточка.", "rating": 4, "status": "Опубликован"},
    {"id": 4, "product": "Крем CeraVe", "author": "Дарья",
     "text": "Долго впитывается.", "rating": 3, "status": "На модерации"},
    {"id": 5, "product": "Тушь Maybelline", "author": "Ольга",
     "text": "Легко смывается.", "rating": 5, "status": "На модерации"},
]


@app.get("/reviews")
async def get_reviews(product: str | None = None, limit: int | None = Query(None, ge=1)):
    result = reviews
    if product is not None:
        result = [r for r in reviews if r["product"].casefold() == product.casefold()]
    return result[:limit]


@app.get("/reviews/{review_id}")
async def get_review(review_id: int):
    for review in reviews:
        if review["id"] == review_id:
            return review
    raise HTTPException(status_code=404, detail="Отзыв не найден")


@app.post("/reviews", status_code=201)
async def create_review(data: ReviewCreate):
    review = data.model_dump()
    review["id"] = len(reviews) + 1
    review["status"] = "На модерации"
    reviews.append(review)
    return review
