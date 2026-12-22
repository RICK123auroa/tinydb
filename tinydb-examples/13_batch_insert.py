"""批量插入：核对返回编号与输入记录的对应关系。"""
from tinydb import TinyDB
from tinydb.storages import MemoryStorage


if __name__ == '__main__':
    with TinyDB(storage=MemoryStorage) as db:
        empty_ids = db.insert_multiple([])
        assert empty_ids == []
        names = ['Ada', 'Lin', 'John']
        ids = db.insert_multiple({'name': name} for name in names)
        assert len(ids) == len(set(ids)) == len(db) == len(names)
        for doc_id, name in zip(ids, names, strict=True):
            assert db.get(doc_id=doc_id) == {'name': name}
        print('新增编号:', ids, '记录数:', len(db))
