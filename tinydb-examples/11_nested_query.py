"""嵌套查询：按城市筛选，并检查资料是否包含城市字段。"""
from tinydb import Query, TinyDB
from tinydb.storages import MemoryStorage


if __name__ == '__main__':
    with TinyDB(storage=MemoryStorage) as db:
        db.insert_multiple([
            {'name': 'Ada', 'profile': {'city': 'Harbin'}},
            {'name': 'Lin', 'profile': {'city': 'Beijing'}},
            {'name': 'John', 'profile': {}},
            {'name': 'Sam'},
        ])
        city = Query().profile.city
        local = sorted(r['name'] for r in db.search(city == 'Harbin'))
        missing = sorted(r['name'] for r in db.search(~city.exists()))
        assert local == ['Ada'] and missing == ['John', 'Sam']
        print('哈尔滨:', local, '缺少城市:', missing)
