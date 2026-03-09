from fastapi import APIRouter, HTTPException
from typing import List

from models.dtoModels import ExerciseListItemDto, ExerciseDetailDto
from services import exercise_service

router = APIRouter(prefix="/exercises", tags=["exercises"])


@router.get("", response_model=List[ExerciseListItemDto])
def get_exercises():
    return exercise_service.list_exercises()


@router.get("/{id}", response_model=ExerciseDetailDto)
def get_exercise(id: int):
    result = exercise_service.get_exercise_by_id(id)
    if result is None:
        raise HTTPException(status_code=404, detail="Exercise not found")
    return result