"""remove：只删除指定编号的记录。"""
from tinydb import TinyDB
from tinydb.storages import MemoryStorage


if __name__ == '__main__':
    with TinyDB(storage=MemoryStorage) as db:
        john, ada = db.insert_multiple([{'name': 'John'}, {'name': 'Ada'}])

        removed = db.remove(doc_ids=[john])
        assert removed == [john] and db.get(doc_id=john) is None
        assert db.get(doc_id=ada) == {'name': 'Ada'}
        print('已删除编号:', removed, '| 剩余记录:', db.all())
