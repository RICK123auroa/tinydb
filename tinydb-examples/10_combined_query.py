"""组合查询：分别找出同时满足、至少满足一项和未启用的用户。"""
from tinydb import Query, TinyDB
from tinydb.storages import MemoryStorage


if __name__ == '__main__':
    with TinyDB(storage=MemoryStorage) as db:
        db.insert_multiple([
            {'name': 'Ada', 'points': 10, 'active': True},
            {'name': 'Lin', 'points': 12, 'active': False},
            {'name': 'John', 'points': 8, 'active': True},
        ])
        user = Query()
        enough = user.points >= 10
        active = user.active == True  # noqa: E712
        both = sorted(r['name'] for r in db.search(enough & active))
        either = sorted(r['name'] for r in db.search(enough | active))
        inactive = sorted(r['name'] for r in db.search(~active))
        assert both == ['Ada']
        assert either == ['Ada', 'John', 'Lin']
        assert inactive == ['Lin']
        print('AND:', both, 'OR:', either, 'NOT:', inactive)
