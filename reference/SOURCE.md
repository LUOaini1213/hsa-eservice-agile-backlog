# Reference data

`issues.csv` is an unmodified copy of the issue log from [LUOaini1213/hsa-eservice-ux-review](https://github.com/LUOaini1213/hsa-eservice-ux-review) (`data/issues.csv` at commit `644431a11ee0ada7228a50346fb56875b3928e0f`, same author, MIT), the same commit as the [prototype copy](../prototype/SOURCE.md). The backlog lint uses its IDs to reject stories that cite an issue the review never raised. `tests/test_static.py` checks the copy against this SHA-256 value:

| SHA-256 | File |
|---|---|
| `18f463cfb1e2d9290a7886d04dd35daf373ef0750d79ccba76b38b50da71843d` | `issues.csv` |
