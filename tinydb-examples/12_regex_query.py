"""正则查询：对比开头匹配与任意位置搜索。"""
import re

from tinydb import Query, TinyDB
from tinydb.storages import MemoryStorage


if __name__ == '__main__':
    with TinyDB(storage=MemoryStorage) as db:
        db.insert_multiple([{'role': x} for x in ['DevOps', 'web-dev', 'sales']])
        role = Query().role
        prefix = db.search(role.matches(r'dev', flags=re.IGNORECASE))
        anywhere = db.search(role.search(r'dev', flags=re.IGNORECASE))
        starts = sorted(r['role'] for r in prefix)
        contains = sorted(r['role'] for r in anywhere)
        assert starts == ['DevOps']
        assert contains == ['DevOps', 'web-dev']
        print('开头:', starts, '任意位置:', contains)
