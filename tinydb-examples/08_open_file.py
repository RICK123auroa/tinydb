"""TinyDB(path)：两次打开同一个 JSON 文件，数据不会消失。"""
from pathlib import Path
from tempfile import TemporaryDirectory

from tinydb import TinyDB


if __name__ == '__main__':
    with TemporaryDirectory() as folder:
        path = Path(folder) / 'members.json'
        with TinyDB(path) as db:
            db.insert({'name': 'John'})

        with TinyDB(path) as reopened:
            rows = reopened.all()
            assert rows == [{'name': 'John'}]
            print('关闭并重新打开后:', rows)
