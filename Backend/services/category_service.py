from typing import List, Optional
from repositories import store
from models.dtoModels import CategoryDto


def list_categories() -> List[CategoryDto]:
    records = store.get_all_categories()
    return [CategoryDto(**r) for r in records]


def get_category_by_id(category_id: int) -> Optional[CategoryDto]:
    record = store.get_category_by_id(category_id)
    if record is None:
        return None
    return CategoryDto(**record)