from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse

from models import Feedback, User, UserAge


app = FastAPI(title="Контрольная работа №1")
feedbacks: list[Feedback] = []

student = User(name="Max Titov", id=1)
html_page = Path(__file__).with_name("index.html")


@app.get("/")
async def welcome() -> dict[str, str]:
    return {"message": "Добро пожаловать в моё приложение FastAPI!"}


@app.get("/index")
async def show_html_page() -> FileResponse:
    return FileResponse(html_page)


@app.post("/calculate")
async def calculate_sum(num1: int, num2: int) -> dict[str, int]:
    return {"result": num1 + num2}


@app.get("/users")
async def get_user() -> User:
    return student


@app.post("/user")
async def check_user_age(user: UserAge) -> dict[str, str | int | bool]:
    return {
        "name": user.name,
        "age": user.age,
        "is_adult": user.age >= 18,
    }


@app.post("/feedback")
async def save_feedback(feedback: Feedback) -> dict[str, str]:
    feedbacks.append(feedback)
    return {"message": f"Спасибо, {feedback.name}! Ваш отзыв сохранён."}
