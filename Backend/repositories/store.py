from typing import Optional, List, Dict

# -----------------------
# In-memory "database"
# -----------------------

CATEGORIES: List[Dict] = [
    {"id": 1, "name": "Strength", "description": "Strength training exercises"},
    {"id": 2, "name": "Cardio", "description": "Cardiovascular exercises"},
    {"id": 3, "name": "Mobility", "description": "Mobility and flexibility work"},
]

EXERCISES: List[Dict] = [
    {"id": 1, "name": "Bench Press", "date": "2026-03-01", "notes": "Focus on form"},
    {"id": 2, "name": "Running", "date": "2026-03-02", "notes": "Easy pace"},
    {"id": 3, "name": "Shoulder Stretch", "date": "2026-03-03", "notes": "Hold gently"},
]

# link table
EXERCISE_CATEGORIES: List[Dict] = [
    {"exerciseId": 1, "categoryId": 1},
    {"exerciseId": 2, "categoryId": 2},
    {"exerciseId": 3, "categoryId": 3},
    {"exerciseId": 1, "categoryId": 3},
]

EXERCISE_FIELDS: List[Dict] = [
    {"id": 1, "exerciseId": 1, "name": "Weight", "value": "60", "unit": "kg"},
    {"id": 2, "exerciseId": 1, "name": "Reps", "value": "8", "unit": "reps"},
    {"id": 3, "exerciseId": 2, "name": "Distance", "value": "5", "unit": "km"},
    {"id": 4, "exerciseId": 2, "name": "Duration", "value": "30", "unit": "min"},
    {"id": 5, "exerciseId": 3, "name": "Hold", "value": "45", "unit": "sec"},
]

# -----------------------
# Repository functions
# -----------------------

def get_all_categories() -> List[Dict]:
    return list(CATEGORIES)


def get_category_by_id(category_id: int) -> Optional[Dict]:
    for c in CATEGORIES:
        if c["id"] == category_id:
            return dict(c)
    return None


def get_all_exercises() -> List[Dict]:
    return list(EXERCISES)


def get_exercise_by_id(exercise_id: int) -> Optional[Dict]:
    for e in EXERCISES:
        if e["id"] == exercise_id:
            return dict(e)
    return None


def get_exercise_category_ids(exercise_id: int) -> List[int]:
    return [
        link["categoryId"]
        for link in EXERCISE_CATEGORIES
        if link["exerciseId"] == exercise_id
    ]


def get_exercise_fields(exercise_id: int) -> List[Dict]:
    fields = []
    for f in EXERCISE_FIELDS:
        if f["exerciseId"] == exercise_id:
            fields.append({
                "id": f["id"],
                "name": f["name"],
                "value": f["value"],
                "unit": f["unit"],
            })
    return fields