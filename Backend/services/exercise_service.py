from typing import List, Optional
from repositories import store
from models.dtoModels import (
    CategoryDto,
    ExerciseFieldDto,
    ExerciseListItemDto,
    ExerciseDetailDto,
)


def _build_categories_for_exercise(exercise_id: int) -> List[CategoryDto]:
    cat_ids = store.get_exercise_category_ids(exercise_id)
    categories: List[CategoryDto] = []
    for cid in cat_ids:
        c = store.get_category_by_id(cid)
        if c is not None:
            categories.append(CategoryDto(**c))
    return categories


def list_exercises() -> List[ExerciseListItemDto]:
    exercises = store.get_all_exercises()
    result: List[ExerciseListItemDto] = []

    for e in exercises:
        categories = _build_categories_for_exercise(e["id"])
        dto = ExerciseListItemDto(
            id=e["id"],
            name=e["name"],
            date=e["date"],
            notes=e["notes"],
            categories=categories,
        )
        result.append(dto)

    return result


def get_exercise_by_id(exercise_id: int) -> Optional[ExerciseDetailDto]:
    exercise = store.get_exercise_by_id(exercise_id)
    if exercise is None:
        return None

    categories = _build_categories_for_exercise(exercise_id)
    field_records = store.get_exercise_fields(exercise_id)
    fields = [ExerciseFieldDto(**f) for f in field_records]

    return ExerciseDetailDto(
        id=exercise["id"],
        name=exercise["name"],
        date=exercise["date"],
        notes=exercise["notes"],
        categories=categories,
        fields=fields,
    )