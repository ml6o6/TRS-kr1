import re

from pydantic import BaseModel, Field, field_validator


class User(BaseModel):
    name: str
    id: int


class UserAge(BaseModel):
    name: str
    age: int


class Feedback(BaseModel):
    name: str = Field(min_length=2, max_length=50)
    message: str = Field(min_length=10, max_length=500)

    @field_validator("message")
    @classmethod
    def reject_forbidden_words(cls, message: str) -> str:
        forbidden_words = re.compile(r"\b(?:кринж\w*|рофл\w*|вайб\w*)\b", re.IGNORECASE)
        if forbidden_words.search(message):
            raise ValueError("Использование недопустимых слов")
        return message
