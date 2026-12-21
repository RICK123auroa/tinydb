# Runnable TinyDB examples

[中文指南](README.md)

From the repository root (the directory containing `pyproject.toml`), run one
script with Python 3.11 or later in the 3.x series. No installation is needed:

```powershell
# PowerShell
$env:PYTHONPATH = (Get-Location).Path
python .\tinydb-examples\05_upsert.py
```

```sh
# Linux or macOS
PYTHONPATH=. python3 tinydb-examples/05_upsert.py
```

Each script starts with an empty database, prints its result and checks it
with assertions. Run them in any order. Only the file example writes to disk;
it removes its temporary JSON file on exit.

| I want to… | Run | What to look for |
| --- | --- | --- |
| Insert a record | [01_insert.py](01_insert.py) | `insert` returns the new document ID, not the document. |
| Look up one ID | [02_get.py](02_get.py) | A missing ID returns `None`. |
| Find all matches | [03_search.py](03_search.py) | The points filter selects Ada and Lin. |
| Update existing records only | [04_update.py](04_update.py) | Updating a missing user returns `[]`; no record is added. |
| Insert or update by name | [05_upsert.py](05_upsert.py) | Both calls return `[1]`; John’s `active` field changes. |
| Delete by ID | [06_remove.py](06_remove.py) | John is removed; Ada stays. |
| Keep two collections separate | [07_table.py](07_table.py) | Each named table returns only its own records. |
| Reopen a JSON file | [08_open_file.py](08_open_file.py) | John is still there after closing and reopening the database. |
| Insert or update a known ID | [09_upsert_by_id.py](09_upsert_by_id.py) | Both calls target ID 12; updating `active` leaves `name` intact. |

**Which upsert should I use?** `match_john = Query().name == 'John'` builds a
condition, not a table or a result. Pass it to `upsert` to update *all* records
with that name or insert one if there are none. If you already know the TinyDB
document ID, pass a `Document` with that `doc_id` instead: this targets one
record without relying on names being unique.
