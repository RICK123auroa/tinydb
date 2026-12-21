"""search：找出所有满足条件的记录。"""
from tinydb import Query, TinyDB
from tinydb.storages import MemoryStorage


if __name__ == '__main__':
    with TinyDB(storage=MemoryStorage) as db:
        db.insert_multiple([
            {'name': 'John', 'points': 8},
            {'name': 'Ada', 'points': 10},
            {'name': 'Lin', 'points': 12},
        ])
        user = Query()

        matches = db.search(user.points >= 10)
        names = sorted(row['name'] for row in matches)
        assert names == ['Ada', 'Lin']
        print('积分至少为 10 的用户:', names)
