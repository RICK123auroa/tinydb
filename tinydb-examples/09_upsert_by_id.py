"""按指定 doc_id 插入记录，再按同一编号更新部分字段。"""
from tinydb import TinyDB
from tinydb.storages import MemoryStorage
from tinydb.table import Document


if __name__ == '__main__':
    with TinyDB(storage=MemoryStorage) as db:
        inserted = db.upsert(Document({'name': 'John'}, doc_id=12))
        assert inserted == [12] and db.get(doc_id=12) == {'name': 'John'}

        updated = db.upsert(Document({'active': True}, doc_id=12))
        row = db.get(doc_id=12)
        assert updated == [12] and len(db) == 1
        assert row == {'name': 'John', 'active': True}
        print('更新编号:', updated, '| 更新后的记录:', row)
