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

## Basic examples: 01–09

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

## Advanced examples: 10–15

| Example | Question | Expected result |
| --- | --- | --- |
| [10_combined_query.py](10_combined_query.py) | How do `&`, `\|` and `~` combine filters? | Only Ada is active and meets the points threshold. Lin is inactive. |
| [11_nested_query.py](11_nested_query.py) | Is the city different or missing? | Ada lives in Harbin. John and Sam have no city field. |
| [12_regex_query.py](12_regex_query.py) | Where does a regex match start? | Both methods match `DevOps`; only `search()` finds `dev` in `web-dev`. |
| [13_batch_insert.py](13_batch_insert.py) | How can I verify a batch insert from a generator? | Look up all three users by the returned IDs `[1, 2, 3]`. |
| [14_array_query.py](14_array_query.py) | When should I use `any`, `all` or `one_of`? | Ada and Lin have at least one skill, only Ada has both, and the year filter selects John and Lin. |
| [15_query_cache.py](15_query_cache.py) | Did the second search use the cache? | The cumulative predicate counts are 2, 2, 5 and 8. |

Run `15_query_cache.py` in place of `05_upsert.py` above. The first search
checks two records. Repeating it checks none. Inserting a third record
invalidates the cache, so the next search checks all three. After
`clear_cache()` the results stay the same, but the predicate runs three
more times. This counts evaluations, not elapsed time.

## Which upsert should I use?

`match_john = Query().name == 'John'` builds a
condition, not a table or a result. Pass it to `upsert` to update *all* records
with that name or insert one if there are none. If you already know the TinyDB
document ID, pass a `Document` with that `doc_id` instead: this targets one
record without relying on names being unique.

## Verify all examples

From the repository root, run the numbering check and all 15 scripts in
separate processes (16 tests total). Install pytest only if needed:

```sh
python -m pip install pytest
python -m pytest -o "addopts=" -v tinydb-examples/test_examples.py
```

The override skips the repository's coverage plugin options for this run
only. Individual scripts do not require pytest. Avoid `python -O` when
running them directly because it disables their assertions.
