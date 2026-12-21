"""insert：保存一条记录，得到它在本表中的编号。"""
from tinydb import TinyDB
from tinydb.storages import MemoryStorage


if __name__ == '__main__':
    with TinyDB(storage=MemoryStorage) as db:
        doc_id = db.insert({'name': 'John', 'active': False})
        assert db.get(doc_id=doc_id)['name'] == 'John'
        print('新记录编号:', doc_id)
