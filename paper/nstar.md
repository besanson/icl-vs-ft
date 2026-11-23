| Document | Frontier mode | EUR/query (frontier) | N* Owned laptop (M4 Max) | N* Dedicated box | N* Cloud GPU |
|---|---|---|---|---|---|
| 4k (5,782 tok) | cached | 0.00123 | 4,255 | 13,420 | 4,336 |
| 4k (5,782 tok) | uncached (derived) | 0.01066 | 456 | 1,534 | 498 |
| 16k (23,096 tok) | cached | 0.00291 | 1,716 | 5,644 | 1,829 |
| 16k (23,096 tok) | uncached | 0.04044 | 119 | 404 | 131 |
| 32k (46,211 tok) | cached | 0.00511 | 963 | 3,207 | 1,040 |
| 32k (46,211 tok) | uncached | 0.08020 | 60 | 204 | 66 |
| 64k (92,933 tok) | cached | 0.00955 | 510 | 1,711 | 555 |
| 64k (92,933 tok) | uncached (derived) | 0.16056 | 30 | 102 | 33 |

| Scenario | Throughput (req/s) | Source | EUR/query self-hosted | C_train (EUR) |
|---|---|---|---|---|
| Owned laptop (M4 Max) | 2 | measured | 0.000101 | 4.82 |
| Dedicated box | 40 | assumed | 0.000017 | 16.32 |
| Cloud GPU | 20 | assumed | 0.000011 | 5.30 |

| Scenario | Ceiling (req/s) | Queries per day at ceiling (24 h) |
|---|---|---|
| Owned laptop (M4 Max) | 2 (measured) | 172,800 |
