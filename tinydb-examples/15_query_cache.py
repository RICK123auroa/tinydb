"""查询缓存：观察重复查询、写入和手动清缓存后的判断次数。"""
from tinydb import Query, TinyDB
from tinydb.storages import MemoryStorage


def main():
    calls = 0

    def enough(points):
        nonlocal calls
        calls += 1
        return points >= 10

    with TinyDB(storage=MemoryStorage) as db:
        db.insert_multiple([{'points': 8}, {'points': 10}])
        query = Query().points.test(enough)

        def check(stage, expected, expected_calls):
            values = sorted(r['points'] for r in db.search(query))
            assert values == expected, (stage, values)
            assert calls == expected_calls, (stage, calls)
            print(stage, values, '累计判断次数:', calls)

        check('首次查询', [10], 2)
        check('重复查询', [10], 2)
        db.insert({'points': 12})
        check('插入后', [10, 12], 5)
        db.clear_cache()
        check('清缓存后', [10, 12], 8)


if __name__ == '__main__':
    main()
