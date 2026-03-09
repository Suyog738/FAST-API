from pydantic import BaseModel
from typing import List


class CategoryDto(BaseModel):
    id: int
    name: str
    description: str


class ExerciseFieldDto(BaseModel):
    id: int
    name: str
    value: str
    unit: str


class ExerciseListItemDto(BaseModel):
    id: int
    name: str
    date: str
    notes: str
    categories: List[CategoryDto]


class ExerciseDetailDto(BaseModel):
    id: int
    name: str
    date: str
    notes: str
    categories: List[CategoryDto]
    fields: List[ExerciseFieldDto]