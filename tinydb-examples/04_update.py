"""update：只改匹配记录的指定字段，找不到时不会新增。"""
from tinydb import Query, TinyDB
from tinydb.storages import MemoryStorage


if __name__ == '__main__':
    with TinyDB(storage=MemoryStorage) as db:
        doc_id = db.insert({'name': 'John', 'active': False})
        user = Query()

        changed = db.update({'active': True}, user.name == 'John')
        missing = db.update({'active': True}, user.name == 'Ada')
        assert changed == [doc_id] and missing == [] and len(db) == 1
        assert db.get(doc_id=doc_id) == {'name': 'John', 'active': True}
        print('John 的更新编号:', changed, '| Ada 的更新编号:', missing)
