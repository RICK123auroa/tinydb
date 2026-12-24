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

## 基础示例：01–09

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

## 进阶示例：10–15

| 示例 | 要解决的问题 | 预期结果 |
| --- | --- | --- |
| [10_combined_query.py](10_combined_query.py) | 怎样用 `&`、`\|`、`~` 组合条件？ | 同时启用且积分达标的只有 Ada，未启用的是 Lin。 |
| [11_nested_query.py](11_nested_query.py) | 怎样区分城市不同和字段缺失？ | Ada 来自哈尔滨，John 和 Sam 缺少城市字段。 |
| [12_regex_query.py](12_regex_query.py) | `matches()` 和 `search()` 从哪里开始匹配？ | `DevOps` 都能匹配，`web-dev` 只有 `search()` 能找到。 |
| [13_batch_insert.py](13_batch_insert.py) | 如何验证生成器批量插入的结果？ | 返回 `[1, 2, 3]`，按编号读回原来的三人。 |
| [14_array_query.py](14_array_query.py) | `any`、`all` 和 `one_of` 怎样选？ | 任一技能匹配 Ada 和 Lin，两项都具备的只有 Ada，年级筛选得到 John 和 Lin。 |
| [15_query_cache.py](15_query_cache.py) | 如何判断重复查询是否命中缓存？ | 累计判断次数为 2、2、5、8。 |

在前面的 PowerShell 终端运行 `python .\tinydb-examples\15_query_cache.py`：

```text
首次查询 [10] 累计判断次数: 2
重复查询 [10] 累计判断次数: 2
插入后 [10, 12] 累计判断次数: 5
清缓存后 [10, 12] 累计判断次数: 8
```

第二次查询没有重新判断任何记录。插入 12 分的记录后，旧缓存失效，三条记录都要重新判断。调用 `clear_cache()` 后结果没变，但又多了三次判断。计数反映的是条件执行次数，不是查询耗时。

## 读懂 upsert 的两行输出

`05_upsert.py` 中的 `match_john = Query().name == 'John'` 定义的是匹配条件，不是表，也不是查到的记录。把它传给 `db.upsert` 时，TinyDB 才在默认表中查找姓名为 John 的记录。

```text
第一次：插入 [1] [{'name': 'John', 'active': False}]
第二次：更新 [1] [{'name': 'John', 'active': True}]
```

`[1]` 是本次受影响的记录编号列表，不是记录条数。第二次传入 `active=True` 后，右侧还是一条记录，但状态已经变了。要注意，`upsert` 不会给 `name` 加唯一约束：若原本有两条同名记录，按姓名匹配会更新两条。实际项目宜按能唯一识别用户的字段匹配。

## 验证全部示例

在仓库根目录运行以下命令。测试会检查编号并在独立进程中逐个运行 15 个脚本，共 16 项。失败时查看对应文件名和报错。脚本依靠 `assert` 自检，单独运行时不要使用 `python -O`。

```powershell
python -m pip install pytest  # 当前环境尚未安装时执行
python -m pytest -o "addopts=" -v tinydb-examples/test_examples.py
```

`-o "addopts="` 仅在此次运行中跳过仓库默认的覆盖率插件参数。若不安装 pytest，也可在已设置 `PYTHONPATH` 的 PowerShell 终端执行以下命令，遇到首个失败时停止：

```powershell
Get-ChildItem .\tinydb-examples -File -Filter '*.py' | Where-Object { $_.Name -match '^[0-9]{2}_' } | Sort-Object Name | ForEach-Object {
    python $_.FullName
    if ($LASTEXITCODE -ne 0) { throw "示例失败: $($_.Name)" }
}
```

延伸阅读：[TinyDB 官方用法指南](https://tinydb.readthedocs.io/en/latest/usage.html)。
