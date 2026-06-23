from pydantic import BaseModel, Field


class TodoCreate(BaseModel):
    title: str = Field(
        min_length=3,
        max_length=200
    )


class TodoUpdate(BaseModel):
    completed: bool