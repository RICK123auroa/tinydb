"""get：按编号取一条记录；不存在时得到 None。"""
from tinydb import TinyDB
from tinydb.storages import MemoryStorage


if __name__ == '__main__':
    with TinyDB(storage=MemoryStorage) as db:
        doc_id = db.insert({'name': 'John'})

        found = db.get(doc_id=doc_id)
        missing = db.get(doc_id=999)
        assert found == {'name': 'John'} and missing is None
        print('已有编号:', found, '| 未知编号:', missing)
