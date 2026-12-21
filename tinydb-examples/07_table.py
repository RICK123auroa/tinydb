"""table：在同一个数据库中使用相互独立的命名表。"""
from tinydb import TinyDB
from tinydb.storages import MemoryStorage


if __name__ == '__main__':
    with TinyDB(storage=MemoryStorage) as db:
        members = db.table('members')
        guests = db.table('guests')
        members.insert({'name': 'John'})
        guests.insert({'name': 'Ada'})

        assert members.all() == [{'name': 'John'}]
        assert guests.all() == [{'name': 'Ada'}]
        print('成员表:', members.all(), '| 访客表:', guests.all())
