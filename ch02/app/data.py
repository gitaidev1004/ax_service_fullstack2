"""임시 데이터 보관소. 4장에서 데이터베이스로 교체한다."""

items = [
    {"id": 1, "name": "생수 2L", "price": 1150, "is_active": True},
    {"id": 2, "name": "컵라면", "price": 980, "is_active": True},
    {"id": 3, "name": "즉석밥", "price": 1600, "is_active": False},
]

next_id = 4


def get_all():
    """전체 목록을 돌려준다."""
    return items


def get_one(item_id):
    """번호로 하나를 찾는다. 없으면 None 을 돌려준다."""
    for one in items:
        if one["id"] == item_id:
            return one
    return None


def add(name, price):
    """새 품목을 추가하고 추가된 자료를 돌려준다."""
    global next_id
    created = {"id": next_id, "name": name, "price": price, "is_active": True}
    items.append(created)
    next_id = next_id + 1
    return created


def remove(item_id):
    """번호로 하나를 지운다. 지웠으면 True 를 돌려준다."""
    target = get_one(item_id)
    if target is None:
        return False
    items.remove(target)
    return True
