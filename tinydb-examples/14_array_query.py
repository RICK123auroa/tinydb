"""成员查询：区分列表包含任一项、包含全部项和单值属于候选集。"""
from tinydb import Query, TinyDB
from tinydb.storages import MemoryStorage


if __name__ == '__main__':
    with TinyDB(storage=MemoryStorage) as db:
        db.insert_multiple([
            {'name': 'Ada', 'skills': ['Python', 'Git', 'SQL'], 'year': 1},
            {'name': 'Lin', 'skills': ['Git'], 'year': 2},
            {'name': 'John', 'skills': [], 'year': 3},
        ])
        user = Query()
        wanted = ['Python', 'Git']
        some = db.search(user.skills.any(wanted))
        every = db.search(user.skills.all(wanted))
        years = db.search(user.year.one_of([2, 3]))
        any_names = sorted(r['name'] for r in some)
        all_names = sorted(r['name'] for r in every)
        year_names = sorted(r['name'] for r in years)
        assert any_names == ['Ada', 'Lin']
        assert all_names == ['Ada']
        assert year_names == ['John', 'Lin']
        print('any:', any_names, 'all:', all_names, 'one_of:', year_names)
