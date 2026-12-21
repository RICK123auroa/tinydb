# TinyDB 入门：从一条用户记录开始

[English guide](README.en.md)

TinyDB 是一个用 Python 编写的轻量级文档数据库，不用启动数据库服务，也不用写 SQL。这里的“文档”指一条像 Python 字典一样的记录，例如 `{'name': 'John', 'active': False}`。每条记录在所属表中有自己的 `doc_id`，不必用姓名充当编号。

它适合个人脚本、小型本地工具和测试数据。默认可以把数据保存在 JSON 文件中，测试时也可以只存在内存里。需要多个进程同时写入、事务保证或大型数据集的索引查询时，不宜选它。

## 先运行一个示例

在仓库根目录（同时包含 `pyproject.toml` 和 `tinydb-examples/`）打开 PowerShell，用 Python 3.11 或更高的 3.x 版本执行：

```powershell
$env:PYTHONPATH = (Get-Location).Path
python .\tinydb-examples\05_upsert.py
```

这让当前终端直接使用当前仓库的源码，无须联网或安装包。若单独使用本目录而没有相邻源码，可在自己的虚拟环境运行 `python -m pip install "tinydb>=4.8,<5"`，然后直接运行脚本。

## 一份脚本，一个接口

每个文件都从空库开始，不依赖上一个示例。脚本中其他数据库调用只负责准备数据或核对结果。只有 `08_open_file.py` 写入临时 JSON 文件，退出后自动清理；其余示例都使用内存。

| 示例 | 核心接口 | 运行时观察什么 |
| --- | --- | --- |
| [01_insert.py](01_insert.py) | `insert(document)` | 保存 John，返回一个整数编号，而不是记录本身。 |
| [02_get.py](02_get.py) | `get(doc_id=...)` | 按已有编号取回 John；查不存在的编号返回 `None`。 |
| [03_search.py](03_search.py) | `search(condition)` | 用 `Query().points >= 10` 找出 Ada 和 Lin。返回列表；没有匹配时是 `[]`。 |
| [04_update.py](04_update.py) | `update(fields, condition)` | 只改 John 的 `active` 字段；更新不存在的 Ada 返回 `[]`，不会新增。 |
| [05_upsert.py](05_upsert.py) | `upsert(document, condition)` | 两次使用同一条件：第一次插入，第二次更新。编号不变，库里始终只有一个 John。 |
| [06_remove.py](06_remove.py) | `remove(doc_ids=[...])` | 通过编号删除 John，返回被删除的编号列表；Ada 仍在。 |
| [07_table.py](07_table.py) | `table(name)` | 同一数据库可有成员表与访客表，每张表只读出自己的记录。 |
| [08_open_file.py](08_open_file.py) | `TinyDB(path)` | 指定路径使用默认 JSON 存储；关闭数据库再打开同一路径，仍能读到 John。 |
| [09_upsert_by_id.py](09_upsert_by_id.py) | `upsert(Document(..., doc_id=12))` | 不按姓名查找：编号 12 不存在时插入，存在时仅更新传入的字段，保留姓名。 |

## 读懂 upsert 的两行输出

`05_upsert.py` 中的 `match_john = Query().name == 'John'` 定义的是匹配条件，不是表，也不是查到的记录。把它传给 `db.upsert` 时，TinyDB 才在默认表中查找姓名为 John 的记录。

```text
第一次：插入 [1] [{'name': 'John', 'active': False}]
第二次：更新 [1] [{'name': 'John', 'active': True}]
```

`[1]` 是本次受影响的记录编号列表，不是记录条数。第二次传入 `active=True` 后，右侧还是一条记录，但状态已经变了。要注意，`upsert` 不会给 `name` 加唯一约束：若原本有两条同名记录，按姓名匹配会更新两条。实际项目宜按能唯一识别用户的字段匹配。

## 验证全部示例

在上述终端中执行。每份脚本都用 `assert` 验证结果；任一脚本失败时，下面的命令会停下并报告文件名。

```powershell
Get-ChildItem .\tinydb-examples -File -Filter '*.py' | Sort-Object Name | ForEach-Object {
    python $_.FullName
    if ($LASTEXITCODE -ne 0) { throw "示例失败: $($_.Name)" }
}
```

延伸阅读：[TinyDB 官方用法指南](https://tinydb.readthedocs.io/en/latest/usage.html)。
