"""upsert：按同一个用户名先插入，再更新。"""
from tinydb import Query, TinyDB
from tinydb.storages import MemoryStorage


if __name__ == '__main__':
    with TinyDB(storage=MemoryStorage) as db:
        # match_john 是匹配条件，不是表或查询结果。
        match_john = Query().name == 'John'

        first = db.upsert({'name': 'John', 'active': False}, match_john)
        assert db.all() == [{'name': 'John', 'active': False}]
        print('第一次：插入', first, db.all())

        second = db.upsert({'name': 'John', 'active': True}, match_john)
        assert first == second and db.all() == [{'name': 'John', 'active': True}]
        print('第二次：更新', second, db.all())
